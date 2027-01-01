# Fun Bot

**Type:** Sprite · **Target index in `project.json`:** 4 · **Blocks:** 317 · **Scripts / stacks:** 18 · **Custom block definitions:** 8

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
| `layerOrder` | `16` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `0` |
| `y` | `-212.28293754288433` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (6)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics`[id:KuoF00XU] `` | `Graphics` | sprite-local | `-40` | `Ku:[#oF00XU+yvAH#dG#` |
| `` `Polo Im On RN`[id:X8SBNnMZ] `` | `Polo Im On RN` | sprite-local | `"4"` | `X:/8S[BNnM#ZugzwrN^C` |
| `` `MuteEnable`[id:2IqwjGte] `` | `MuteEnable` | sprite-local | `"1"` | `2Iqw?jGte-T|S~sR2sG;` |
| `` `Graphics`[id:wOF3kiLF] `` | `Graphics` | sprite-local | `0` | `wO|F3|#kiLF}*!9XwTBS` |
| `` `Polo Im On RN`[id:ygT1HrYK] `` | `Polo Im On RN` | sprite-local | `0` | `}ygT1=Hr(YK,2q~D:Dp1` |
| `` `MuteEnable`[id:kfNIzUbP] `` | `MuteEnable` | sprite-local | `0` | `kfNIz-UbP[f(Yrfg!*o%` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (8)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| ``Nhh[CpAV)tEGCbtF]tu` | `Switch Costume (cos)` | cos | yes | [open](scripts/001_define_Switch_Costume_arg.scr) |
| `Nn`%YTgtwHq_^NAF?KMl` | `Stuff (loop)` | loop | yes | [open](scripts/003_define_Stuff_arg.scr) |
| `_VC(!4Rvi,5EkGtxS[B)` | `function` | — | yes | [open](scripts/006_define_function.scr) |
| `mC` | `play loop (loop)` | loop | no | [open](scripts/009_define_play_loop_arg.scr) |
| `0n!y2oXoes~Fgd8RDfGA` | `blabla` | — | no | [open](scripts/011_define_blabla.scr) |
| `w?J2]:O9buzvIxxV,XCI` | `amen break ya` | — | no | [open](scripts/012_define_amen_break_ya.scr) |
| `YD.4{K9Cnu#=/60crCSI` | `loop stuff (loop)` | loop | no | [open](scripts/013_define_loop_stuff_arg.scr) |
| `mL` | `go down` | — | no | [open](scripts/018_define_go_down.scr) |

## Scripts and top-level stacks (18)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Switch Costume %s | 9 | 15 | `(1469, -139)` | [`001_define_Switch_Costume_arg.scr`](scripts/001_define_Switch_Costume_arg.scr) |
| 002 | broadcast hat | when I receive Start Polo | 18 | 23 | `(87, 106)` | [`002_when_I_receive_Start_Polo.scr`](scripts/002_when_I_receive_Start_Polo.scr) |
| 003 | custom block definition | define Stuff %s | 8 | 11 | `(504, 157)` | [`003_define_Stuff_arg.scr`](scripts/003_define_Stuff_arg.scr) |
| 004 | green-flag hat | when green flag clicked | 2 | 2 | `(-355, 194)` | [`004_when_green_flag_clicked.scr`](scripts/004_when_green_flag_clicked.scr) |
| 005 | top-level stack (no event hat) | stack control_if | 4 | 8 | `(2134, 229)` | [`005_stack_control_if.scr`](scripts/005_stack_control_if.scr) |
| 006 | custom block definition | define function | 3 | 4 | `(1091, 342)` | [`006_define_function.scr`](scripts/006_define_function.scr) |
| 007 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-352, 354)` | [`007_when_I_receive_Phase_2.scr`](scripts/007_when_I_receive_Phase_2.scr) |
| 008 | broadcast hat | when I receive Kill someone | 3 | 4 | `(1675, 469)` | [`008_when_I_receive_Kill_someone.scr`](scripts/008_when_I_receive_Kill_someone.scr) |
| 009 | custom block definition | define play loop %s | 10 | 20 | `(668, 697)` | [`009_define_play_loop_arg.scr`](scripts/009_define_play_loop_arg.scr) |
| 010 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1801, 792)` | [`010_when_I_receive_Start_Polo.scr`](scripts/010_when_I_receive_Start_Polo.scr) |
| 011 | custom block definition | define blabla | 58 | 59 | `(1384, 928)` | [`011_define_blabla.scr`](scripts/011_define_blabla.scr) |
| 012 | custom block definition | define amen break ya | 74 | 75 | `(1001, 953)` | [`012_define_amen_break_ya.scr`](scripts/012_define_amen_break_ya.scr) |
| 013 | custom block definition | define loop stuff %s | 7 | 13 | `(-493, 1007)` | [`013_define_loop_stuff_arg.scr`](scripts/013_define_loop_stuff_arg.scr) |
| 014 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(103, 1334)` | [`014_when_I_receive_Loop_1.scr`](scripts/014_when_I_receive_Loop_1.scr) |
| 015 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(372, 1337)` | [`015_when_I_receive_Loop_2.scr`](scripts/015_when_I_receive_Loop_2.scr) |
| 016 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`016_when_this_sprite_clicked.scr`](scripts/016_when_this_sprite_clicked.scr) |
| 017 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`017_when_I_receive_Restart.scr`](scripts/017_when_I_receive_Restart.scr) |
| 018 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`018_define_go_down.scr`](scripts/018_define_go_down.scr) |

