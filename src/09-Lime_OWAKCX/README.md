# Lime (OWAKCX)

**Type:** Sprite · **Target index in `project.json`:** 9 · **Blocks:** 230 · **Scripts / stacks:** 17 · **Custom block definitions:** 7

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
| `layerOrder` | `15` |
| `currentCostume` | `0` |
| `visible` | `true` |
| `x` | `195` |
| `y` | `1.95769196509994` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `i,@IG_Ne(8sXHEK2z?ZY` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"7"` | `[|;9JikY^{|VLgG75_49` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"1"` | `k])9ClW(CnI1x]thnt3s` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (7)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `rHfui;(6e/wE{@RqA2v]` | `function` | — | yes | [open](scripts/001_define_function.scr) |
| `Bb%YELy-2+`xzkQ]b:8@` | `Switch Costume (cos)` | cos | yes | [open](scripts/004_define_Switch_Costume_arg.scr) |
| `?kKv(:bPTp7/.Igl0d/{` | `Stuff (loop)` | loop | yes | [open](scripts/005_define_Stuff_arg.scr) |
| `nP` | `play loop (loop)` | loop | no | [open](scripts/008_define_play_loop_arg.scr) |
| `EnL(R^rmh?:^W5Lg:vF@` | `loop stuff (loop)` | loop | no | [open](scripts/010_define_loop_stuff_arg.scr) |
| `khWx+rasw5oDnzWN~~87` | `twitchin (costume)` | costume | no | [open](scripts/013_define_twitchin_arg.scr) |
| `nY` | `go down` | — | no | [open](scripts/016_define_go_down.scr) |

## Scripts and top-level stacks (17)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define function | 3 | 4 | `(596, -46)` | [`001_define_function.scr`](scripts/001_define_function.scr) |
| 002 | broadcast hat | when I receive Kill someone | 3 | 4 | `(192, 9)` | [`002_when_I_receive_Kill_someone.scr`](scripts/002_when_I_receive_Kill_someone.scr) |
| 003 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`003_when_green_flag_clicked.scr`](scripts/003_when_green_flag_clicked.scr) |
| 004 | custom block definition | define Switch Costume %s | 9 | 15 | `(1933, 94)` | [`004_define_Switch_Costume_arg.scr`](scripts/004_define_Switch_Costume_arg.scr) |
| 005 | custom block definition | define Stuff %s | 8 | 11 | `(1290, 159)` | [`005_define_Stuff_arg.scr`](scripts/005_define_Stuff_arg.scr) |
| 006 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 240)` | [`006_when_I_receive_Start_Polo.scr`](scripts/006_when_I_receive_Start_Polo.scr) |
| 007 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-296, 242)` | [`007_when_I_receive_Phase_2.scr`](scripts/007_when_I_receive_Phase_2.scr) |
| 008 | custom block definition | define play loop %s | 48 | 58 | `(563, 255)` | [`008_define_play_loop_arg.scr`](scripts/008_define_play_loop_arg.scr) |
| 009 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1482, 757)` | [`009_when_I_receive_Start_Polo.scr`](scripts/009_when_I_receive_Start_Polo.scr) |
| 010 | custom block definition | define loop stuff %s | 7 | 13 | `(-548, 1046)` | [`010_define_loop_stuff_arg.scr`](scripts/010_define_loop_stuff_arg.scr) |
| 011 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(192, 1340)` | [`011_when_I_receive_Loop_2.scr`](scripts/011_when_I_receive_Loop_2.scr) |
| 012 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(-38, 1341)` | [`012_when_I_receive_Loop_1.scr`](scripts/012_when_I_receive_Loop_1.scr) |
| 013 | custom block definition | define twitchin %s | 6 | 12 | `(932, 1591)` | [`013_define_twitchin_arg.scr`](scripts/013_define_twitchin_arg.scr) |
| 014 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`014_when_this_sprite_clicked.scr`](scripts/014_when_this_sprite_clicked.scr) |
| 015 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`015_when_I_receive_Restart.scr`](scripts/015_when_I_receive_Restart.scr) |
| 016 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`016_define_go_down.scr`](scripts/016_define_go_down.scr) |
| 017 | top-level stack (no event hat) | stack procedures_call | 2 | 4 | `(975, 2033)` | [`017_stack_procedures_call.scr`](scripts/017_stack_procedures_call.scr) |

