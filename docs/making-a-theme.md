# How to make a theme

A theme is a folder with a `theme.json` in it. Everything else is optional: a font, sounds, music,
and `theme.lua`, a small script that draws. This page goes from an empty folder to a theme on
screen, then lists what a theme can set.

## 1. The folder

Make a folder for your theme in openSU's themes folder:

| System | Themes folder |
| --- | --- |
| Linux | `~/.local/share/opensu/interface-themes/` |
| Windows | `%APPDATA%\openSU\interface-themes\` |
| macOS | `~/Library/Application Support/openSU/interface-themes/` |

Make `interface-themes` if it is not there. Call your folder `dusk`, and put this in
`dusk/theme.json`:

```json
{
  "format": 1,
  "name": "Dusk",
  "author": "Your name",
  "note": "Warm greys at the end of the day",
  "licence": "MIT",
  "version": "1.0.0",
  "palette": {
    "ground": "#221E2B",
    "groundTop": "#2B2733",
    "groundBottom": "#1B1726",
    "groundDots": false,
    "surface": "#322C3E",
    "control": "#3D364B",
    "controlFocused": "#4A4259",
    "selected": "#6A5A80",
    "ink": "#F3EFF8",
    "inkMuted": "#C6BED3",
    "inkFaint": "#C6BED3",
    "chromeInk": "#F3EFF8",
    "accent": "#FFB27A",
    "onAccent": "#2B1A10",
    "toast": "#3D364B",
    "onToast": "#F3EFF8"
  }
}
```

## 2. See it

In openSU, open Settings › Appearance and step Interface theme to Dusk. That is a theme.

After each change to the files, step to another theme and back: openSU reads the folder again.

A theme with a mistake in it is left out whole, and openSU's log says why, on a line with `theme`
in it. The quickest way to find out is to ask openSU:

```sh
opensu --check-theme ~/.local/share/opensu/interface-themes/dusk
```

It says the theme is fine, or lists what is wrong: an unknown key, a colour that is no colour, words
that are too faint on what they stand on, a script that fails.

## 3. Go further

State only what your theme changes. What you leave out keeps a value that works.

- Start from another theme: copy its folder under a new name. The ones in this repository each do
  something different.
- Change how Home is laid out with `home` and `tiles`. It does more for a look than colours do.
- Add a font: put a `.ttf` or `.otf` in the folder and name it in `type.face`. Capitals about 0.70
  of the font's size sit best on their lines.
- Draw behind everything with `theme.lua`, below.

## `theme.json`

UTF-8, at most 64 KB. Colours are `#RRGGBB` or `#RRGGBBAA`. Lengths are in dp, which are the same size
to the eye on every screen. An unknown key refuses the theme, so a typing mistake never goes unseen.

| Key | Value |
| --- | --- |
| `format` | `1`. Required |
| `name` | What openSU shows, at most 48 bytes. Required |
| `author`, `note` | Who made it, and one line about it, at most 160 bytes each |
| `licence`, `version` | At most 48 and 24 bytes. The catalogue needs both; a version is like `1.0.0` |
| `palette` | The colours, below |
| `light`, `dark` | The theme's two sides, below. Both or neither |
| `type` | `face`: a `.ttf` or `.otf` in the folder, at most 16 MB. `title`, `heading`, `body`, `caption`, `value`, `hint`, `toast`: text sizes, 6 to 64 |
| `shape` | `radius` and `smallRadius`, how round corners are (0 to 40); `outline`, `focusRing`, `focusGap` (0 to 8) |
| `spacing` | `gap`, `pad`, `section` (0 to 64); `rowHeight`, `compactRowHeight` (to 160); `sidebarWidth`, `contentWidth`, `dialogWidth` (to 1200); `hintBarHeight` (20 to 120) |
| `tiles` | `style`: `glass`, `channel` (a glossy tile with a thin edge) or `label` (a flat card with the name under the picture). `grow`: the focused tile's scale, 1 to 1.3. `body`, `edge`, `well` (an empty slot) and `focus`: colours. `aspect`: width over height on a page of set columns, 1 to 2 |
| `home` | `style`: `tiles`, `showcase`, `wall` or `split`. `lightArt`: `true` lets a light theme's Showcase be light. `scroll`: `scrolling` or `pages`. `columns` (1 to 8), `rows` (1 to 6) and `fill` (`rows` or `columns`): the page in pages. `clockBar`: a band with the time along the bottom. `pillClock`: the time in the top bar |
| `showcase` | For the `showcase` style. `art`: `false` leaves out the game's art and makes the covers large. `covers`: `upright` or `square`. `names`: names under the covers. `ring`: `ink` or `accent` |
| `gameColours` | Whether the theme may take the focused game's colours: `true`, `false`, or `"full"` for every colour of it. Left out, a theme that names its `accent` keeps its own |
| `sounds` | `set`: `marimba`, `glass` or `pluck`. `folder`: a folder in the theme with sounds of your own, below |
| `music` | An Ogg Vorbis or WAV loop in the folder, at most 16 MB. It plays behind the menus when the player has Menu music on |

A player who picked a Home layout or sounds of their own keeps them until they choose a theme again.

### Light and dark

A theme can have a light and a dark side. The player picks one with Dark mode, under Interface theme; a theme with neither has
one look and no such switch. Put what differs in `light` and `dark`, and everything else outside them, once:

```json
{
  "palette": { "accent": "#C2403F", "groundDots": false },
  "light": { "palette": { "ground": "#FBE3C4", "ink": "#33203F" } },
  "dark": { "palette": { "ground": "#1F1C3D", "ink": "#FFF1DD" } }
}
```

- A side sets colours alone: `palette`, `body`, `edge`, `well` and `focus` of `tiles`, and `lightArt` of `home`. The layout,
  the font and the sounds are the same on both.
