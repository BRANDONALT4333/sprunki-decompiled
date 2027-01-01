# Mr. Sun

**Type:** Sprite · **Target index in `project.json`:** 11 · **Blocks:** 225 · **Scripts / stacks:** 17 · **Custom block definitions:** 8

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
| `layerOrder` | `8` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `-130` |
| `y` | `-206.4404680770856` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `L|T.PPWA5%P7-~4)vnX~` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"2"` | `-`_0:s3eXB|xF`[tz(`S` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"1"` | `00@xwBfp%YC#e.wte}T?` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (8)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `%0WGOvulLqEb!P[eJOp^` | `function` | — | yes | [open](scripts/001_define_function.scr) |
| `.i8gu|=A!)Y(zYD4Hf|j` | `Switch Costume (cos)` | cos | yes | [open](scripts/002_define_Switch_Costume_arg.scr) |
| `^dHv4cLk2T7D[-F-nd@?` | `Stuff (loop)` | loop | yes | [open](scripts/003_define_Stuff_arg.scr) |
| `@5zINv@[=w6P[-z`BG~#` | `:D` | — | no | [open](scripts/007_define_D.scr) |
| `n_` | `play loop (loop)` | loop | no | [open](scripts/009_define_play_loop_arg.scr) |
| `r~`aA6,0$f@GXG/,t9qB` | `(o) (delay)` | delay | no | [open](scripts/011_define_o_arg.scr) |
| `p?6)v2P5?5Sa96[{~kNi` | `loop stuff (loop)` | loop | no | [open](scripts/012_define_loop_stuff_arg.scr) |
| `od` | `go down` | — | no | [open](scripts/017_define_go_down.scr) |

## Scripts and top-level stacks (17)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define function | 3 | 4 | `(82, -201)` | [`001_define_function.scr`](scripts/001_define_function.scr) |
| 002 | custom block definition | define Switch Costume %s | 9 | 15 | `(1370, -120)` | [`002_define_Switch_Costume_arg.scr`](scripts/002_define_Switch_Costume_arg.scr) |
| 003 | custom block definition | define Stuff %s | 8 | 11 | `(1950, -103)` | [`003_define_Stuff_arg.scr`](scripts/003_define_Stuff_arg.scr) |
| 004 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(44, 44)` | [`004_when_I_receive_Phase_2.scr`](scripts/004_when_I_receive_Phase_2.scr) |
| 005 | broadcast hat | when I receive Kill someone | 3 | 4 | `(241, 60)` | [`005_when_I_receive_Kill_someone.scr`](scripts/005_when_I_receive_Kill_someone.scr) |
| 006 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`006_when_green_flag_clicked.scr`](scripts/006_when_green_flag_clicked.scr) |
| 007 | custom block definition | define :D | 19 | 20 | `(1104, 139)` | [`007_define_D.scr`](scripts/007_define_D.scr) |
| 008 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 240)` | [`008_when_I_receive_Start_Polo.scr`](scripts/008_when_I_receive_Start_Polo.scr) |
| 009 | custom block definition | define play loop %s | 10 | 20 | `(708, 281)` | [`009_define_play_loop_arg.scr`](scripts/009_define_play_loop_arg.scr) |
| 010 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1774, 1033)` | [`010_when_I_receive_Start_Polo.scr`](scripts/010_when_I_receive_Start_Polo.scr) |
| 011 | custom block definition | define (o) %s | 20 | 29 | `(787, 1055)` | [`011_define_o_arg.scr`](scripts/011_define_o_arg.scr) |
| 012 | custom block definition | define loop stuff %s | 7 | 13 | `(-482, 1279)` | [`012_define_loop_stuff_arg.scr`](scripts/012_define_loop_stuff_arg.scr) |
| 013 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(70, 1357)` | [`013_when_I_receive_Loop_1.scr`](scripts/013_when_I_receive_Loop_1.scr) |
| 014 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(376, 1379)` | [`014_when_I_receive_Loop_2.scr`](scripts/014_when_I_receive_Loop_2.scr) |
| 015 | click hat | when this sprite clicked | 2 | 2 | `(42, 1536)` | [`015_when_this_sprite_clicked.scr`](scripts/015_when_this_sprite_clicked.scr) |
| 016 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`016_when_I_receive_Restart.scr`](scripts/016_when_I_receive_Restart.scr) |
| 017 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`017_define_go_down.scr`](scripts/017_define_go_down.scr) |

