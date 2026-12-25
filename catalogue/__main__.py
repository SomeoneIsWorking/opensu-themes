"""Checks the themes and writes the index openSU reads.

    uv run --frozen python -m catalogue check [ID ...]
    uv run --frozen python -m catalogue index

check  says what is wrong with each theme, or with the ones named; exits 1 when something is.
index  checks every theme, then writes index.json with its revision raised: every file with its
       size and SHA-256, at the commit that last changed the theme. The themes have to be
       committed, and a theme whose files changed needs a higher version. Prints how to sign it.

openSU itself reads each theme (`opensu --check-theme`): `--opensu` names the program when it is
not on PATH.
"""

import argparse
from pathlib import Path

from catalogue import index
from catalogue.themes import problems_of, themes_in

ROOT = Path(__file__).resolve().parent.parent


def check(ids: list[str], opensu: str) -> bool:
    """Prints each theme's problems; whether there were none."""
    themes = themes_in(ROOT)
    if unknown := set(ids) - {theme.id for theme in themes}:
        raise SystemExit(f"no theme named {', '.join(sorted(unknown))}")
    fine = True
    for theme in themes:
        if ids and theme.id not in ids:
            continue
        problems = problems_of(theme, opensu)
        fine = fine and not problems
        print(f"{theme.id}: {'fine' if not problems else ''}".rstrip())
        for problem in problems:
            print(f"  {problem}")
    return fine


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="catalogue",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    commands = parser.add_subparsers(dest="command", required=True)
    checks = commands.add_parser("check", help="say what is wrong with the themes")
    checks.add_argument("ids", nargs="*", metavar="ID", help="only these themes")
    writes = commands.add_parser("index", help="check every theme and write index.json")
    for command in (checks, writes):
        command.add_argument("--opensu", default="opensu", help="the openSU program")
    args = parser.parse_args()
    if not check(getattr(args, "ids", []), args.opensu):
        return 1
    if args.command == "index":
        if index.write(ROOT):
            print("wrote index.json; now sign it from an openSU checkout:")
            print(f"  uv run --frozen python -m tools.signed_feed sign {ROOT / index.INDEX}")
        else:
            print("index.json is up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
