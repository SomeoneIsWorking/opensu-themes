# Themes for openSU

Interface themes for [openSU](https://github.com/SomeoneIsWorking/opensu), a game launcher for the TV and handhelds. A theme sets
the colours, the font, the shapes, how Home is laid out, the sounds, and what is drawn behind it
all.

In openSU they are under Settings › Appearance › Get more themes.

| | |
| --- | --- |
| [![Broadsheet](docs/themes/images/broadsheet-home.jpg)](docs/themes/broadsheet.md) | **[Broadsheet](docs/themes/broadsheet.md)**<br>A newspaper: ink on warm paper, thin column rules, and one red for whatever has the focus. Covers stand upright with their names under them, square corners everywhere. |
| [![Papercut](docs/themes/images/papercut-light-home.jpg)](docs/themes/papercut.md)<br>[![Papercut at night](docs/themes/images/papercut-dark-home.jpg)](docs/themes/papercut.md) | **[Papercut](docs/themes/papercut.md)**<br>Layers of cut paper. By day a low sun over orange hills, by night the moon over blue ones; Dark mode in openSU switches between them. The letters look drawn by hand. |
| [![Phosphor](docs/themes/images/phosphor-home.jpg)](docs/themes/phosphor.md) | **[Phosphor](docs/themes/phosphor.md)**<br>A green screen terminal: one colour on near black, faint scanlines, square corners and letters of one width. Home is a grid of tiles in pages. |
| [![Skyline](docs/themes/images/skyline-home.jpg)](docs/themes/skyline.md) | **[Skyline](docs/themes/skyline.md)**<br>A city at dusk under the wide picture of the game in focus, its windows lit. Pink runs into orange on whatever is selected. |

Each theme has a page with more pictures.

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

The theme's page with its pictures (`docs/themes/<id>.md`) is made when it is accepted.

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

The pictures on the themes' pages come from openSU's checkout too, on the library of whoever runs it; look
at each one before publishing it:

```sh
uv run --frozen --group art python -m tools.screenshots.theme_pages ../opensu-themes/themes/<id> \
    --out ../opensu-themes/docs/themes/images --game steam:<app id> --opensu <openSU> --assets <its share/opensu>
```

The commits the index names have to stay: after a history rewrite, write and sign it again.

`uv run --frozen pytest` runs the checks of the tool itself.

## Licence

The tool, the documentation and the themes by openSU are under the [MIT licence](LICENSE). A theme by someone else is under
the licence its `theme.json` names. Fonts are under the SIL Open Font License, its text beside each
one.

Built with AI assistance (Claude and other LLMs).
