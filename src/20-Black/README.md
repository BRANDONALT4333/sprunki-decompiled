# Black?

**Type:** Sprite · **Target index in `project.json`:** 20 · **Blocks:** 134 · **Scripts / stacks:** 13 · **Custom block definitions:** 5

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
| `layerOrder` | `27` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `130` |
| `y` | `-214.155456596781` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `-c6?9Gd9AH1!zq#ka/J=` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"6"` | `iY@x:9-akvVBr3xjgzNR` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"0"` | `nB)AW_-*E{9{N7gSr{x6` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (5)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `~fNo0hF])Fa.yHB@pnJ%` | `Switch Costume (cos)` | cos | yes | [open](scripts/001_define_Switch_Costume_arg.scr) |
| `qb` | `play loop (loop)` | loop | no | [open](scripts/002_define_play_loop_arg.scr) |
| `DR=yA*2!H!9a!X?dVq,Z` | `function` | — | yes | [open](scripts/005_define_function.scr) |
| `XvM`7iKQ1`I%lu)yQH^e` | `Stuff (loop)` | loop | yes | [open](scripts/010_define_Stuff_arg.scr) |
| `qk` | `go down` | — | no | [open](scripts/013_define_go_down.scr) |

## Scripts and top-level stacks (13)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Switch Costume %s | 6 | 11 | `(1669, -397)` | [`001_define_Switch_Costume_arg.scr`](scripts/001_define_Switch_Costume_arg.scr) |
| 002 | custom block definition | define play loop %s | 2 | 4 | `(639, -47)` | [`002_define_play_loop_arg.scr`](scripts/002_define_play_loop_arg.scr) |
| 003 | green-flag hat | when green flag clicked | 2 | 2 | `(-173, -3)` | [`003_when_green_flag_clicked.scr`](scripts/003_when_green_flag_clicked.scr) |
| 004 | broadcast hat | when I receive Kill someone | 3 | 4 | `(41, 0)` | [`004_when_I_receive_Kill_someone.scr`](scripts/004_when_I_receive_Kill_someone.scr) |
| 005 | custom block definition | define function | 3 | 4 | `(1458, 3)` | [`005_define_function.scr`](scripts/005_define_function.scr) |
| 006 | broadcast hat | when I receive Start Polo | 19 | 28 | `(1682, 204)` | [`006_when_I_receive_Start_Polo.scr`](scripts/006_when_I_receive_Start_Polo.scr) |
| 007 | broadcast hat | when I receive Start Polo | 21 | 25 | `(48, 240)` | [`007_when_I_receive_Start_Polo.scr`](scripts/007_when_I_receive_Start_Polo.scr) |
| 008 | broadcast hat | when I receive Loop 1 | 4 | 6 | `(677, 746)` | [`008_when_I_receive_Loop_1.scr`](scripts/008_when_I_receive_Loop_1.scr) |
| 009 | broadcast hat | when I receive Loop 2 | 4 | 6 | `(675, 1092)` | [`009_when_I_receive_Loop_2.scr`](scripts/009_when_I_receive_Loop_2.scr) |
| 010 | custom block definition | define Stuff %s | 8 | 11 | `(1625, 1362)` | [`010_define_Stuff_arg.scr`](scripts/010_define_Stuff_arg.scr) |
| 011 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`011_when_this_sprite_clicked.scr`](scripts/011_when_this_sprite_clicked.scr) |
| 012 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`012_when_I_receive_Restart.scr`](scripts/012_when_I_receive_Restart.scr) |
| 013 | custom block definition | define go down | 13 | 20 | `(48, 2024)` | [`013_define_go_down.scr`](scripts/013_define_go_down.scr) |

## Costumes (1)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(65.16, 133.61)` | [08bc20f75cb5b089296dc66c5418096c.svg](../../assets/costumes/08bc20f75cb5b089296dc66c5418096c.svg) |

## Sounds (2)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | creepy1 | `wav` | 12.99 | 44100 | [3b725f348a5b90f2190ff1c50709f1cd.wav](../../assets/sounds/3b725f348a5b90f2190ff1c50709f1cd.wav) |
| 2 | creepy2 | `wav` | 13.01 | 44100 | [f064ef28df9cde45030240be85bb9c0d.wav](../../assets/sounds/f064ef28df9cde45030240be85bb9c0d.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **134**
- Accounted for: **134** (`0` unaccounted)
- Rendered in code/reporters/menus: **128**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **6**
