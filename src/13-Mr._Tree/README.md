# Mr. Tree

**Type:** Sprite · **Target index in `project.json`:** 13 · **Blocks:** 194 · **Scripts / stacks:** 16 · **Custom block definitions:** 7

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
| `volume` | `0` |
| `layerOrder` | `22` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `0` |
| `y` | `-209.79192347077813` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `0RsU7qxd}%*lEOIUxFO]` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"4"` | `s{2_87^kr?Dj%HM9!*%+` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"0"` | `[F},Q/3`],lZ0tNl|F?8` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (7)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `wp|pDh1g#NKdfy=tCP{s` | `Stuff (loop)` | loop | yes | [open](scripts/001_define_Stuff_arg.scr) |
| `G[TqyLiiyp}!LW%mQ|!`` | `function` | — | yes | [open](scripts/002_define_function.scr) |
| `az1Siw^v)W^sFp7PF]v5` | `Switch Costume (cos)` | cos | yes | [open](scripts/005_define_Switch_Costume_arg.scr) |
| `oJ` | `play loop (loop)` | loop | no | [open](scripts/008_define_play_loop_arg.scr) |
| `3Ldlp:LgZAgEq[XiyTKr` | `same` | — | no | [open](scripts/009_define_same.scr) |
| `qdjRdhOyt0?}SK)?e_Tk` | `loop stuff (loop)` | loop | no | [open](scripts/011_define_loop_stuff_arg.scr) |
| `oS` | `go down` | — | no | [open](scripts/016_define_go_down.scr) |

## Scripts and top-level stacks (16)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Stuff %s | 8 | 11 | `(996, -226)` | [`001_define_Stuff_arg.scr`](scripts/001_define_Stuff_arg.scr) |
| 002 | custom block definition | define function | 3 | 4 | `(58, -201)` | [`002_define_function.scr`](scripts/002_define_function.scr) |
| 003 | broadcast hat | when I receive Kill someone | 3 | 4 | `(-442, 15)` | [`003_when_I_receive_Kill_someone.scr`](scripts/003_when_I_receive_Kill_someone.scr) |
| 004 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(44, 44)` | [`004_when_I_receive_Phase_2.scr`](scripts/004_when_I_receive_Phase_2.scr) |
| 005 | custom block definition | define Switch Costume %s | 9 | 15 | `(1722, 54)` | [`005_define_Switch_Costume_arg.scr`](scripts/005_define_Switch_Costume_arg.scr) |
| 006 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`006_when_green_flag_clicked.scr`](scripts/006_when_green_flag_clicked.scr) |
| 007 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 240)` | [`007_when_I_receive_Start_Polo.scr`](scripts/007_when_I_receive_Start_Polo.scr) |
| 008 | custom block definition | define play loop %s | 6 | 12 | `(569, 327)` | [`008_define_play_loop_arg.scr`](scripts/008_define_play_loop_arg.scr) |
| 009 | custom block definition | define same | 26 | 27 | `(1069, 673)` | [`009_define_same.scr`](scripts/009_define_same.scr) |
| 010 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1576, 963)` | [`010_when_I_receive_Start_Polo.scr`](scripts/010_when_I_receive_Start_Polo.scr) |
| 011 | custom block definition | define loop stuff %s | 7 | 13 | `(-506, 1059)` | [`011_define_loop_stuff_arg.scr`](scripts/011_define_loop_stuff_arg.scr) |
| 012 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(64, 1332)` | [`012_when_I_receive_Loop_1.scr`](scripts/012_when_I_receive_Loop_1.scr) |
| 013 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(358, 1340)` | [`013_when_I_receive_Loop_2.scr`](scripts/013_when_I_receive_Loop_2.scr) |
| 014 | click hat | when this sprite clicked | 2 | 2 | `(30, 1544)` | [`014_when_this_sprite_clicked.scr`](scripts/014_when_this_sprite_clicked.scr) |
| 015 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`015_when_I_receive_Restart.scr`](scripts/015_when_I_receive_Restart.scr) |
| 016 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`016_define_go_down.scr`](scripts/016_define_go_down.scr) |

## Costumes (10)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(132.33, 274.33)` | [1ccf355435482ae38d24bd5b948ef417.svg](../../assets/costumes/1ccf355435482ae38d24bd5b948ef417.svg) |
| 2 | idle2 | `svg` | `(131.33, 273.33)` | [7b2e0217b2e1e623f5d0cec8230b492c.svg](../../assets/costumes/7b2e0217b2e1e623f5d0cec8230b492c.svg) |
| 3 | anim | `svg` | `(132.33, 277.33)` | [6de0edacbb5dfae68fcc8f4c18d52e31.svg](../../assets/costumes/6de0edacbb5dfae68fcc8f4c18d52e31.svg) |
| 4 | anim2 | `svg` | `(133.33, 276.33)` | [07e737b35d6a6d08abcdf03b578d82d8.svg](../../assets/costumes/07e737b35d6a6d08abcdf03b578d82d8.svg) |
| 5 | anim3 | `svg` | `(131.33, 276.33)` | [75dbe5dabdde8476aab2a8ffdde6af6f.svg](../../assets/costumes/75dbe5dabdde8476aab2a8ffdde6af6f.svg) |
| 6 | anim4 | `svg` | `(131.83, 268.33)` | [e510b837d2c1ac3b33039414f2edfb6e.svg](../../assets/costumes/e510b837d2c1ac3b33039414f2edfb6e.svg) |
| 7 | anim5 | `svg` | `(132.83, 272.33)` | [acea95dff466e691b961b547385ddc47.svg](../../assets/costumes/acea95dff466e691b961b547385ddc47.svg) |
| 8 | anim6 | `svg` | `(131.83, 272.33)` | [90f4afb1ff73ee4ed2fe5b1d3438ce75.svg](../../assets/costumes/90f4afb1ff73ee4ed2fe5b1d3438ce75.svg) |
| 9 | anim7 | `svg` | `(132.83, 274.33)` | [e38e614c6c148f99bcf3840ff698e623.svg](../../assets/costumes/e38e614c6c148f99bcf3840ff698e623.svg) |
| 10 | anim8 | `svg` | `(131.83, 274.33)` | [a6114f9bb59f2e20da26ff545073f816.svg](../../assets/costumes/a6114f9bb59f2e20da26ff545073f816.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | organ1 | `wav` | 5.28 | 44100 | [d690ea637972fe97870d672dca854c80.wav](../../assets/sounds/d690ea637972fe97870d672dca854c80.wav) |
| 2 | organ2 | `wav` | 5.28 | 44100 | [81c754a5cfcf08ac3f91019a98906574.wav](../../assets/sounds/81c754a5cfcf08ac3f91019a98906574.wav) |
| 3 | slow organ1 | `wav` | 9.01 | 44100 | [25657e6a259b97b2d0d4f9b24c1eba1e.wav](../../assets/sounds/25657e6a259b97b2d0d4f9b24c1eba1e.wav) |
| 4 | slow organ2 | `wav` | 9.03 | 44100 | [9c67f8a107d42ff01b38fb0b222c133c.wav](../../assets/sounds/9c67f8a107d42ff01b38fb0b222c133c.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **194**
- Accounted for: **194** (`0` unaccounted)
- Rendered in code/reporters/menus: **187**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
