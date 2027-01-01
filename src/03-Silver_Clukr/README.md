# Silver (Clukr)

**Type:** Sprite · **Target index in `project.json`:** 3 · **Blocks:** 207 · **Scripts / stacks:** 17 · **Custom block definitions:** 8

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
| `layerOrder` | `11` |
| `currentCostume` | `5` |
| `visible` | `true` |
| `x` | `-65` |
| `y` | `-1.049932292421346` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (6)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics`[id:wOF3kiLF] `` | `Graphics` | sprite-local | `-40` | `wO|F3|#kiLF}*!9XwTBS` |
| `` `Polo Im On RN`[id:ygT1HrYK] `` | `Polo Im On RN` | sprite-local | `"3"` | `}ygT1=Hr(YK,2q~D:Dp1` |
| `` `MuteEnable`[id:kfNIzUbP] `` | `MuteEnable` | sprite-local | `"1"` | `kfNIz-UbP[f(Yrfg!*o%` |
| `` `Graphics`[id:db3Kn12G] `` | `Graphics` | sprite-local | `0` | `~db3K%n12^[Gz`vRu3|w` |
| `` `Polo Im On RN`[id:XsmRz6zE] `` | `Polo Im On RN` | sprite-local | `0` | ``Xsm{Rz6z,?ETGc^+F`}` |
| `` `MuteEnable`[id:85kIRnHZ] `` | `MuteEnable` | sprite-local | `0` | `8_5~kIRnHZGgRnC1AyAe` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (8)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `O=KFctmB)`%4_KDQS[?R` | `Stuff (loop)` | loop | yes | [open](scripts/003_define_Stuff_arg.scr) |
| `DmZSKp[kUC{3gy6,o0Ny` | `Switch Costume (cos)` | cos | yes | [open](scripts/005_define_Switch_Costume_arg.scr) |
| `mi` | `play loop (loop)` | loop | no | [open](scripts/007_define_play_loop_arg.scr) |
| `f[v{F4.7j7$yTl{{wa.^` | `same` | — | no | [open](scripts/008_define_same.scr) |
| `HGY428{c*WuRq0b)B@Xp` | `function` | — | yes | [open](scripts/010_define_function.scr) |
| `_Z?|Xzv4DLx+,)ToU}Oi` | `loop stuff (loop)` | loop | no | [open](scripts/011_define_loop_stuff_arg.scr) |
| `ZZCmu|NuNkhOHY:R7tJV` | `knock knock` | — | no | [open](scripts/012_define_knock_knock.scr) |
| `mr` | `go down` | — | no | [open](scripts/017_define_go_down.scr) |

## Scripts and top-level stacks (17)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | broadcast hat | when I receive Kill someone | 3 | 4 | `(-441, -175)` | [`001_when_I_receive_Kill_someone.scr`](scripts/001_when_I_receive_Kill_someone.scr) |
| 002 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(41, -144)` | [`002_when_I_receive_Phase_2.scr`](scripts/002_when_I_receive_Phase_2.scr) |
| 003 | custom block definition | define Stuff %s | 8 | 11 | `(473, -61)` | [`003_define_Stuff_arg.scr`](scripts/003_define_Stuff_arg.scr) |
| 004 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`004_when_green_flag_clicked.scr`](scripts/004_when_green_flag_clicked.scr) |
| 005 | custom block definition | define Switch Costume %s | 9 | 15 | `(1933, 268)` | [`005_define_Switch_Costume_arg.scr`](scripts/005_define_Switch_Costume_arg.scr) |
| 006 | broadcast hat | when I receive Start Polo | 18 | 23 | `(162, 365)` | [`006_when_I_receive_Start_Polo.scr`](scripts/006_when_I_receive_Start_Polo.scr) |
| 007 | custom block definition | define play loop %s | 10 | 20 | `(810, 570)` | [`007_define_play_loop_arg.scr`](scripts/007_define_play_loop_arg.scr) |
| 008 | custom block definition | define same | 18 | 19 | `(1252, 573)` | [`008_define_same.scr`](scripts/008_define_same.scr) |
| 009 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1980, 927)` | [`009_when_I_receive_Start_Polo.scr`](scripts/009_when_I_receive_Start_Polo.scr) |
| 010 | custom block definition | define function | 3 | 4 | `(-366, 966)` | [`010_define_function.scr`](scripts/010_define_function.scr) |
| 011 | custom block definition | define loop stuff %s | 7 | 13 | `(-663, 1233)` | [`011_define_loop_stuff_arg.scr`](scripts/011_define_loop_stuff_arg.scr) |
| 012 | custom block definition | define knock knock | 12 | 13 | `(874, 1367)` | [`012_define_knock_knock.scr`](scripts/012_define_knock_knock.scr) |
| 013 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(194, 1483)` | [`013_when_I_receive_Loop_2.scr`](scripts/013_when_I_receive_Loop_2.scr) |
| 014 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(-56, 1486)` | [`014_when_I_receive_Loop_1.scr`](scripts/014_when_I_receive_Loop_1.scr) |
| 015 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`015_when_I_receive_Restart.scr`](scripts/015_when_I_receive_Restart.scr) |
| 016 | click hat | when this sprite clicked | 2 | 2 | `(453, 1823)` | [`016_when_this_sprite_clicked.scr`](scripts/016_when_this_sprite_clicked.scr) |
| 017 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`017_define_go_down.scr`](scripts/017_define_go_down.scr) |

