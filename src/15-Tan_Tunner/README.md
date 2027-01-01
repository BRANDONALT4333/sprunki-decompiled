# Tan (Tunner)

**Type:** Sprite · **Target index in `project.json`:** 15 · **Blocks:** 269 · **Scripts / stacks:** 17 · **Custom block definitions:** 8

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
| `layerOrder` | `24` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `130` |
| `y` | `-218.04744155398927` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `9FAu4`|H,FAC[]6a_v=1` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"6"` | `}c#h3jIA@YH1Y+Wxp+2z` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"0"` | `vwF_Y3;zox3mbfYQ[P]p` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (8)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `FtUFZlHL+6*95JqsDipE` | `function` | — | yes | [open](scripts/001_define_function.scr) |
| `zN34oWe]J?xafFJ(cF7z` | `Stuff (loop)` | loop | yes | [open](scripts/002_define_Stuff_arg.scr) |
| `/4XYrBux2qgRc[j4:+8*` | `Switch Costume (cos)` | cos | yes | [open](scripts/003_define_Switch_Costume_arg.scr) |
| `mEh2]j`1Nfi0?N4Ncrx4` | `uhhh` | — | no | [open](scripts/009_define_uhhh.scr) |
| `o=` | `play loop (loop)` | loop | no | [open](scripts/010_define_play_loop_arg.scr) |
| `5#9owRO3VJQU/Ed|*cVE` | `loop stuff (loop)` | loop | no | [open](scripts/011_define_loop_stuff_arg.scr) |
| `o|` | `go down` | — | no | [open](scripts/016_define_go_down.scr) |
| `5,~_#{C/AYA0r7^2;dV}` | `anim whistle (costume) (loop)` | costume, loop | no | [open](scripts/017_define_anim_whistle_arg_arg.scr) |

## Scripts and top-level stacks (17)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define function | 3 | 4 | `(-457, -131)` | [`001_define_function.scr`](scripts/001_define_function.scr) |
| 002 | custom block definition | define Stuff %s | 8 | 11 | `(1060, -31)` | [`002_define_Stuff_arg.scr`](scripts/002_define_Stuff_arg.scr) |
| 003 | custom block definition | define Switch Costume %s | 9 | 15 | `(455, -16)` | [`003_define_Switch_Costume_arg.scr`](scripts/003_define_Switch_Costume_arg.scr) |
| 004 | broadcast hat | when I receive Kill someone | 3 | 4 | `(44, 44)` | [`004_when_I_receive_Kill_someone.scr`](scripts/004_when_I_receive_Kill_someone.scr) |
| 005 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(44, 44)` | [`005_when_I_receive_Phase_2.scr`](scripts/005_when_I_receive_Phase_2.scr) |
| 006 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`006_when_green_flag_clicked.scr`](scripts/006_when_green_flag_clicked.scr) |
| 007 | broadcast hat | when I receive Start Polo | 18 | 23 | `(-374, 65)` | [`007_when_I_receive_Start_Polo.scr`](scripts/007_when_I_receive_Start_Polo.scr) |
| 008 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1438, 638)` | [`008_when_I_receive_Start_Polo.scr`](scripts/008_when_I_receive_Start_Polo.scr) |
| 009 | custom block definition | define uhhh | 14 | 15 | `(1076, 720)` | [`009_define_uhhh.scr`](scripts/009_define_uhhh.scr) |
| 010 | custom block definition | define play loop %s | 69 | 79 | `(568, 839)` | [`010_define_play_loop_arg.scr`](scripts/010_define_play_loop_arg.scr) |
| 011 | custom block definition | define loop stuff %s | 7 | 13 | `(-519, 1196)` | [`011_define_loop_stuff_arg.scr`](scripts/011_define_loop_stuff_arg.scr) |
| 012 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(243, 1239)` | [`012_when_I_receive_Loop_2.scr`](scripts/012_when_I_receive_Loop_2.scr) |
| 013 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(-3, 1242)` | [`013_when_I_receive_Loop_1.scr`](scripts/013_when_I_receive_Loop_1.scr) |
| 014 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`014_when_this_sprite_clicked.scr`](scripts/014_when_this_sprite_clicked.scr) |
| 015 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`015_when_I_receive_Restart.scr`](scripts/015_when_I_receive_Restart.scr) |
| 016 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`016_define_go_down.scr`](scripts/016_define_go_down.scr) |
| 017 | custom block definition | define anim whistle %s %s | 8 | 18 | `(995, 2165)` | [`017_define_anim_whistle_arg_arg.scr`](scripts/017_define_anim_whistle_arg_arg.scr) |

