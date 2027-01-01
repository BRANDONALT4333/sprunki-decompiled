# Pink (Pinki)

**Type:** Sprite · **Target index in `project.json`:** 18 · **Blocks:** 240 · **Scripts / stacks:** 18 · **Custom block definitions:** 9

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
| `layerOrder` | `20` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `0` |
| `y` | `-208.0622694281958` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `1,~-K~J!3L1fh{6qCOl?` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"4"` | `;+wrg/Amc[W^sm.(mec/` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"0"` | `eo.#I)m;FL1T;ahMBL}T` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (9)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `7v@Qw4O4--[7Ps+ae%wb` | `ahhh` | — | no | [open](scripts/002_define_ahhh.scr) |
| `2wbnL4bZO%B^h2O(i-;|` | `Switch Costume (cos)` | cos | yes | [open](scripts/003_define_Switch_Costume_arg.scr) |
| `pW` | `play loop (loop)` | loop | no | [open](scripts/006_define_play_loop_arg.scr) |
| `B[r{%mJj~-!R]*|D4zc?` | `function` | — | yes | [open](scripts/008_define_function.scr) |
| `QFcNzF4WbxFJsKeCzP/+` | `Stuff (loop)` | loop | yes | [open](scripts/009_define_Stuff_arg.scr) |
| `zL-RCQ.b,Hq!_.yi^@LV` | `left` | — | no | [open](scripts/010_define_left.scr) |
| `15qXXwE%6MjWC:AB0p@o` | `right` | — | no | [open](scripts/011_define_right.scr) |
| `e(Jh:-]}=(yC#7Q9UyJy` | `loop stuff (loop)` | loop | no | [open](scripts/012_define_loop_stuff_arg.scr) |
| `p5` | `go down` | — | no | [open](scripts/018_define_go_down.scr) |

## Scripts and top-level stacks (18)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | broadcast hat | when I receive Kill someone | 3 | 4 | `(301, -193)` | [`001_when_I_receive_Kill_someone.scr`](scripts/001_when_I_receive_Kill_someone.scr) |
| 002 | custom block definition | define ahhh | 9 | 10 | `(981, -130)` | [`002_define_ahhh.scr`](scripts/002_define_ahhh.scr) |
| 003 | custom block definition | define Switch Costume %s | 9 | 15 | `(1714, -74)` | [`003_define_Switch_Costume_arg.scr`](scripts/003_define_Switch_Costume_arg.scr) |
| 004 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-339, -35)` | [`004_when_I_receive_Phase_2.scr`](scripts/004_when_I_receive_Phase_2.scr) |
| 005 | broadcast hat | when I receive Start Polo | 18 | 23 | `(57, 61)` | [`005_when_I_receive_Start_Polo.scr`](scripts/005_when_I_receive_Start_Polo.scr) |
| 006 | custom block definition | define play loop %s | 37 | 47 | `(729, 208)` | [`006_define_play_loop_arg.scr`](scripts/006_define_play_loop_arg.scr) |
| 007 | green-flag hat | when green flag clicked | 2 | 2 | `(-339, 226)` | [`007_when_green_flag_clicked.scr`](scripts/007_when_green_flag_clicked.scr) |
| 008 | custom block definition | define function | 3 | 4 | `(1259, 408)` | [`008_define_function.scr`](scripts/008_define_function.scr) |
| 009 | custom block definition | define Stuff %s | 8 | 11 | `(1866, 680)` | [`009_define_Stuff_arg.scr`](scripts/009_define_Stuff_arg.scr) |
| 010 | custom block definition | define left | 13 | 14 | `(1136, 687)` | [`010_define_left.scr`](scripts/010_define_left.scr) |
| 011 | custom block definition | define right | 13 | 14 | `(1446, 694)` | [`011_define_right.scr`](scripts/011_define_right.scr) |
| 012 | custom block definition | define loop stuff %s | 7 | 13 | `(-523, 1064)` | [`012_define_loop_stuff_arg.scr`](scripts/012_define_loop_stuff_arg.scr) |
| 013 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1862, 1208)` | [`013_when_I_receive_Start_Polo.scr`](scripts/013_when_I_receive_Start_Polo.scr) |
| 014 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(-10, 1268)` | [`014_when_I_receive_Loop_1.scr`](scripts/014_when_I_receive_Loop_1.scr) |
| 015 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(247, 1281)` | [`015_when_I_receive_Loop_2.scr`](scripts/015_when_I_receive_Loop_2.scr) |
| 016 | click hat | when this sprite clicked | 2 | 2 | `(96, 1608)` | [`016_when_this_sprite_clicked.scr`](scripts/016_when_this_sprite_clicked.scr) |
| 017 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`017_when_I_receive_Restart.scr`](scripts/017_when_I_receive_Restart.scr) |
| 018 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`018_define_go_down.scr`](scripts/018_define_go_down.scr) |