## Costumes (18)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(75.73, 142.36)` | [4539a15043d037f0b70f71553b30c9cd.svg](../../assets/costumes/4539a15043d037f0b70f71553b30c9cd.svg) |
| 2 | idle2 | `svg` | `(74.73, 141.36)` | [1a4f6f2468fd65af089e0556b19d940e.svg](../../assets/costumes/1a4f6f2468fd65af089e0556b19d940e.svg) |
| 3 | anim | `svg` | `(75.73, 139.36)` | [73c8c9982234c84b63766d64c80ed001.svg](../../assets/costumes/73c8c9982234c84b63766d64c80ed001.svg) |
| 4 | anim2 | `svg` | `(75.73, 141.36)` | [8e93dc84d8ea42fbfc692f29018e6012.svg](../../assets/costumes/8e93dc84d8ea42fbfc692f29018e6012.svg) |
| 5 | anim3 | `svg` | `(76.73, 143.36)` | [3c5a4d1100c71937a230472417dc6b84.svg](../../assets/costumes/3c5a4d1100c71937a230472417dc6b84.svg) |
| 6 | anim4 | `svg` | `(75.73, 142.36)` | [449c6cd7c7c61ab7db31b50055cdbc04.svg](../../assets/costumes/449c6cd7c7c61ab7db31b50055cdbc04.svg) |
| 7 | anim5 | `svg` | `(74.73, 143.36)` | [de33fde6697f49b635556e1badd202ba.svg](../../assets/costumes/de33fde6697f49b635556e1badd202ba.svg) |
| 8 | anim6 | `svg` | `(75.73, 142.36)` | [91b14d4893c68aea56a60513dcde3556.svg](../../assets/costumes/91b14d4893c68aea56a60513dcde3556.svg) |
| 9 | anim7 | `svg` | `(75.73, 146.36)` | [09c152f7c8c7cc1a36fad24e0f65193d.svg](../../assets/costumes/09c152f7c8c7cc1a36fad24e0f65193d.svg) |
| 10 | anim8 | `svg` | `(75.73, 144.36)` | [684acf758277367837a79fa3da98c7b2.svg](../../assets/costumes/684acf758277367837a79fa3da98c7b2.svg) |
| 11 | anim??? | `svg` | `(74.73, 138.36)` | [dc834ce27f202bb8084fd6129134cbc9.svg](../../assets/costumes/dc834ce27f202bb8084fd6129134cbc9.svg) |
| 12 | anim???2 | `svg` | `(74.73, 141.36)` | [48ee2c4d530c8f75c299b6c2c390b3ed.svg](../../assets/costumes/48ee2c4d530c8f75c299b6c2c390b3ed.svg) |
| 13 | anim???3 | `svg` | `(75.73, 141.36)` | [25c565ce6df1cd0f5545df9e815fcf12.svg](../../assets/costumes/25c565ce6df1cd0f5545df9e815fcf12.svg) |
| 14 | anim???4 | `svg` | `(74.73, 141.36)` | [912b6279f95d7e87cfa5910132e569a1.svg](../../assets/costumes/912b6279f95d7e87cfa5910132e569a1.svg) |
| 15 | anim???5 | `svg` | `(73.73, 141.36)` | [34280900364799dd4e57cc1806abb657.svg](../../assets/costumes/34280900364799dd4e57cc1806abb657.svg) |
| 16 | anim???6 | `svg` | `(74.73, 141.36)` | [4faceb40d4001626c1b65812006fef5a.svg](../../assets/costumes/4faceb40d4001626c1b65812006fef5a.svg) |
| 17 | anim???7 | `svg` | `(74.73, 144.36)` | [9a0c7455ae6803ca9563501163ccbbff.svg](../../assets/costumes/9a0c7455ae6803ca9563501163ccbbff.svg) |
| 18 | anim???8 | `svg` | `(74.73, 143.36)` | [c2c0d2e9f10aa4d90eeb9086da040891.svg](../../assets/costumes/c2c0d2e9f10aa4d90eeb9086da040891.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | amen | `wav` | 4.81 | 44100 | [5af077595ce5ece3c73a7cb302394015.wav](../../assets/sounds/5af077595ce5ece3c73a7cb302394015.wav) |
| 2 | amen2 | `wav` | 4.81 | 44100 | [5af077595ce5ece3c73a7cb302394015.wav](../../assets/sounds/5af077595ce5ece3c73a7cb302394015.wav) |
| 3 | amen3 | `wav` | 6.89 | 44100 | [9f2b469fe298e16a125fa3c28167df47.wav](../../assets/sounds/9f2b469fe298e16a125fa3c28167df47.wav) |
| 4 | amen4 | `wav` | 6.89 | 44100 | [9f2b469fe298e16a125fa3c28167df47.wav](../../assets/sounds/9f2b469fe298e16a125fa3c28167df47.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **317**
- Accounted for: **317** (`0` unaccounted)
- Rendered in code/reporters/menus: **310**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
