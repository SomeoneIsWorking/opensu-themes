# Themes for openSU

Interface themes for [openSU](https://github.com/SomeoneIsWorking/opensu), a game launcher for the TV and handhelds. A theme sets
the colours, the font, the shapes, how Home is laid out, the sounds, and what is drawn behind it
all.

In openSU they are under Settings › Appearance › Get more themes.

| Theme | Look |
| --- | --- |
| [Broadsheet](themes/broadsheet) | A newspaper: ink on paper, column rules and an old book face |
| [Papercut](themes/papercut) | Layers of cut paper, by day and by night: a low sun or the moon, hills and hand lettering |
| [Phosphor](themes/phosphor) | A green screen terminal: scanlines, square corners and plain type |
| [Skyline](themes/skyline) | A city at dusk in front of the game's art, its windows lit |

## Make one

[How to make a theme](docs/making-a-theme.md) starts from an empty folder and ends with your theme
on screen. It takes a text editor and openSU, nothing to build.

## Submit one

1. Fork this repository and put your theme's folder in `themes/<id>/`. The id is the folder's name:
   small letters, digits and `-`, at most 40.
2. Fill in `name`, `author`, `licence`, `note` and `version` in `theme.json`.
3. Add `preview.jpg` or `preview.png`: 1280x720, at most 600 KB, a picture of Home in your theme.
   Show no game art you may not share. A theme with two sides shows the one it looks best on.
4. Check it: `uv run --frozen python -m catalogue check <id>`. This needs
   [uv](https://docs.astral.sh/uv/) and openSU (`--opensu PATH` when it is not on your PATH).
5. Open a pull request with one theme in it. Leave `index.json` as it is: it is written and signed
   when the theme is accepted.

To change a theme that is here already, raise its `version`: openSU offers the new files as an
update.

What a theme has to be:

- Your own work, or work whose licence allows sharing it. A font comes with its licence's text
  beside it (`<Font>-OFL.txt`). No other company's art, logos, sounds or names.
- Readable. The check measures the contrast of every pair of colours openSU writes with, on both sides of a theme that has two. What
  `theme.lua` draws behind words is looked at by eye, so keep it quiet there.
- Complete on every screen: a handheld, a wide phone, a phone held upright and a TV.

## For maintainers

`uv run --frozen python -m catalogue index` checks every theme and writes `index.json`: each file with its size and
SHA-256, and the commit it is read at. openSU ignores an index that is not signed, so sign it from an
openSU checkout and commit both files together:

```sh
uv run --frozen python -m tools.signed_feed sign ../opensu-themes/index.json
```

The commits the index names have to stay: after a history rewrite, write and sign it again.

`uv run --frozen pytest` runs the checks of the tool itself.

## Licence

The tool, the documentation and the themes by openSU are under the [MIT licence](LICENSE). A theme by someone else is under
the licence its `theme.json` names. Fonts are under the SIL Open Font License, its text beside each
one.

Built with AI assistance (Claude and other LLMs).