## Costumes (22)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(70.37, 156.84)` | [654ee2c380273f6f0a7e263a6d9b6b28.svg](../../assets/costumes/654ee2c380273f6f0a7e263a6d9b6b28.svg) |
| 2 | idle2 | `svg` | `(71.1, 154.23)` | [59d2bfa0836e768f07a72e753a489978.svg](../../assets/costumes/59d2bfa0836e768f07a72e753a489978.svg) |
| 3 | anim | `svg` | `(70.37, 149.84)` | [d0d629caf148a498747f9c111c4d4944.svg](../../assets/costumes/d0d629caf148a498747f9c111c4d4944.svg) |
| 4 | anim2 | `svg` | `(70.37, 153.84)` | [67e0a5672280be071ce3232adff8f56e.svg](../../assets/costumes/67e0a5672280be071ce3232adff8f56e.svg) |
| 5 | anim3 | `svg` | `(70.37, 156.84)` | [215b199309252035348e92dc8a8dcde5.svg](../../assets/costumes/215b199309252035348e92dc8a8dcde5.svg) |
| 6 | anim4 | `svg` | `(70.37, 158.84)` | [f7cad846ce2223ea710aaf5b0786de15.svg](../../assets/costumes/f7cad846ce2223ea710aaf5b0786de15.svg) |
| 7 | anim5 | `svg` | `(70.37, 153.84)` | [99b2d43eb5f5662458a38ddbf7563105.svg](../../assets/costumes/99b2d43eb5f5662458a38ddbf7563105.svg) |
| 8 | anim6 | `svg` | `(70.37, 157.84)` | [d8d3ffe82b44484e00439d54a92e36cd.svg](../../assets/costumes/d8d3ffe82b44484e00439d54a92e36cd.svg) |
| 9 | anim7 | `svg` | `(70.37, 158.84)` | [d3ad723e621bd55c4b7faa2a24478bf9.svg](../../assets/costumes/d3ad723e621bd55c4b7faa2a24478bf9.svg) |
| 10 | anim8 | `svg` | `(70.37, 160.84)` | [568b86e6c8c732571faa58d890ddd17e.svg](../../assets/costumes/568b86e6c8c732571faa58d890ddd17e.svg) |
| 11 | anim9 | `svg` | `(70.37, 162.84)` | [0e00bba784963c40cbe2323d4fa96e32.svg](../../assets/costumes/0e00bba784963c40cbe2323d4fa96e32.svg) |
| 12 | anim10 | `svg` | `(70.37, 167.84)` | [feff8ea97618df29495a578dcbe45dbd.svg](../../assets/costumes/feff8ea97618df29495a578dcbe45dbd.svg) |
| 13 | anim???1 | `svg` | `(74.1, 144.23)` | [8c7574a48449189cd9a5420bb522fe1c.svg](../../assets/costumes/8c7574a48449189cd9a5420bb522fe1c.svg) |
| 14 | anim???2 | `svg` | `(68.1, 145.23)` | [b35cd9f690c3c7f01bec48c0cbb3bd9a.svg](../../assets/costumes/b35cd9f690c3c7f01bec48c0cbb3bd9a.svg) |
| 15 | anim???3 | `svg` | `(69.1, 146.23)` | [4f284d048e6ed5e1ec4ed73a1a525184.svg](../../assets/costumes/4f284d048e6ed5e1ec4ed73a1a525184.svg) |
| 16 | anim???4 | `svg` | `(73.1, 147.23)` | [cb752b12ec08e207d7d42a04f1fcc107.svg](../../assets/costumes/cb752b12ec08e207d7d42a04f1fcc107.svg) |
| 17 | anim???5 | `svg` | `(72.1, 148.23)` | [99aa0c15786c0a8d565fa020262d8135.svg](../../assets/costumes/99aa0c15786c0a8d565fa020262d8135.svg) |
| 18 | anim???6 | `svg` | `(70.1, 149.23)` | [182bf7013d7a87b9e256b27408c75c3f.svg](../../assets/costumes/182bf7013d7a87b9e256b27408c75c3f.svg) |
| 19 | anim???7 | `svg` | `(71.1, 150.23)` | [cdf62f63cc2fbeebb53f626ddc3fc268.svg](../../assets/costumes/cdf62f63cc2fbeebb53f626ddc3fc268.svg) |
| 20 | anim???8 | `svg` | `(71.1, 151.23)` | [805aecc8ad0b574ec30a0de73fc8d364.svg](../../assets/costumes/805aecc8ad0b574ec30a0de73fc8d364.svg) |
| 21 | anim???9 | `svg` | `(71.1, 152.23)` | [444a1874a134edce3b3745bda7bbd854.svg](../../assets/costumes/444a1874a134edce3b3745bda7bbd854.svg) |
| 22 | anim???10 | `svg` | `(71.1, 153.23)` | [08d3a110669a16efd42240d4e447f45c.svg](../../assets/costumes/08d3a110669a16efd42240d4e447f45c.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | wind up1 | `wav` | 5.12 | 44100 | [793e0dde46587175bc6817a4cfd37699.wav](../../assets/sounds/793e0dde46587175bc6817a4cfd37699.wav) |
| 2 | wind up2 | `wav` | 4.81 | 44100 | [97d7c85d4f0acd1f12fa65afb27bb1a5.wav](../../assets/sounds/97d7c85d4f0acd1f12fa65afb27bb1a5.wav) |
| 3 | better windup | `wav` | 13.72 | 44100 | [e7f583c38ef79d14bc048a333127e174.wav](../../assets/sounds/e7f583c38ef79d14bc048a333127e174.wav) |
| 4 | big windup2 | `wav` | 6.87 | 44100 | [ec7d9db5e1818f1a797dee7578ca97d9.wav](../../assets/sounds/ec7d9db5e1818f1a797dee7578ca97d9.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **230**
- Accounted for: **230** (`0` unaccounted)
- Rendered in code/reporters/menus: **222**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **8**
