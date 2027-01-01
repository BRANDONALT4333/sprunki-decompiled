# Gold (Garnold)

**Type:** Sprite · **Target index in `project.json`:** 8 · **Blocks:** 213 · **Scripts / stacks:** 17 · **Custom block definitions:** 8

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
| `layerOrder` | `14` |
| `currentCostume` | `5` |
| `visible` | `true` |
| `x` | `130` |
| `y` | `8.143837437073543` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (6)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics`[id:gXXPeS5V] `` | `Graphics` | sprite-local | `-40` | `g+XX+Pe(S5VnB*t,=)/S` |
| `` `Polo Im On RN`[id:OCOFFrF7] `` | `Polo Im On RN` | sprite-local | `"6"` | `OCOFFrF7vAMtV(f.kUS7` |
| `` `MuteEnable`[id:D6wZBCNY] `` | `MuteEnable` | sprite-local | `"1"` | `-.]D(6wZB;C.:N`-Y5O!` |
| `` `Graphics`[id:ojkVb8Uz] `` | `Graphics` | sprite-local | `0` | `oj/?kV.!b?%8Uz}7+9is` |
| `` `Polo Im On RN`[id:9YD7LgA4] `` | `Polo Im On RN` | sprite-local | `0` | `9?YD7L}|g~A48+20.+3V` |
| `` `MuteEnable`[id:pnoH8keh] `` | `MuteEnable` | sprite-local | `0` | `p)n[oH8ke_hYn2cakR+a` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (8)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `}z7d:YQ)w-|M6has9Ld.` | `Switch Costume (cos)` | cos | yes | [open](scripts/001_define_Switch_Costume_arg.scr) |
| `I6/qT2}i5TQhw(7gaR`R` | `function` | — | yes | [open](scripts/002_define_function.scr) |
| `:(mcacP%3hNQgWKaBcP:` | `Stuff (loop)` | loop | yes | [open](scripts/004_define_Stuff_arg.scr) |
| `KXNc#~$eGoafG./BeO(V` | `boringgggg` | — | no | [open](scripts/008_define_boringgggg.scr) |
| `nv` | `play loop (loop)` | loop | no | [open](scripts/009_define_play_loop_arg.scr) |
| `OTI8Bh,yLHyzz+pvlg`2` | `loop stuff (loop)` | loop | no | [open](scripts/011_define_loop_stuff_arg.scr) |
| `Q2Zk9VP5@Ymg^I{%hne/` | `idk` | — | no | [open](scripts/014_define_idk.scr) |
| `nE` | `go down` | — | no | [open](scripts/017_define_go_down.scr) |

## Scripts and top-level stacks (17)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Switch Costume %s | 9 | 15 | `(1759, -214)` | [`001_define_Switch_Costume_arg.scr`](scripts/001_define_Switch_Costume_arg.scr) |
| 002 | custom block definition | define function | 3 | 4 | `(54, -199)` | [`002_define_function.scr`](scripts/002_define_function.scr) |
| 003 | green-flag hat | when green flag clicked | 2 | 2 | `(-410, -156)` | [`003_when_green_flag_clicked.scr`](scripts/003_when_green_flag_clicked.scr) |
| 004 | custom block definition | define Stuff %s | 8 | 11 | `(1128, -104)` | [`004_define_Stuff_arg.scr`](scripts/004_define_Stuff_arg.scr) |
| 005 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 55)` | [`005_when_I_receive_Start_Polo.scr`](scripts/005_when_I_receive_Start_Polo.scr) |
| 006 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-414, 61)` | [`006_when_I_receive_Phase_2.scr`](scripts/006_when_I_receive_Phase_2.scr) |
| 007 | broadcast hat | when I receive Kill someone | 3 | 4 | `(1376, 374)` | [`007_when_I_receive_Kill_someone.scr`](scripts/007_when_I_receive_Kill_someone.scr) |
| 008 | custom block definition | define boringgggg | 18 | 19 | `(954, 416)` | [`008_define_boringgggg.scr`](scripts/008_define_boringgggg.scr) |
| 009 | custom block definition | define play loop %s | 10 | 20 | `(648, 499)` | [`009_define_play_loop_arg.scr`](scripts/009_define_play_loop_arg.scr) |
| 010 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1378, 650)` | [`010_when_I_receive_Start_Polo.scr`](scripts/010_when_I_receive_Start_Polo.scr) |
| 011 | custom block definition | define loop stuff %s | 7 | 13 | `(-550, 1113)` | [`011_define_loop_stuff_arg.scr`](scripts/011_define_loop_stuff_arg.scr) |
| 012 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(112, 1216)` | [`012_when_I_receive_Loop_1.scr`](scripts/012_when_I_receive_Loop_1.scr) |
| 013 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(48, 1328)` | [`013_when_I_receive_Loop_2.scr`](scripts/013_when_I_receive_Loop_2.scr) |
| 014 | custom block definition | define idk | 18 | 19 | `(974, 1397)` | [`014_define_idk.scr`](scripts/014_define_idk.scr) |
| 015 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`015_when_this_sprite_clicked.scr`](scripts/015_when_this_sprite_clicked.scr) |
| 016 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`016_when_I_receive_Restart.scr`](scripts/016_when_I_receive_Restart.scr) |
| 017 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`017_define_go_down.scr`](scripts/017_define_go_down.scr) |

