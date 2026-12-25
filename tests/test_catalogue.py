"""The checks and the index, on themes made up here and a stand-in for openSU."""

import json
import subprocess
from pathlib import Path

import pytest
from PIL import Image

from catalogue import index
from catalogue.themes import Theme, problems_of

MANIFEST = {
    "format": 1,
    "name": "Dusk",
    "author": "Someone",
    "licence": "MIT",
    "note": "A dark one",
    "version": "1.0.0",
}


@pytest.fixture
def opensu(tmp_path: Path) -> str:
    program = tmp_path / "opensu"
    program.write_text("#!/bin/sh\nexit 0\n")
    program.chmod(0o755)
    return str(program)


@pytest.fixture
def theme(tmp_path: Path) -> Theme:
    folder = tmp_path / "root" / "themes" / "dusk"
    folder.mkdir(parents=True)
    (folder / "theme.json").write_text(json.dumps(MANIFEST))
    Image.new("RGB", (1280, 720)).save(folder / "preview.png")
    return Theme(folder)


def commit(root: Path) -> None:
    for command in (
        ["init", "-q"],
        ["add", "-A"],
        ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "x"],
    ):
        subprocess.run(["git", "-C", str(root), *command], check=True)


def test_a_whole_theme_is_fine(theme: Theme, opensu: str) -> None:
    assert problems_of(theme, opensu) == []


def test_openSU_has_the_last_word(theme: Theme, tmp_path: Path) -> None:
    program = tmp_path / "strict"
    program.write_text("#!/bin/sh\necho 'ink on ground has contrast 1.2'\nexit 1\n")
    program.chmod(0o755)
    assert problems_of(theme, str(program)) == ["ink on ground has contrast 1.2"]


@pytest.mark.parametrize("key", ["author", "licence", "version", "note"])
def test_a_missing_key_is_named(theme: Theme, opensu: str, key: str) -> None:
    kept = {k: v for k, v in MANIFEST.items() if k != key}
    (theme.folder / "theme.json").write_text(json.dumps(kept))
    assert problems_of(theme, opensu) == [f"theme.json has no {key}"]


def test_a_font_needs_its_licence(theme: Theme, opensu: str) -> None:
    (theme.folder / "Some-Bold.ttf").write_bytes(b"x")
    assert "no licence text" in problems_of(theme, opensu)[0]
    (theme.folder / "Some-OFL.txt").write_text("the licence")
    assert problems_of(theme, opensu) == []


def test_links_odd_names_and_small_pictures_are_refused(theme: Theme, opensu: str) -> None:
    (theme.folder / "a b.txt").write_text("x")
    (theme.folder / "link.txt").symlink_to("/etc/hostname")
    Image.new("RGB", (640, 360)).save(theme.folder / "preview.png")
    found = "\n".join(problems_of(theme, opensu))
    assert "a b.txt" in found
    assert "link.txt is a link" in found
    assert "640x360" in found


def test_the_index_follows_commits_and_versions(theme: Theme) -> None:
    root = theme.folder.parent.parent
    commit(root)
    assert index.write(root)
    first = json.loads((root / "index.json").read_text())
    assert first["revision"] == 1
    assert first["themes"][0]["preview"] == "preview.png"
    assert [f["path"] for f in first["themes"][0]["files"]] == ["theme.json"]
    assert not index.write(root)

    (theme.folder / "theme.json").write_text(json.dumps(MANIFEST | {"note": "Darker"}))
    with pytest.raises(SystemExit, match="not committed"):
        index.write(root)
    commit(root)
    with pytest.raises(SystemExit, match="same version"):
        index.write(root)

    raised = MANIFEST | {"note": "Darker", "version": "1.1"}
    (theme.folder / "theme.json").write_text(json.dumps(raised))
    commit(root)
    assert index.write(root)
    second = json.loads((root / "index.json").read_text())
    assert second["revision"] == 2
    assert second["themes"][0]["commit"] != first["themes"][0]["commit"]
