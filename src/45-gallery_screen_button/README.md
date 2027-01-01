# gallery screen + button

**Type:** Sprite · **Target index in `project.json`:** 45 · **Blocks:** 100 · **Scripts / stacks:** 10 · **Custom block definitions:** 2

[Source tree](../../SOURCE_TREE.md) · [All scripts on one page](scripts.md) · [Exact `target.json`](target.json) · [Block provenance map](block-map.json)

## How this folder maps to Scratch

- `scripts/*.scr` — readable, indented decompilation of each top-level script/stack. Original Scratch notes appear as `# Scratch note:` comments.
- `scripts.md` — the same scripts concatenated on one GitHub-friendly page.
- `target.json` — every original field of this target **except `blocks`**: variables, lists, costumes, sounds, comments, coordinates, and sprite properties, byte-value faithful.
- `block-map.json` — maps emitted line numbers back to exact Scratch block IDs.
- `../../project/project.json` — the complete canonical block graph (nothing removed).
- `../../assets/` — the original image/audio files referenced by the tables below.

## Properties

| Property | Value |
|---|---|
| `volume` | `100` |
| `layerOrder` | `39` |
| `currentCostume` | `1` |
| `visible` | `false` |
| `x` | `0` |
| `y` | `0` |
| `size` | `100` |
| `direction` | `90` |
| `rotationStyle` | `"all around"` |
| `draggable` | `false` |

## Variables (2)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `clone id` `` | `clone id` | sprite-local | `"0"` | `?%=km}RS4(qL__k6U_h$` |
| `` `allow key?` `` | `allow key?` | sprite-local | `"0"` | `(B%.^C8oP`T(wemV%V{R` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (2)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `%=nv7=u1B+EyE6s5..I.` | `change page by (page)` | page | yes | [open](scripts/003_define_change_page_by_arg.scr) |
| `;RuGemZNZ*iv-xfWsRkw` | `setup` | — | yes | [open](scripts/009_define_setup.scr) |

## Scripts and top-level stacks (10)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | key hat | when right arrow key pressed | 3 | 6 | `(-638, -509)` | [`001_when_right_arrow_key_pressed.scr`](scripts/001_when_right_arrow_key_pressed.scr) |
| 002 | key hat | when left arrow key pressed | 3 | 6 | `(-1230, -497)` | [`002_when_left_arrow_key_pressed.scr`](scripts/002_when_left_arrow_key_pressed.scr) |
| 003 | custom block definition | define change page by %s | 14 | 24 | `(-1656, -293)` | [`003_define_change_page_by_arg.scr`](scripts/003_define_change_page_by_arg.scr) |
| 004 | click hat | when this sprite clicked | 5 | 7 | `(-900, -93)` | [`004_when_this_sprite_clicked.scr`](scripts/004_when_this_sprite_clicked.scr) |
| 005 | green-flag hat | when green flag clicked | 7 | 7 | `(51, -20)` | [`005_when_green_flag_clicked.scr`](scripts/005_when_green_flag_clicked.scr) |
| 006 | clone hat | when I start as a clone | 10 | 11 | `(-594, 230)` | [`006_when_I_start_as_a_clone.scr`](scripts/006_when_I_start_as_a_clone.scr) |
| 007 | broadcast hat | when I receive close | 5 | 5 | `(453, 395)` | [`007_when_I_receive_close.scr`](scripts/007_when_I_receive_close.scr) |
| 008 | broadcast hat | when I receive gallery | 8 | 8 | `(48, 408)` | [`008_when_I_receive_gallery.scr`](scripts/008_when_I_receive_gallery.scr) |
| 009 | custom block definition | define setup | 12 | 15 | `(447, 806)` | [`009_define_setup.scr`](scripts/009_define_setup.scr) |
| 010 | broadcast hat | when I receive close | 8 | 8 | `(37, 922)` | [`010_when_I_receive_close.scr`](scripts/010_when_I_receive_close.scr) |

## Costumes (4)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | 0 | `svg` | `(245.5, 186.32)` | [7b730ddddab1d5e978335bc65f0620b8.svg](../../assets/costumes/7b730ddddab1d5e978335bc65f0620b8.svg) |
| 2 | 1 | `svg` | `(245.5, 186.32)` | [65431dfc74d35b79fb24579bd2612181.svg](../../assets/costumes/65431dfc74d35b79fb24579bd2612181.svg) |
| 3 | prev | `svg` | `(17.17, 40.73)` | [894921da1e51d05b160082d75f6fc36b.svg](../../assets/costumes/894921da1e51d05b160082d75f6fc36b.svg) |
| 4 | next | `svg` | `(17.17, 40.73)` | [a2290577c59e139ab57af5d462df2faa.svg](../../assets/costumes/a2290577c59e139ab57af5d462df2faa.svg) |

## Sounds (1)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | pop | `wav` | 0.02 | 44100 | [83a9787d4cb6f3b7632b4ddfebf74367.wav](../../assets/sounds/83a9787d4cb6f3b7632b4ddfebf74367.wav) |

## Stage monitors tied to this target's variables/lists (2)

| Mode | Label | Visible | Position (x, y) | Initial displayed value |
|---|---|---|---|---|
| default | clone id | False | `(5, 5)` | `0` |
| default | allow key? | False | `(5, 5)` | `0` |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **100**
- Accounted for: **100** (`0` unaccounted)
- Rendered in code/reporters/menus: **97**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **3**