## Costumes (15)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(69.5, 133.61)` | [9601af13c89996f130ecc71a8eb0febc.svg](../../assets/costumes/9601af13c89996f130ecc71a8eb0febc.svg) |
| 2 | idle2 | `svg` | `(79.5, 147)` | [a93b7e7c76b2c868e94e7c2029c10fe9.svg](../../assets/costumes/a93b7e7c76b2c868e94e7c2029c10fe9.svg) |
| 3 | anim | `svg` | `(71.5, 133.61)` | [003f1bc693524d28a52895df3df3901b.svg](../../assets/costumes/003f1bc693524d28a52895df3df3901b.svg) |
| 4 | anim2 | `svg` | `(70.5, 133.61)` | [37cf1f670f15b8fc6884042a05a1dfc7.svg](../../assets/costumes/37cf1f670f15b8fc6884042a05a1dfc7.svg) |
| 5 | anim3 | `svg` | `(69.5, 133.61)` | [8189f00e2d8a96b89d89a18b3622e047.svg](../../assets/costumes/8189f00e2d8a96b89d89a18b3622e047.svg) |
| 6 | anim4 | `svg` | `(68.5, 133.61)` | [91e7ea54df834e4b8c1227c1a4816939.svg](../../assets/costumes/91e7ea54df834e4b8c1227c1a4816939.svg) |
| 7 | anim5 | `svg` | `(67.5, 133.61)` | [578f7de8fe63411a2c0276367597b008.svg](../../assets/costumes/578f7de8fe63411a2c0276367597b008.svg) |
| 8 | anim??? | `svg` | `(79.5, 147)` | [2ea9d6984444d7362c9c4f94a7966a97.svg](../../assets/costumes/2ea9d6984444d7362c9c4f94a7966a97.svg) |
| 9 | anim???2 | `svg` | `(79.5, 147)` | [30df8d09e6d3e0224fc7ecc27165e1d0.svg](../../assets/costumes/30df8d09e6d3e0224fc7ecc27165e1d0.svg) |
| 10 | anim???3 | `svg` | `(79.5, 147)` | [13c8822dc0688bb5ed2afa0de65baaf7.svg](../../assets/costumes/13c8822dc0688bb5ed2afa0de65baaf7.svg) |
| 11 | anim???4 | `svg` | `(79.5, 147)` | [7b9ec2cb4b217eab8a7ec420635c5da6.svg](../../assets/costumes/7b9ec2cb4b217eab8a7ec420635c5da6.svg) |
| 12 | anim???5 | `svg` | `(79.5, 147)` | [4d94b42f29dabd62a7b6ff474ad865e5.svg](../../assets/costumes/4d94b42f29dabd62a7b6ff474ad865e5.svg) |
| 13 | anim???6 | `svg` | `(79.5, 147)` | [3048e8b348073c20e46c5f75fb37e0fa.svg](../../assets/costumes/3048e8b348073c20e46c5f75fb37e0fa.svg) |
| 14 | anim???7 | `svg` | `(79.5, 147)` | [8cb55d3ecd664b7dcba0f977412d4f21.svg](../../assets/costumes/8cb55d3ecd664b7dcba0f977412d4f21.svg) |
| 15 | anim???8 | `svg` | `(79.5, 147)` | [94e457f8cd7b42f8b2a17485f988e8a4.svg](../../assets/costumes/94e457f8cd7b42f8b2a17485f988e8a4.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | arpeg | `wav` | 4.81 | 44100 | [20dd7bff5b7f33e61e878d6e7b03e48c.wav](../../assets/sounds/20dd7bff5b7f33e61e878d6e7b03e48c.wav) |
| 2 | arpeg2 | `wav` | 4.81 | 44100 | [20dd7bff5b7f33e61e878d6e7b03e48c.wav](../../assets/sounds/20dd7bff5b7f33e61e878d6e7b03e48c.wav) |
| 3 | slow arpeg | `wav` | 9.28 | 44100 | [25db76755896bea9f2be69ba1ed2b862.wav](../../assets/sounds/25db76755896bea9f2be69ba1ed2b862.wav) |
| 4 | slow arpeg2 | `wav` | 9.28 | 44100 | [25db76755896bea9f2be69ba1ed2b862.wav](../../assets/sounds/25db76755896bea9f2be69ba1ed2b862.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **213**
- Accounted for: **213** (`0` unaccounted)
- Rendered in code/reporters/menus: **206**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
