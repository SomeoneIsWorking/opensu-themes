"""`index.json`: what the catalogue offers, each theme at the commit its files are read from."""

import json
import subprocess
from pathlib import Path

from catalogue.themes import Theme, themes_in

INDEX = "index.json"


def _git(root: Path, *arguments: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *arguments], check=True, capture_output=True, text=True
    ).stdout.strip()


def commit_of(root: Path, theme: Theme) -> str:
    """The last commit that changed the theme; refused while it has changes no commit holds."""
    folder = theme.folder.relative_to(root).as_posix()
    if _git(root, "status", "--porcelain", "--ignored", "--", folder):
        raise SystemExit(f"{theme.id} has changes that are not committed: commit it, then index")
    return _git(root, "log", "-1", "--format=%H", "--", folder)


def entry_of(root: Path, theme: Theme) -> dict[str, object]:
    manifest = theme.manifest()
    preview = theme.preview()
    return {
        "id": theme.id,
        **{key: manifest[key] for key in ("name", "author", "licence", "note", "version")},
        "commit": commit_of(root, theme),
        "preview": preview.name if preview else "",
        "files": [file.entry() for file in theme.files()],
    }


def _order(version: object) -> tuple[int, ...]:
    parts = [int(part) for part in str(version).split(".")]
    return tuple(parts + [0] * (3 - len(parts)))


def unraised(before: dict, entries: list[dict]) -> list[str]:
    """The themes whose files changed since `before` with no higher version."""
    old = {entry["id"]: entry for entry in before.get("themes", [])}
    return [
        entry["id"]
        for entry in entries
        if entry["id"] in old
        and entry["files"] != old[entry["id"]]["files"]
        and _order(entry["version"]) <= _order(old[entry["id"]]["version"])
    ]


def write(root: Path) -> bool:
    """Writes the index with its revision raised; false when nothing in it changed."""
    file = root / INDEX
    before = json.loads(file.read_text()) if file.is_file() else {}
    entries = [entry_of(root, theme) for theme in themes_in(root)]
    if stale := unraised(before, entries):
        raise SystemExit(f"changed with the same version: {', '.join(stale)}; raise it")
    if entries == before.get("themes"):
        return False
    index = {"revision": before.get("revision", 0) + 1, "themes": entries}
    file.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return True
