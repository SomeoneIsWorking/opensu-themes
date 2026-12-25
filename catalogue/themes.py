"""One theme's folder: what it holds and whether it may be in the catalogue."""

import hashlib
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

from PIL import Image

MANIFEST = "theme.json"
PREVIEWS = ("preview.jpg", "preview.png")
PREVIEW_SIZE = (1280, 720)
PREVIEW_BYTES_MOST = 600 * 1024
FACE_SUFFIXES = {".ttf", ".otf"}
# What openSU takes of a theme (src/theme/theme_catalogue.hpp there).
FILES_MOST = 64
BYTES_MOST = 48 << 20
PATH_MOST = 128
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,39}")
PLAIN_NAME = re.compile(r"[A-Za-z0-9_-][A-Za-z0-9._-]*(?<!\.)")
VERSION = re.compile(r"\d{1,4}(\.\d{1,4}){1,2}")
REQUIRED = ("name", "author", "licence", "note", "version")


@dataclass(frozen=True)
class ThemeFile:
    path: str
    size: int
    sha256: str

    def entry(self) -> dict[str, object]:
        return {"path": self.path, "size": self.size, "sha256": self.sha256}


@dataclass(frozen=True)
class Theme:
    folder: Path

    @property
    def id(self) -> str:
        return self.folder.name

    def manifest(self) -> dict[str, object]:
        """The theme's `theme.json`; empty when it is no JSON object."""
        try:
            read = json.loads((self.folder / MANIFEST).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        return read if isinstance(read, dict) else {}

    def preview(self) -> Path | None:
        return next((self.folder / n for n in PREVIEWS if (self.folder / n).is_file()), None)

    def paths(self) -> list[Path]:
        """Every file but the preview, which only the catalogue's page shows."""
        preview = self.preview()
        return sorted(p for p in self.folder.rglob("*") if not p.is_dir() and p != preview)

    def files(self) -> list[ThemeFile]:
        return [
            ThemeFile(
                path.relative_to(self.folder).as_posix(),
                path.stat().st_size,
                hashlib.sha256(path.read_bytes()).hexdigest(),
            )
            for path in self.paths()
        ]


def themes_in(root: Path) -> list[Theme]:
    return [Theme(f) for f in sorted((root / "themes").iterdir()) if f.is_dir()]


def _file_problems(theme: Theme) -> list[str]:
    problems = []
    paths = theme.paths()
    for path in paths:
        inside = path.relative_to(theme.folder)
        if path.is_symlink():
            problems.append(f"{inside} is a link")
        if len(inside.as_posix()) > PATH_MOST or not all(
            PLAIN_NAME.fullmatch(part) for part in inside.parts
        ):
            problems.append(f"{inside}: a name is letters, digits, '.', '_' and '-' only")
    names = [p.relative_to(theme.folder).as_posix().lower() for p in paths]
    if len(set(names)) != len(names):
        problems.append("two files have names that differ only in case")
    if len(paths) > FILES_MOST:
        problems.append(f"{len(paths)} files, more than {FILES_MOST}")
    size = sum(p.stat().st_size for p in paths if p.is_file())
    if size > BYTES_MOST:
        problems.append(f"{size} bytes, more than {BYTES_MOST}")
    return problems


def _face_problems(theme: Theme) -> list[str]:
    """A font comes with its licence: a text file whose name has the font's family in it."""
    licences = [p.name.lower() for p in theme.paths() if p.suffix.lower() == ".txt"]
    return [
        f"{path.name} has no licence text: add {path.stem.split('-')[0]}-OFL.txt or the like"
        for path in theme.paths()
        if path.suffix.lower() in FACE_SUFFIXES
        and not any(name.startswith(path.stem.split("-")[0].lower()) for name in licences)
    ]


def _preview_problems(theme: Theme) -> list[str]:
    preview = theme.preview()
    if preview is None:
        return [f"no picture: add {' or '.join(PREVIEWS)}, {PREVIEW_SIZE[0]}x{PREVIEW_SIZE[1]}"]
    problems = []
    if preview.stat().st_size > PREVIEW_BYTES_MOST:
        problems.append(f"{preview.name} is larger than {PREVIEW_BYTES_MOST} bytes")
    try:
        with Image.open(preview) as picture:
            size, kind = picture.size, picture.format
    except OSError:
        return [*problems, f"{preview.name} is no picture"]
    if size != PREVIEW_SIZE:
        problems.append(f"{preview.name} is {size[0]}x{size[1]}, not 1280x720")
    if kind != ("PNG" if preview.suffix == ".png" else "JPEG"):
        problems.append(f"{preview.name} is not what its name says")
    return problems


def _opensu_problems(theme: Theme, opensu: str) -> list[str]:
    """What openSU itself says of the theme: the format, the contrast and the script."""
    try:
        ran = subprocess.run(
            [opensu, "--check-theme", str(theme.folder)],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    except FileNotFoundError:
        raise SystemExit(f"no openSU at {opensu}: name it with --opensu") from None
    if ran.returncode == 0:
        return []
    said = [line for line in (ran.stdout + ran.stderr).splitlines() if line.strip()]
    return said or [f"openSU ended with {ran.returncode}"]


def problems_of(theme: Theme, opensu: str) -> list[str]:
    """Everything that keeps `theme` out of the catalogue; empty when it may be in."""
    problems = []
    if not ID.fullmatch(theme.id):
        problems.append("the folder's name is a to z, 0 to 9 and '-', at most 40")
    manifest = theme.manifest()
    if not manifest:
        return [*problems, f"no {MANIFEST} that reads as JSON"]
    problems += [f"{MANIFEST} has no {key}" for key in REQUIRED if not manifest.get(key)]
    version = manifest.get("version")
    if version and not VERSION.fullmatch(str(version)):
        problems.append(f"version {version!r} is not like 1.0.0")
    problems += _file_problems(theme) + _face_problems(theme) + _preview_problems(theme)
    return problems + _opensu_problems(theme, opensu)