- A colour stands in the shared part or in the sides, never in both.
- The check measures both sides.
- `theme.lua` draws both. Colours of the palette follow by themselves; for colours of its own, ask `d.dark`.

Give a theme a second side only when it looks as good as the first. One good look is a whole theme.
[Papercut](../themes/papercut) has two: day and night.

### Colours

| Key | Colours |
| --- | --- |
| `ground` | The menus' ground |
| `groundTop`, `groundBottom` | Home's ground, from top to bottom |
| `washStart`, `washEnd` | A wash over the ground from its top left and bottom right corners |
| `groundDots` | `true` or `false`: a grid of dots over the ground |
| `surface` | Cards and lists |
| `control`, `controlFocused` | Buttons and fields, and the same with the focus on them |
| `selected` | The tab or choice that is on |
| `ink`, `inkMuted`, `inkFaint` | Words, second lines, and what is switched off |
| `chromeInk` | The top bar and the button hints |
| `accent`, `accentEnd`, `onAccent` | Switches, sliders and progress, from left to right, and what stands on them |
| `accentInk` | The accent as words, such as a setting's value |
| `focusFill`, `focusFillEnd`, `onFocus` | The focused row, from left to right, and the words on it |
| `focusRing` | The ring round what has the focus |
| `track` | What a slider or a progress bar runs along |
| `divider`, `cardShadow`, `scrim` | Lines between rows, the shadow under cards, the veil behind a dialog |
| `toast`, `onToast`, `toastError`, `onToastError` | Messages, and messages of something that failed |
| `danger` | Buttons that delete |

Name `accent` alone and the ring, the focused row and the value colour follow it. Name `accentEnd` or
`focusFillEnd` too for a gradient.

Words need a contrast of 4.5 to 1 on what they stand on. The check measures these pairs: `ink` and
`inkMuted` on `surface`, `ground` and the washes; `ink` on `selected`; `accentInk` on `surface`;
`onFocus` on `focusFill` and `focusFillEnd`; `chromeInk` on `groundTop` and `groundBottom`; and the
messages' words on theirs. `selected` must also stand out from `ground`.

### Sounds of your own

`sounds.folder` names a folder of Ogg Vorbis files, at most 4 MB each, any of: `navigation.ogg`,
`open.ogg`, `close.ogg`, `context-menu.ogg`, `launch.ogg`, `enter.ogg`, `exit.ogg`, `section-1.ogg`,
`section-2.ogg`, `section-3-5.ogg`, `section-6-11.ogg`, `section-12-plus.ogg`. One you leave out plays
from `set`. Keep them quiet and short: `navigation` is heard at every step.

## `theme.lua`

The script returns a table with a function for each layer it draws:

```lua
return {
  ground = function(d)
    -- A low sun, and the land in front of it.
    local r = d.height * 0.2
    d:box(d.width * 0.7 - r, d.height * 0.6 - r, 2 * r, 2 * r, r, "#FFB27A", 0.35)
    d:fill({0, d.height, 0, d.height * 0.7, d.width, d.height * 0.85, d.width, d.height}, "groundBottom")
  end,
}
```

| Layer | Where |
| --- | --- |
| `ground` | Over the ground of Home and Library, under everything on it. Settings and other pages keep a plain ground |
| `edge` | In the `showcase` style, over the lower edge of the game's art and under the covers |

The function is called with a pen. It draws once, and again only when the window or the layout
changes, so nothing moves by itself and a still screen costs nothing.

| On the pen | What it is |
| --- | --- |
| `d.width`, `d.height` | The window, in dp |
| `d.rows` | How far down Showcase's covers start |
| `d.dark` | `true` when the theme shows its dark side |
| `d:fill({x, y, x, y, ...}, colour, opacity)` | A filled shape. It has to be convex: cut a hollow one into parts |
| `d:line({x, y, x, y, ...}, width, colour, opacity)` | A line through the points |
| `d:box(x, y, width, height, radius, colour, opacity, to, toOpacity, across)` | A box. With `to`, it fades from `colour` at the top to `to` at the bottom, or from left to right when `across` is `true` |

A colour is a key of the palette (`"accent"`), which follows the game's colours where the theme does, or
`"#RRGGBB"`. Opacity is 0 to 1, and 1 when left out.

What the script may use, and how much:

- Lua's basics (`ipairs`, `pairs`, `type`, `tostring` and the like) and `math`. There is no `string`, `table`, `io`, `os`
  or `require`: a theme reads no files, runs no programs and goes to no network. Add to a list with
  `list[#list + 1] = value`.
- 256 KB of source, 8 MB of memory, 5 million instructions and 150 ms for each drawing.
- 20,000 points in each layer. A line has as many points as you give it, a box counts as four.

A script that breaks a limit or fails is left out: the theme shows without it, and openSU says so.

Things worth knowing:

- Windows differ a lot. A handheld is about 850 x 530 dp, a phone held upright 360 x 800, a TV 2560 x 1440. Work from
  `d.width` and `d.height`, and look at a narrow window too.
- `math.random` gives a different picture each time. For stars that stay put, make the number from the count:
  `local v = math.sin(i * 12.9898) * 43758.5453; v = v - math.floor(v)`.
- Two filled shapes side by side can show a hairline between them. Let the first reach one dp under the next.
- In `pages`, start `home.rows` from 2. A phone on its side is short: three rows make its tiles tiny and leave space
  empty below them. A taller screen adds rows by itself.
- Words stand on the ground along the top and the bottom, and in the `showcase` style on the left above the covers.
  Keep the drawing faint there, or close in tone to the ground.

## Share it

[Submit it](../README.md#submit-one), and it shows under Get more themes for everyone.