## Costumes (13)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(112, 165)` | [b015564e47af15b260825f7d6af8c643.svg](../../assets/costumes/b015564e47af15b260825f7d6af8c643.svg) |
| 2 | idle2 | `svg` | `(92.19, 148.97)` | [5694cedd411c36cac32017732135bb89.svg](../../assets/costumes/5694cedd411c36cac32017732135bb89.svg) |
| 3 | anim | `svg` | `(112, 165)` | [3657d74e1a294681a1f291dd1ee7bf10.svg](../../assets/costumes/3657d74e1a294681a1f291dd1ee7bf10.svg) |
| 4 | anim2 | `svg` | `(112, 165)` | [7b32656c3260f52dc911afb51b933a64.svg](../../assets/costumes/7b32656c3260f52dc911afb51b933a64.svg) |
| 5 | anim3 | `svg` | `(112, 165)` | [2a23ac405eef337b617b65e8c137962e.svg](../../assets/costumes/2a23ac405eef337b617b65e8c137962e.svg) |
| 6 | anim4 | `svg` | `(112, 165)` | [29c1e7f43bd068a4d2ed4383faacde27.svg](../../assets/costumes/29c1e7f43bd068a4d2ed4383faacde27.svg) |
| 7 | anim5 | `svg` | `(112, 165)` | [01524dedba0bdd20d962798f1e50a509.svg](../../assets/costumes/01524dedba0bdd20d962798f1e50a509.svg) |
| 8 | anim6 | `svg` | `(112, 165)` | [d4ea2bea28c620f990eac9c951b7dff1.svg](../../assets/costumes/d4ea2bea28c620f990eac9c951b7dff1.svg) |
| 9 | anim7 | `svg` | `(112, 165)` | [35566d525a3a9330a3e1666663185d58.svg](../../assets/costumes/35566d525a3a9330a3e1666663185d58.svg) |
| 10 | anim??? | `svg` | `(92.19, 145.97)` | [2cbff498b30ae93737a8af3c89b389b0.svg](../../assets/costumes/2cbff498b30ae93737a8af3c89b389b0.svg) |
| 11 | anim???2 | `svg` | `(92.19, 147.97)` | [2c888b9c21e4b4af780bf1b8b6486d0f.svg](../../assets/costumes/2c888b9c21e4b4af780bf1b8b6486d0f.svg) |
| 12 | anim???3 | `svg` | `(92.19, 150.97)` | [733ee5f4acce29617f0ca5736e85d406.svg](../../assets/costumes/733ee5f4acce29617f0ca5736e85d406.svg) |
| 13 | anim???4 | `svg` | `(92.19, 151.97)` | [9ae3716557bd659f5dc4aac8f59e7f6e.svg](../../assets/costumes/9ae3716557bd659f5dc4aac8f59e7f6e.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | ride cymbal | `wav` | 5.11 | 44100 | [70a511bac6487b9dfb4b9420ad7e86f6.wav](../../assets/sounds/70a511bac6487b9dfb4b9420ad7e86f6.wav) |
| 2 | ride cymbal2 | `wav` | 5.11 | 44100 | [cfb7b02755c589d6a021459ccc2879a4.wav](../../assets/sounds/cfb7b02755c589d6a021459ccc2879a4.wav) |
| 3 | knock knocn | `wav` | 8.60 | 44100 | [7168c28e0a595c468f461cedced06589.wav](../../assets/sounds/7168c28e0a595c468f461cedced06589.wav) |
| 4 | knock knocn2 | `wav` | 8.60 | 44100 | [489ddfc8c7c57c3c4a914ef814e98472.wav](../../assets/sounds/489ddfc8c7c57c3c4a914ef814e98472.wav) |

## Stage monitors tied to this target's variables/lists (2)

| Mode | Label | Visible | Position (x, y) | Initial displayed value |
|---|---|---|---|---|
| default | Polo Im On RN | False | `(5, 5)` | `0` |
| default | MuteEnable | False | `(5, 5)` | `0` |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **207**
- Accounted for: **207** (`0` unaccounted)
- Rendered in code/reporters/menus: **200**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
