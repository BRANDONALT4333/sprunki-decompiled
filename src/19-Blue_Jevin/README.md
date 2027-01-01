# Blue (Jevin)

**Type:** Sprite · **Target index in `project.json`:** 19 · **Blocks:** 232 · **Scripts / stacks:** 18 · **Custom block definitions:** 8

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
| `layerOrder` | `19` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `0` |
| `y` | `16.16037849403216` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (9)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics`[id:ZYqZqV7y] `` | `Graphics` | sprite-local | `-40` | `ZY}qZq_V_7:yaY_ZK!km` |
| `` `Polo Im On RN`[id:HVkhUnUC] `` | `Polo Im On RN` | sprite-local | `"4"` | `]HV|khUn%(U`CuBc2YNl` |
| `` `MuteEnable`[id:KAc6v3EN] `` | `MuteEnable` | sprite-local | `"1"` | `KA%/c6v:3EN`K(KEG_D!` |
| `` `Graphics`[id:c69Gd9AH] `` | `Graphics` | sprite-local | `0` | `-c6?9Gd9AH1!zq#ka/J=` |
| `` `Polo Im On RN`[id:iYx9akvV] `` | `Polo Im On RN` | sprite-local | `0` | `iY@x:9-akvVBr3xjgzNR` |
| `` `MuteEnable`[id:nBAWE9N7] `` | `MuteEnable` | sprite-local | `0` | `nB)AW_-*E{9{N7gSr{x6` |
| `` `Graphics`[id:1KJ3L1fh] `` | `Graphics` | sprite-local | `0` | `1,~-K~J!3L1fh{6qCOl?` |
| `` `Polo Im On RN`[id:wrgAmcWs] `` | `Polo Im On RN` | sprite-local | `0` | `;+wrg/Amc[W^sm.(mec/` |
| `` `MuteEnable`[id:eoImFL1T] `` | `MuteEnable` | sprite-local | `0` | `eo.#I)m;FL1T;ahMBL}T` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (8)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `s=1.QOvl4GDF8wyvm=XO` | `Switch Costume (cos)` | cos | yes | [open](scripts/001_define_Switch_Costume_arg.scr) |
| `Ml3(#6550AfQ0^0CZ.Pn` | `function` | — | yes | [open](scripts/004_define_function.scr) |
| `p+` | `play loop (loop)` | loop | no | [open](scripts/007_define_play_loop_arg.scr) |
| `7LO*Jr{}!,vdEP;3GQv;` | `Stuff (loop)` | loop | yes | [open](scripts/008_define_Stuff_arg.scr) |
| `6VRtt^[}BAhD*!up{FT-` | `loop stuff (loop)` | loop | no | [open](scripts/011_define_loop_stuff_arg.scr) |
| `{A$~k3b5(}.7|k]_l.+h` | `same again` | — | no | [open](scripts/012_define_same_again.scr) |
| `p@` | `go down` | — | no | [open](scripts/017_define_go_down.scr) |
| `UG:mbD~FOF_40X~iml8d` | `same` | — | no | [open](scripts/018_define_same.scr) |

## Scripts and top-level stacks (18)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Switch Costume %s | 9 | 15 | `(1843, -39)` | [`001_define_Switch_Costume_arg.scr`](scripts/001_define_Switch_Costume_arg.scr) |
| 002 | broadcast hat | when I receive Kill someone | 3 | 4 | `(215, 8)` | [`002_when_I_receive_Kill_someone.scr`](scripts/002_when_I_receive_Kill_someone.scr) |
| 003 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(44, 44)` | [`003_when_I_receive_Phase_2.scr`](scripts/003_when_I_receive_Phase_2.scr) |
| 004 | custom block definition | define function | 3 | 4 | `(963, 52)` | [`004_define_function.scr`](scripts/004_define_function.scr) |
| 005 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`005_when_green_flag_clicked.scr`](scripts/005_when_green_flag_clicked.scr) |
| 006 | broadcast hat | when I receive Start Polo | 18 | 23 | `(106, 263)` | [`006_when_I_receive_Start_Polo.scr`](scripts/006_when_I_receive_Start_Polo.scr) |
| 007 | custom block definition | define play loop %s | 38 | 48 | `(624, 268)` | [`007_define_play_loop_arg.scr`](scripts/007_define_play_loop_arg.scr) |
| 008 | custom block definition | define Stuff %s | 8 | 11 | `(1244, 370)` | [`008_define_Stuff_arg.scr`](scripts/008_define_Stuff_arg.scr) |
| 009 | top-level stack (no event hat) | stack procedures_call | 1 | 1 | `(964, 406)` | [`009_stack_procedures_call.scr`](scripts/009_stack_procedures_call.scr) |
| 010 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1534, 676)` | [`010_when_I_receive_Start_Polo.scr`](scripts/010_when_I_receive_Start_Polo.scr) |
| 011 | custom block definition | define loop stuff %s | 7 | 13 | `(-586, 1027)` | [`011_define_loop_stuff_arg.scr`](scripts/011_define_loop_stuff_arg.scr) |
| 012 | custom block definition | define same again | 12 | 13 | `(1122, 1120)` | [`012_define_same_again.scr`](scripts/012_define_same_again.scr) |
| 013 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(248, 1373)` | [`013_when_I_receive_Loop_2.scr`](scripts/013_when_I_receive_Loop_2.scr) |
| 014 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(-3, 1374)` | [`014_when_I_receive_Loop_1.scr`](scripts/014_when_I_receive_Loop_1.scr) |
| 015 | click hat | when this sprite clicked | 2 | 2 | `(96, 1608)` | [`015_when_this_sprite_clicked.scr`](scripts/015_when_this_sprite_clicked.scr) |
| 016 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`016_when_I_receive_Restart.scr`](scripts/016_when_I_receive_Restart.scr) |
| 017 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`017_define_go_down.scr`](scripts/017_define_go_down.scr) |
| 018 | custom block definition | define same | 15 | 15 | `(1172, 2151)` | [`018_define_same.scr`](scripts/018_define_same.scr) |

