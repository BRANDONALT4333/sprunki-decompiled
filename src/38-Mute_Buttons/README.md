# Mute Buttons

**Type:** Sprite · **Target index in `project.json`:** 38 · **Blocks:** 334 · **Scripts / stacks:** 15 · **Custom block definitions:** 6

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
| `layerOrder` | `29` |
| `currentCostume` | `4` |
| `visible` | `false` |
| `x` | `240` |
| `y` | `-40` |
| `size` | `80` |
| `direction` | `90` |
| `rotationStyle` | `"all around"` |
| `draggable` | `false` |

## Variables (1)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Buttons Numba` `` | `Buttons Numba` | sprite-local | `8` | ``G|Y+{~`mhYFoNJ^FnkH` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (6)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `6whGmjJa*.}2hafqYjA9` | `DO IT` | — | yes | [open](scripts/002_define_DO_IT.scr) |
| `P]WDp7PZ|^+S(,oy{U-k` | `Solo Function` | — | no | [open](scripts/010_define_Solo_Function.scr) |
| `g(b2#iIm_C;S#ac{*Vd]` | `Solo (Unmute)` | — | yes | [open](scripts/011_define_Solo_Unmute.scr) |
| `i|72#cAdNOk{yh^/Hf)8` | `Solo (Select)` | — | yes | [open](scripts/013_define_Solo_Select.scr) |
| `O-)U4G5+~y4mDkU}3X)/` | `remove function for non-x button users` | — | yes | [open](scripts/014_define_remove_function_for_non-x_button_users.scr) |
| `5~?%_^xUevVmo(s64i*}` | `Remove Function` | — | yes | [open](scripts/015_define_Remove_Function.scr) |

## Scripts and top-level stacks (15)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | green-flag hat | when green flag clicked | 2 | 2 | `(-96, -582)` | [`001_when_green_flag_clicked.scr`](scripts/001_when_green_flag_clicked.scr) |
| 002 | custom block definition | define DO IT | 29 | 37 | `(73, -572)` | [`002_define_DO_IT.scr`](scripts/002_define_DO_IT.scr) |
| 003 | top-level stack (no event hat) | stack sensing_mousey | 1 | 1 | `(-640, 581)` | [`003_stack_sensing_mousey.scr`](scripts/003_stack_sensing_mousey.scr) |
| 004 | clone hat | when I start as a clone | 23 | 67 | `(-2616, 618)` | [`004_when_I_start_as_a_clone.scr`](scripts/004_when_I_start_as_a_clone.scr) |
| 005 | clone hat | when I start as a clone | 9 | 12 | `(361, 868)` | [`005_when_I_start_as_a_clone.scr`](scripts/005_when_I_start_as_a_clone.scr) |
| 006 | clone hat | when I start as a clone | 34 | 98 | `(33, 1478)` | [`006_when_I_start_as_a_clone.scr`](scripts/006_when_I_start_as_a_clone.scr) |
| 007 | top-level stack (no event hat) | stack data_replaceitemoflist | 1 | 1 | `(985, 1479)` | [`007_stack_data_replaceitemoflist.scr`](scripts/007_stack_data_replaceitemoflist.scr) |
| 008 | top-level stack (no event hat) | stack data_itemoflist | 1 | 1 | `(-612, 1641)` | [`008_stack_data_itemoflist.scr`](scripts/008_stack_data_itemoflist.scr) |
| 009 | top-level stack (no event hat) | stack control_if_else | 5 | 13 | `(1937, 2304)` | [`009_stack_control_if_else.scr`](scripts/009_stack_control_if_else.scr) |
| 010 | custom block definition | define Solo Function | 19 | 42 | `(-837, 2321)` | [`010_define_Solo_Function.scr`](scripts/010_define_Solo_Function.scr) |
| 011 | custom block definition | define Solo (Unmute) | 4 | 5 | `(-1283, 2337)` | [`011_define_Solo_Unmute.scr`](scripts/011_define_Solo_Unmute.scr) |
| 012 | broadcast hat | when I receive Remove polo function but not from the button, from just clicking on them like a normal human being | 6 | 17 | `(1338, 2809)` | [`012_when_I_receive_Remove_polo_function_but_not_from_c97e8a.scr`](scripts/012_when_I_receive_Remove_polo_function_but_not_from_c97e8a.scr) |
| 013 | custom block definition | define Solo (Select) | 5 | 6 | `(-1360, 2993)` | [`013_define_Solo_Select.scr`](scripts/013_define_Solo_Select.scr) |
| 014 | custom block definition | define remove function for non-x button users | 14 | 21 | `(1740, 3104)` | [`014_define_remove_function_for_non-x_button_users.scr`](scripts/014_define_remove_function_for_non-x_button_users.scr) |
| 015 | custom block definition | define Remove Function | 8 | 11 | `(983, 3237)` | [`015_define_Remove_Function.scr`](scripts/015_define_Remove_Function.scr) |

## Costumes (5)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | Base | `svg` | `(34.81, 11.13)` | [9803b5d3d73856f9961959093454b2b1.svg](../../assets/costumes/9803b5d3d73856f9961959093454b2b1.svg) |
| 2 | Mute | `svg` | `(6.5, 5.35)` | [73903442b0f1ccf295e8d77861b01931.svg](../../assets/costumes/73903442b0f1ccf295e8d77861b01931.svg) |
| 3 | Solo | `svg` | `(5.65, 5.45)` | [7a86c3b3e1fd3e3bef80bb5cd5cd1df2.svg](../../assets/costumes/7a86c3b3e1fd3e3bef80bb5cd5cd1df2.svg) |
| 4 | Remove | `svg` | `(4.59, 4.59)` | [5d14b470589678ccbc9c5dd1e638aea9.svg](../../assets/costumes/5d14b470589678ccbc9c5dd1e638aea9.svg) |
| 5 | OG | `svg` | `(0, 0)` | [cd21514d0531fdffb22204e0ec5ed84a.svg](../../assets/costumes/cd21514d0531fdffb22204e0ec5ed84a.svg) |

## Sounds (1)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | pop | `wav` | 0.02 | 44100 | [83a9787d4cb6f3b7632b4ddfebf74367.wav](../../assets/sounds/83a9787d4cb6f3b7632b4ddfebf74367.wav) |

## Stage monitors tied to this target's variables/lists (1)

| Mode | Label | Visible | Position (x, y) | Initial displayed value |
|---|---|---|---|---|
| default | Buttons Numba | False | `(5, 212)` | `0` |

## Original Scratch comments

- Total comments in this target: **13**
- Attached notes preserved inline in `.scr` scripts: **13**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **334**
- Accounted for: **334** (`0` unaccounted)
- Rendered in code/reporters/menus: **334**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **0**