## Costumes (25)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(87.5, 148)` | [b8faa34280594a1de2cae550193055a1.svg](../../assets/costumes/b8faa34280594a1de2cae550193055a1.svg) |
| 2 | idle2 | `svg` | `(81.15, 134.44)` | [9a27d2bd973f23b8628c54f033c6f893.svg](../../assets/costumes/9a27d2bd973f23b8628c54f033c6f893.svg) |
| 3 | anim | `svg` | `(87.5, 148)` | [4cb8f40249341a13697e570b04f51dc8.svg](../../assets/costumes/4cb8f40249341a13697e570b04f51dc8.svg) |
| 4 | anim2 | `svg` | `(87.5, 148)` | [28ae30d93788b894dd420bde634ff952.svg](../../assets/costumes/28ae30d93788b894dd420bde634ff952.svg) |
| 5 | anim3 | `svg` | `(87.5, 148)` | [b4b733b796ee5fc5ab37fc9fc6de4c42.svg](../../assets/costumes/b4b733b796ee5fc5ab37fc9fc6de4c42.svg) |
| 6 | anim4 | `svg` | `(87.5, 148)` | [3d466e5d88fb3b2cd32c28b849515f00.svg](../../assets/costumes/3d466e5d88fb3b2cd32c28b849515f00.svg) |
| 7 | anim5 | `svg` | `(87.5, 148)` | [3066e6448e93951f914531d68e72f12e.svg](../../assets/costumes/3066e6448e93951f914531d68e72f12e.svg) |
| 8 | anim6 | `svg` | `(87.5, 148)` | [5e9d5d55a848e14b2e24cc43cf5390a9.svg](../../assets/costumes/5e9d5d55a848e14b2e24cc43cf5390a9.svg) |
| 9 | anim7 | `svg` | `(87.5, 148)` | [6735cd6c886b0667905b4af844216407.svg](../../assets/costumes/6735cd6c886b0667905b4af844216407.svg) |
| 10 | anim8 | `svg` | `(87.5, 148)` | [3add07bded4a334d7e094be901737931.svg](../../assets/costumes/3add07bded4a334d7e094be901737931.svg) |
| 11 | anim9 | `svg` | `(87.5, 148)` | [a9af48c76738454ff4bedfdb77905c80.svg](../../assets/costumes/a9af48c76738454ff4bedfdb77905c80.svg) |
| 12 | anim10 | `svg` | `(87.5, 148)` | [0586c6c6e098c39693d8b48d2ca59c40.svg](../../assets/costumes/0586c6c6e098c39693d8b48d2ca59c40.svg) |
| 13 | anim11 | `svg` | `(87.5, 148)` | [f44a7b1a0cf487c24a5f5f036ec730cc.svg](../../assets/costumes/f44a7b1a0cf487c24a5f5f036ec730cc.svg) |
| 14 | anim???1 | `svg` | `(81.15, 133.61)` | [adc07dd62de276bd686c8e6bde36567a.svg](../../assets/costumes/adc07dd62de276bd686c8e6bde36567a.svg) |
| 15 | anim???2 | `svg` | `(81.15, 134.44)` | [414b033546b579db4305365c5d613642.svg](../../assets/costumes/414b033546b579db4305365c5d613642.svg) |
| 16 | anim???3 | `svg` | `(81.15, 134.44)` | [30b394f443a73b98a0cf5b3b5207eab4.svg](../../assets/costumes/30b394f443a73b98a0cf5b3b5207eab4.svg) |
| 17 | anim???4 | `svg` | `(81.15, 136.44)` | [5ebc62754044a0058b1928881d40b5ac.svg](../../assets/costumes/5ebc62754044a0058b1928881d40b5ac.svg) |
| 18 | anim???5 | `svg` | `(81.15, 137.44)` | [6369fe8c8ed038310382e536637d4e22.svg](../../assets/costumes/6369fe8c8ed038310382e536637d4e22.svg) |
| 19 | anim???6 | `svg` | `(81.15, 137.44)` | [c4a02408ba60c5b4cab4ad878a4731c1.svg](../../assets/costumes/c4a02408ba60c5b4cab4ad878a4731c1.svg) |
| 20 | anim???7 | `svg` | `(81.15, 133.61)` | [816211f7e8f3b1d30b062668be2e6cfd.svg](../../assets/costumes/816211f7e8f3b1d30b062668be2e6cfd.svg) |
| 21 | anim???8 | `svg` | `(81.15, 133.61)` | [16b1e3c1df44413ae552c3a6c65d99a4.svg](../../assets/costumes/16b1e3c1df44413ae552c3a6c65d99a4.svg) |
| 22 | anim???9 | `svg` | `(81.15, 133.61)` | [1f45be40d4f9ebd2a4d360982564eb29.svg](../../assets/costumes/1f45be40d4f9ebd2a4d360982564eb29.svg) |
| 23 | anim???10 | `svg` | `(81.15, 133.61)` | [c5a3394bd6ca823bf57cfaa39a49a435.svg](../../assets/costumes/c5a3394bd6ca823bf57cfaa39a49a435.svg) |
| 24 | anim???11 | `svg` | `(81.15, 133.61)` | [7d39ed670b83929f44f8db2d858b1946.svg](../../assets/costumes/7d39ed670b83929f44f8db2d858b1946.svg) |
| 25 | anim???12 | `svg` | `(81.15, 133.61)` | [880de3c79cbd8ec5f57dc26a050e8d35.svg](../../assets/costumes/880de3c79cbd8ec5f57dc26a050e8d35.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | whistle1 | `wav` | 4.93 | 44100 | [92ed28220e031b247f5bcce8d0436130.wav](../../assets/sounds/92ed28220e031b247f5bcce8d0436130.wav) |
| 2 | whistle2 | `wav` | 4.98 | 44100 | [42132de97f842fb6725c7ce9ce35b3eb.wav](../../assets/sounds/42132de97f842fb6725c7ce9ce35b3eb.wav) |
| 3 | whistle3 | `wav` | 8.92 | 44100 | [4eb9f3c28b6f5d78b1ea76a71df5cc43.wav](../../assets/sounds/4eb9f3c28b6f5d78b1ea76a71df5cc43.wav) |
| 4 | whistle4 | `wav` | 8.79 | 44100 | [8c8b1362a6602d83b976d8faa8283555.wav](../../assets/sounds/8c8b1362a6602d83b976d8faa8283555.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **269**
- Accounted for: **269** (`0` unaccounted)
- Rendered in code/reporters/menus: **260**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **9**