## Costumes (16)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(75.65, 133.61)` | [a43501db4b83e7684b7e6bbb0f735027.svg](../../assets/costumes/a43501db4b83e7684b7e6bbb0f735027.svg) |
| 2 | idle2 | `svg` | `(74.65, 133.61)` | [55da7779a61dee195eda9944cf299340.svg](../../assets/costumes/55da7779a61dee195eda9944cf299340.svg) |
| 3 | anim | `svg` | `(75.65, 136.73)` | [0d05728581b12314227f2b25166356be.svg](../../assets/costumes/0d05728581b12314227f2b25166356be.svg) |
| 4 | anim2 | `svg` | `(75.65, 133.61)` | [e11778dac605674d786d25e58fa45d63.svg](../../assets/costumes/e11778dac605674d786d25e58fa45d63.svg) |
| 5 | anim7 | `svg` | `(75.65, 133.61)` | [2b1dd1dd78e4136b0e8b4b1cd2266560.svg](../../assets/costumes/2b1dd1dd78e4136b0e8b4b1cd2266560.svg) |
| 6 | anim3 | `svg` | `(75.65, 133.61)` | [0378dc08fa7ad7240fe3703bf83ab4ad.svg](../../assets/costumes/0378dc08fa7ad7240fe3703bf83ab4ad.svg) |
| 7 | anim4 | `svg` | `(75.65, 133.61)` | [69bc5d3d54732f431ba36d2572cd1c04.svg](../../assets/costumes/69bc5d3d54732f431ba36d2572cd1c04.svg) |
| 8 | anim8 | `svg` | `(75.65, 133.61)` | [fa032860b13185f0abdb4e6baf8e9aa7.svg](../../assets/costumes/fa032860b13185f0abdb4e6baf8e9aa7.svg) |
| 9 | anim5 | `svg` | `(75.65, 133.61)` | [ac031947c90703b0fcaef6345f1fce84.svg](../../assets/costumes/ac031947c90703b0fcaef6345f1fce84.svg) |
| 10 | anim9 | `svg` | `(75.65, 133.61)` | [79a43de851d6489f50ca89328372fa50.svg](../../assets/costumes/79a43de851d6489f50ca89328372fa50.svg) |
| 11 | anim6 | `svg` | `(75.65, 134.73)` | [8d4d3aafbefe7afbcbe029c529ef1af6.svg](../../assets/costumes/8d4d3aafbefe7afbcbe029c529ef1af6.svg) |
| 12 | anim??? | `svg` | `(74.65, 133.61)` | [131e598e1a4c7d2e33ed13d92582dd66.svg](../../assets/costumes/131e598e1a4c7d2e33ed13d92582dd66.svg) |
| 13 | anim???2 | `svg` | `(74.65, 133.61)` | [ade4ef3d783deb40f6eff3577c871a62.svg](../../assets/costumes/ade4ef3d783deb40f6eff3577c871a62.svg) |
| 14 | anim???3 | `svg` | `(74.65, 133.61)` | [cb89e9098edf6dcca67c8381b8e5522f.svg](../../assets/costumes/cb89e9098edf6dcca67c8381b8e5522f.svg) |
| 15 | anim???4 | `svg` | `(74.65, 133.61)` | [6039bdae58ce5cfb68483b64b9176f92.svg](../../assets/costumes/6039bdae58ce5cfb68483b64b9176f92.svg) |
| 16 | anim???5 | `svg` | `(74.65, 133.61)` | [d4fe2304da2029b2a5438f9194aecc14.svg](../../assets/costumes/d4fe2304da2029b2a5438f9194aecc14.svg) |

## Sounds (6)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | new choir1 | `wav` | 8.49 | 44100 | [a241da320fdf120b146456732065baa6.wav](../../assets/sounds/a241da320fdf120b146456732065baa6.wav) |
| 2 | new choir2 | `wav` | 8.74 | 44100 | [c05fb970b4d75f940ab7a6dc54d672a8.wav](../../assets/sounds/c05fb970b4d75f940ab7a6dc54d672a8.wav) |
| 3 | male choir | `wav` | 11.59 | 44100 | [acaf6404c535865366f3ec3f5f4757a7.wav](../../assets/sounds/acaf6404c535865366f3ec3f5f4757a7.wav) |
| 4 | male choir2 | `wav` | 11.17 | 44100 | [1259ba8412c42cdade7048ca04e35f4a.wav](../../assets/sounds/1259ba8412c42cdade7048ca04e35f4a.wav) |
| 5 | choir1 old | `wav` | 9.42 | 44100 | [304cc4859cb39313ff0948047c5ff11e.wav](../../assets/sounds/304cc4859cb39313ff0948047c5ff11e.wav) |
| 6 | choir2 old | `wav` | 9.84 | 44100 | [ee4e3c3c7d03f577a31e16d85f142b3e.wav](../../assets/sounds/ee4e3c3c7d03f577a31e16d85f142b3e.wav) |

## Original Scratch comments

- Total comments in this target: **1**
- Attached notes preserved inline in `.scr` scripts: **1**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **232**
- Accounted for: **232** (`0` unaccounted)
- Rendered in code/reporters/menus: **225**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