## Costumes (19)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(69.22, 172.3)` | [4cf8eac32e710942a8ebc364559b1a44.svg](../../assets/costumes/4cf8eac32e710942a8ebc364559b1a44.svg) |
| 2 | idle2 | `svg` | `(68.22, 171.3)` | [527da1721c0526eadb401943bc496820.svg](../../assets/costumes/527da1721c0526eadb401943bc496820.svg) |
| 3 | anim | `svg` | `(69.22, 174.3)` | [c452432337dc676558ae58b722890861.svg](../../assets/costumes/c452432337dc676558ae58b722890861.svg) |
| 4 | anim2 | `svg` | `(69.22, 173.3)` | [f8027d684c21b65d38c7c7fdd740a3c7.svg](../../assets/costumes/f8027d684c21b65d38c7c7fdd740a3c7.svg) |
| 5 | anim3 | `svg` | `(69.22, 168.3)` | [471267ab42bd48105127536c6c6611e0.svg](../../assets/costumes/471267ab42bd48105127536c6c6611e0.svg) |
| 6 | anim4 | `svg` | `(69.22, 169.3)` | [dfdf8a753a14ae4d24d813ba2c949aea.svg](../../assets/costumes/dfdf8a753a14ae4d24d813ba2c949aea.svg) |
| 7 | anim5 | `svg` | `(69.22, 164.47)` | [e7256d86f3d34c43d40941d38f04b494.svg](../../assets/costumes/e7256d86f3d34c43d40941d38f04b494.svg) |
| 8 | anim6 | `svg` | `(69.22, 166.3)` | [9683afeffd28c385e78f836d953a6bd4.svg](../../assets/costumes/9683afeffd28c385e78f836d953a6bd4.svg) |
| 9 | anim7 | `svg` | `(69.22, 170.3)` | [836b6351348f9b41f40493a3cd43d1ca.svg](../../assets/costumes/836b6351348f9b41f40493a3cd43d1ca.svg) |
| 10 | anim??? | `svg` | `(69.36, 171.57)` | [94495ce54052062f5b42ea5a52753134.svg](../../assets/costumes/94495ce54052062f5b42ea5a52753134.svg) |
| 11 | anim???2 | `svg` | `(70.78, 171.92)` | [58f75423ee860871cf81127c9a670c6b.svg](../../assets/costumes/58f75423ee860871cf81127c9a670c6b.svg) |
| 12 | anim???3 | `svg` | `(73.03, 172.69)` | [c55deaa4ba864bcae19a6f0aa8b09221.svg](../../assets/costumes/c55deaa4ba864bcae19a6f0aa8b09221.svg) |
| 13 | anim???4 | `svg` | `(69.68, 173.08)` | [7a1fdd7b41a3ad85c84cbbcdc8b83fdc.svg](../../assets/costumes/7a1fdd7b41a3ad85c84cbbcdc8b83fdc.svg) |
| 14 | anim???5 | `svg` | `(73.64, 173.78)` | [ed5e25feb629304465b1f0e60d1f2d19.svg](../../assets/costumes/ed5e25feb629304465b1f0e60d1f2d19.svg) |
| 15 | anim???6 | `svg` | `(78.08, 174.64)` | [3af02223f608915e9103130353328b36.svg](../../assets/costumes/3af02223f608915e9103130353328b36.svg) |
| 16 | anim???7 | `svg` | `(70.85, 175.21)` | [7b870bbbd999cd4fffdaaf8f71748ed9.svg](../../assets/costumes/7b870bbbd999cd4fffdaaf8f71748ed9.svg) |
| 17 | anim???8 | `svg` | `(73.61, 179.14)` | [2cea618e7c7c9085a5011ffa81fb8f45.svg](../../assets/costumes/2cea618e7c7c9085a5011ffa81fb8f45.svg) |
| 18 | anim???9 | `svg` | `(74.61, 180.14)` | [75d1d8aa387f31f192e37ebdf7403a96.svg](../../assets/costumes/75d1d8aa387f31f192e37ebdf7403a96.svg) |
| 19 | anim???10 | `svg` | `(72.61, 180.14)` | [3fd5368ac0a2dca5723986f73ae385bb.svg](../../assets/costumes/3fd5368ac0a2dca5723986f73ae385bb.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | femchoir1 | `wav` | 9.68 | 44100 | [be1cb011ce50969caf9511048105f167.wav](../../assets/sounds/be1cb011ce50969caf9511048105f167.wav) |
| 2 | femchoir2 | `wav` | 10.50 | 44100 | [755b17efd1132952872dd572901b3566.wav](../../assets/sounds/755b17efd1132952872dd572901b3566.wav) |
| 3 | choir1 | `wav` | 9.24 | 44100 | [2d95f722bf4b21913f02cde2faeb792a.wav](../../assets/sounds/2d95f722bf4b21913f02cde2faeb792a.wav) |
| 4 | choir2 | `wav` | 9.26 | 44100 | [7a3fe5b0d779187cf5e7d51cbf58e7e1.wav](../../assets/sounds/7a3fe5b0d779187cf5e7d51cbf58e7e1.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **240**
- Accounted for: **240** (`0` unaccounted)
- Rendered in code/reporters/menus: **233**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
