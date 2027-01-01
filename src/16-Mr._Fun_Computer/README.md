# Mr. Fun Computer

**Type:** Sprite · **Target index in `project.json`:** 16 · **Blocks:** 260 · **Scripts / stacks:** 15 · **Custom block definitions:** 6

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
| `layerOrder` | `17` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `-130` |
| `y` | `-209.10712597552094` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `Qlyt7|!Yq}Zs*!`Lkn?.` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"2"` | `KKQM!2:l![.OfPrmgA|V` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"1"` | `4SVzPYp;oQd3Hv~))@6U` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (6)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `GuRrOaUMR.r!)Wy{.2q/` | `Switch Costume (cos)` | cos | yes | [open](scripts/001_define_Switch_Costume_arg.scr) |
| `{y`A8qjK*|e@WiG%uRpD` | `function` | — | yes | [open](scripts/002_define_function.scr) |
| `pi` | `play loop (loop)` | loop | no | [open](scripts/006_define_play_loop_arg.scr) |
| `,9ci7amK;ZJZ*_JSd6LF` | `Stuff (loop)` | loop | yes | [open](scripts/008_define_Stuff_arg.scr) |
| `N.jZ6/G0YBstC=rzI,|~` | `loop stuff (loop)` | loop | no | [open](scripts/010_define_loop_stuff_arg.scr) |
| `pr` | `go down` | — | no | [open](scripts/015_define_go_down.scr) |

## Scripts and top-level stacks (15)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Switch Costume %s | 9 | 15 | `(1540, -372)` | [`001_define_Switch_Costume_arg.scr`](scripts/001_define_Switch_Costume_arg.scr) |
| 002 | custom block definition | define function | 3 | 4 | `(44, -147)` | [`002_define_function.scr`](scripts/002_define_function.scr) |
| 003 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-341, 32)` | [`003_when_I_receive_Phase_2.scr`](scripts/003_when_I_receive_Phase_2.scr) |
| 004 | broadcast hat | when I receive Kill someone | 3 | 4 | `(44, 44)` | [`004_when_I_receive_Kill_someone.scr`](scripts/004_when_I_receive_Kill_someone.scr) |
| 005 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`005_when_green_flag_clicked.scr`](scripts/005_when_green_flag_clicked.scr) |
| 006 | custom block definition | define play loop %s | 93 | 103 | `(632, 64)` | [`006_define_play_loop_arg.scr`](scripts/006_define_play_loop_arg.scr) |
| 007 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 240)` | [`007_when_I_receive_Start_Polo.scr`](scripts/007_when_I_receive_Start_Polo.scr) |
| 008 | custom block definition | define Stuff %s | 9 | 13 | `(1536, 256)` | [`008_define_Stuff_arg.scr`](scripts/008_define_Stuff_arg.scr) |
| 009 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1816, 1063)` | [`009_when_I_receive_Start_Polo.scr`](scripts/009_when_I_receive_Start_Polo.scr) |
| 010 | custom block definition | define loop stuff %s | 7 | 13 | `(-504, 1234)` | [`010_define_loop_stuff_arg.scr`](scripts/010_define_loop_stuff_arg.scr) |
| 011 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(252, 1292)` | [`011_when_I_receive_Loop_2.scr`](scripts/011_when_I_receive_Loop_2.scr) |
| 012 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(9, 1298)` | [`012_when_I_receive_Loop_1.scr`](scripts/012_when_I_receive_Loop_1.scr) |
| 013 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`013_when_this_sprite_clicked.scr`](scripts/013_when_this_sprite_clicked.scr) |
| 014 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`014_when_I_receive_Restart.scr`](scripts/014_when_I_receive_Restart.scr) |
| 015 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`015_define_go_down.scr`](scripts/015_define_go_down.scr) |

## Costumes (36)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(72, 133.61)` | [a08bbafe2167b837995fd8bf79f5a27f.svg](../../assets/costumes/a08bbafe2167b837995fd8bf79f5a27f.svg) |
| 2 | idle2 | `svg` | `(72, 133.61)` | [d895b92511c21488273c6dc18dca0b88.svg](../../assets/costumes/d895b92511c21488273c6dc18dca0b88.svg) |
| 3 | anim | `svg` | `(72, 133.61)` | [dd6b59aab59311141e9a9938877addf8.svg](../../assets/costumes/dd6b59aab59311141e9a9938877addf8.svg) |
| 4 | anim2 | `svg` | `(72, 133.61)` | [f20585176a9719fa4ba044b6079fab76.svg](../../assets/costumes/f20585176a9719fa4ba044b6079fab76.svg) |
| 5 | anim3 | `svg` | `(72, 133.61)` | [0863eb5004dbfacbfa626529e0b3e838.svg](../../assets/costumes/0863eb5004dbfacbfa626529e0b3e838.svg) |
| 6 | anim4 | `svg` | `(72, 133.61)` | [9eef684f2acd912398e57e2031bf6388.svg](../../assets/costumes/9eef684f2acd912398e57e2031bf6388.svg) |
| 7 | anim5 | `svg` | `(72, 133.61)` | [b6eeeb03c87641ec3be1d712e4c984a8.svg](../../assets/costumes/b6eeeb03c87641ec3be1d712e4c984a8.svg) |
| 8 | anim6 | `svg` | `(72, 133.61)` | [f1f3c9aac31868f74b9640fc9bb346d9.svg](../../assets/costumes/f1f3c9aac31868f74b9640fc9bb346d9.svg) |
| 9 | anim7 | `svg` | `(72, 133.61)` | [28683520d9ff0f4a242c2f2061e66a4a.svg](../../assets/costumes/28683520d9ff0f4a242c2f2061e66a4a.svg) |
| 10 | anim8 | `svg` | `(72, 133.61)` | [cfd04b1781039ddcdd7cb55e0fabd3e2.svg](../../assets/costumes/cfd04b1781039ddcdd7cb55e0fabd3e2.svg) |
| 11 | anim9 | `svg` | `(72, 133.61)` | [09206f9957c594dffb1b6c7df1067810.svg](../../assets/costumes/09206f9957c594dffb1b6c7df1067810.svg) |
| 12 | anim10 | `svg` | `(72, 133.61)` | [e990e63e58d889e59a82fdc423e84751.svg](../../assets/costumes/e990e63e58d889e59a82fdc423e84751.svg) |
| 13 | anim11 | `svg` | `(72, 133.61)` | [d3500c8ab9c8c0def51a9721cb46d958.svg](../../assets/costumes/d3500c8ab9c8c0def51a9721cb46d958.svg) |
| 14 | anim12 | `svg` | `(72, 133.61)` | [831675e3af683589cf4d68796f599fea.svg](../../assets/costumes/831675e3af683589cf4d68796f599fea.svg) |
| 15 | anim13 | `svg` | `(72, 133.61)` | [127a12f765b51f083b6dd1b077982221.svg](../../assets/costumes/127a12f765b51f083b6dd1b077982221.svg) |
| 16 | anim14 | `svg` | `(72, 133.61)` | [10666ce242c0b3c7f90201d6ace1bfa8.svg](../../assets/costumes/10666ce242c0b3c7f90201d6ace1bfa8.svg) |
| 17 | anim15 | `svg` | `(72, 133.61)` | [66acecc7501f809768bd287ed7d7b159.svg](../../assets/costumes/66acecc7501f809768bd287ed7d7b159.svg) |
| 18 | anim16 | `svg` | `(72, 133.61)` | [1891bf938bd5ef57963fb8cb6fcd346e.svg](../../assets/costumes/1891bf938bd5ef57963fb8cb6fcd346e.svg) |
| 19 | anim17 | `svg` | `(72, 133.61)` | [b8a9c5a07c883cc03157c3a5009793b6.svg](../../assets/costumes/b8a9c5a07c883cc03157c3a5009793b6.svg) |
| 20 | anim18 | `svg` | `(72, 133.61)` | [70e4b1792cf8667b8d56be623d9477d3.svg](../../assets/costumes/70e4b1792cf8667b8d56be623d9477d3.svg) |
| 21 | anim??? | `svg` | `(72, 133.61)` | [d33e0e88a6117d4793822c42d1331316.svg](../../assets/costumes/d33e0e88a6117d4793822c42d1331316.svg) |
| 22 | anim???2 | `svg` | `(72, 133.61)` | [56837aae4a2edcce660dcff27a29db7b.svg](../../assets/costumes/56837aae4a2edcce660dcff27a29db7b.svg) |
| 23 | anim???3 | `svg` | `(72, 133.61)` | [33d93d8ce60a15b7e048492f12915886.svg](../../assets/costumes/33d93d8ce60a15b7e048492f12915886.svg) |
| 24 | anim???4 | `svg` | `(72, 133.61)` | [0496314a53c3bd9ebcded22e07bb90db.svg](../../assets/costumes/0496314a53c3bd9ebcded22e07bb90db.svg) |
| 25 | anim???5 | `svg` | `(72, 133.61)` | [dc190d82e3b2c6e77dbbaef2b8a1322d.svg](../../assets/costumes/dc190d82e3b2c6e77dbbaef2b8a1322d.svg) |
| 26 | anim???6 | `svg` | `(72, 133.61)` | [35f71e5e8d33026ace2e365a5560e056.svg](../../assets/costumes/35f71e5e8d33026ace2e365a5560e056.svg) |
| 27 | anim???7 | `svg` | `(72, 133.61)` | [e0922cc823ec15335c47a2dec496c6d9.svg](../../assets/costumes/e0922cc823ec15335c47a2dec496c6d9.svg) |
| 28 | anim???8 | `svg` | `(72, 133.61)` | [9515d4e8788f52d79af62d3e3ec87675.svg](../../assets/costumes/9515d4e8788f52d79af62d3e3ec87675.svg) |
| 29 | anim???9 | `svg` | `(72, 133.61)` | [565e1dae8979df868c6fe69e60bc0041.svg](../../assets/costumes/565e1dae8979df868c6fe69e60bc0041.svg) |
| 30 | anim???10 | `svg` | `(72, 133.61)` | [ff4d4220b46620be3e215bcd657c58b6.svg](../../assets/costumes/ff4d4220b46620be3e215bcd657c58b6.svg) |
| 31 | anim???11 | `svg` | `(72, 133.61)` | [7d2dbb3d74b39bf487dcdca5fcd7bd90.svg](../../assets/costumes/7d2dbb3d74b39bf487dcdca5fcd7bd90.svg) |
| 32 | anim???12 | `svg` | `(72, 133.61)` | [7e300e1ab98e8f2578afa0338f01fdc5.svg](../../assets/costumes/7e300e1ab98e8f2578afa0338f01fdc5.svg) |
| 33 | anim???13 | `svg` | `(72, 133.61)` | [3a08547ba311662a9e09c9bf54f4da38.svg](../../assets/costumes/3a08547ba311662a9e09c9bf54f4da38.svg) |
| 34 | anim???14 | `svg` | `(72, 133.61)` | [2198d86674637b5a460145d914aeee83.svg](../../assets/costumes/2198d86674637b5a460145d914aeee83.svg) |
| 35 | anim???15 | `svg` | `(72, 133.61)` | [6b7549fc20107f5145089c735f051a66.svg](../../assets/costumes/6b7549fc20107f5145089c735f051a66.svg) |
| 36 | anim???16 | `svg` | `(72, 133.61)` | [986a8547bf766d52a2c9698ab1a79d24.svg](../../assets/costumes/986a8547bf766d52a2c9698ab1a79d24.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | aising1 | `wav` | 4.82 | 44100 | [cc85f2be1b1764358cd1ab84455d00a0.wav](../../assets/sounds/cc85f2be1b1764358cd1ab84455d00a0.wav) |
| 2 | aising2 | `wav` | 4.81 | 44100 | [005fd69af635eeee88d2515b0ff1fd4d.wav](../../assets/sounds/005fd69af635eeee88d2515b0ff1fd4d.wav) |
| 3 | aispeak1 | `wav` | 8.36 | 44100 | [2cafd1592fa01924b13f3cbffb1bdada.wav](../../assets/sounds/2cafd1592fa01924b13f3cbffb1bdada.wav) |
| 4 | aispeak2 | `wav` | 8.51 | 44100 | [c8e1bfd11759410ffa43805419850dec.wav](../../assets/sounds/c8e1bfd11759410ffa43805419850dec.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **260**
- Accounted for: **260** (`0` unaccounted)
- Rendered in code/reporters/menus: **253**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