## Costumes (14)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(97.69, 135.81)` | [78203662c512913b3b4a16300cdf194a.svg](../../assets/costumes/78203662c512913b3b4a16300cdf194a.svg) |
| 2 | idle2 | `svg` | `(96.07, 133.73)` | [d12897519365d274bb1092123157dd74.svg](../../assets/costumes/d12897519365d274bb1092123157dd74.svg) |
| 3 | anim | `svg` | `(104.09, 133.61)` | [3e3a2a0021d43310ed74620bb233518b.svg](../../assets/costumes/3e3a2a0021d43310ed74620bb233518b.svg) |
| 4 | anim2 | `svg` | `(103.24, 133.61)` | [58851b01385779cd9eb2bcf5b726f298.svg](../../assets/costumes/58851b01385779cd9eb2bcf5b726f298.svg) |
| 5 | anim3 | `svg` | `(100.6, 133.61)` | [bb0cf81000d5d8e064c5e1231b1a04d2.svg](../../assets/costumes/bb0cf81000d5d8e064c5e1231b1a04d2.svg) |
| 6 | anim4 | `svg` | `(75.96, 133.61)` | [c446ea2dfccd26f508ee71efa9e93791.svg](../../assets/costumes/c446ea2dfccd26f508ee71efa9e93791.svg) |
| 7 | anim5 | `svg` | `(85.84, 133.61)` | [cbaa1fe043c1b3a2d07deac47715b178.svg](../../assets/costumes/cbaa1fe043c1b3a2d07deac47715b178.svg) |
| 8 | anim6 | `svg` | `(92.6, 133.61)` | [c079b7060d3ee57ab7ae836936af8300.svg](../../assets/costumes/c079b7060d3ee57ab7ae836936af8300.svg) |
| 9 | anim??? | `svg` | `(96.07, 133.73)` | [0c017c29fb4ea9bed1fe7f2f69921b3c.svg](../../assets/costumes/0c017c29fb4ea9bed1fe7f2f69921b3c.svg) |
| 10 | anim???2 | `svg` | `(96.07, 133.73)` | [9b0e2b231abd6c1371ccc5b1349b92c1.svg](../../assets/costumes/9b0e2b231abd6c1371ccc5b1349b92c1.svg) |
| 11 | anim???3 | `svg` | `(96.07, 133.73)` | [7d24a66b487cde7ad6189a26af58917f.svg](../../assets/costumes/7d24a66b487cde7ad6189a26af58917f.svg) |
| 12 | anim???4 | `svg` | `(96.07, 133.73)` | [7154aa0c2ea808c4170321f66eb1eede.svg](../../assets/costumes/7154aa0c2ea808c4170321f66eb1eede.svg) |
| 13 | anim???5 | `svg` | `(96.07, 133.73)` | [a6f4f5ae3a5193b1686520f3ca4e9c9d.svg](../../assets/costumes/a6f4f5ae3a5193b1686520f3ca4e9c9d.svg) |
| 14 | anim???6 | `svg` | `(96.07, 133.73)` | [3044b6b567bc0b81d2183cb1e05a56f6.svg](../../assets/costumes/3044b6b567bc0b81d2183cb1e05a56f6.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | piano1 | `wav` | 5.87 | 44100 | [d4864d2ac4176cff6ecffa0064f6a9b8.wav](../../assets/sounds/d4864d2ac4176cff6ecffa0064f6a9b8.wav) |
| 2 | piano2 | `wav` | 5.87 | 44100 | [bfb682f97520199a8861aa95695d7a3f.wav](../../assets/sounds/bfb682f97520199a8861aa95695d7a3f.wav) |
| 3 | piano new1 | `wav` | 10.69 | 44100 | [cff73bda43f2ad689913599323b8d402.wav](../../assets/sounds/cff73bda43f2ad689913599323b8d402.wav) |
| 4 | piano new2 | `wav` | 10.60 | 44100 | [014ba584c04fb0655bfeb6727ffe8256.wav](../../assets/sounds/014ba584c04fb0655bfeb6727ffe8256.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **225**
- Accounted for: **225** (`0` unaccounted)
- Rendered in code/reporters/menus: **217**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **8**
