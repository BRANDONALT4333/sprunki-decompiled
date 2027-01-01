# Green (Vineria)

**Type:** Sprite · **Target index in `project.json`:** 5 · **Blocks:** 210 · **Scripts / stacks:** 21 · **Custom block definitions:** 8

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
| `layerOrder` | `26` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `130` |
| `y` | `-214.54202341758713` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (6)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics`[id:gtCfxz7H] `` | `Graphics` | sprite-local | `-40` | `gtCfxz7!=}Hx:_%s6oLX` |
| `` `Polo Im On RN`[id:urlreyKr] `` | `Polo Im On RN` | sprite-local | `"6"` | `ur?}lr(ey-KrLsfs,`X#` |
| `` `MuteEnable`[id:HgghjUWd] `` | `MuteEnable` | sprite-local | `"0"` | `HgghjUWd8a|B4x3g!{g1` |
| `` `Graphics`[id:KuoF00XU] `` | `Graphics` | sprite-local | `0` | `Ku:[#oF00XU+yvAH#dG#` |
| `` `Polo Im On RN`[id:X8SBNnMZ] `` | `Polo Im On RN` | sprite-local | `0` | `X:/8S[BNnM#ZugzwrN^C` |
| `` `MuteEnable`[id:2IqwjGte] `` | `MuteEnable` | sprite-local | `0` | `2Iqw?jGte-T|S~sR2sG;` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (8)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `)ooO]YJW_+CCXb./B54B` | `function` | — | yes | [open](scripts/007_define_function.scr) |
| `mW` | `play loop (loop)` | loop | no | [open](scripts/009_define_play_loop_arg.scr) |
| `q+s``?bv(4UwR}H#GXpz` | `Switch Costume (cos)` | cos | yes | [open](scripts/010_define_Switch_Costume_arg.scr) |
| `gTRxJM2*wt4rRoi@:fRb` | `Stuff (loop)` | loop | yes | [open](scripts/012_define_Stuff_arg.scr) |
| `-X1bYfWR)$_h#fhdSU)h` | `shakey shakey` | — | no | [open](scripts/013_define_shakey_shakey.scr) |
| `.LalrE!=2(h8}*r8a1en` | `loop stuff (loop)` | loop | no | [open](scripts/015_define_loop_stuff_arg.scr) |
| `Dk}K1^J8~7JzBaaDigF4` | `shakey shakey 2` | — | no | [open](scripts/020_define_shakey_shakey_2.scr) |
| `m5` | `go down` | — | no | [open](scripts/021_define_go_down.scr) |

## Scripts and top-level stacks (21)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | broadcast hat | when I receive Kill someone | 3 | 4 | `(1346, -217)` | [`001_when_I_receive_Kill_someone.scr`](scripts/001_when_I_receive_Kill_someone.scr) |
| 002 | top-level stack (no event hat) | stack data_setvariableto | 1 | 1 | `(-70, -216)` | [`002_stack_data_setvariableto.scr`](scripts/002_stack_data_setvariableto.scr) |
| 003 | top-level stack (no event hat) | stack data_setvariableto | 1 | 1 | `(-70, -216)` | [`003_stack_data_setvariableto.scr`](scripts/003_stack_data_setvariableto.scr) |
| 004 | top-level stack (no event hat) | stack data_setvariableto | 1 | 1 | `(-70, -216)` | [`004_stack_data_setvariableto.scr`](scripts/004_stack_data_setvariableto.scr) |
| 005 | top-level stack (no event hat) | stack data_setvariableto | 1 | 1 | `(-70, -216)` | [`005_stack_data_setvariableto.scr`](scripts/005_stack_data_setvariableto.scr) |
| 006 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(44, 44)` | [`006_when_I_receive_Phase_2.scr`](scripts/006_when_I_receive_Phase_2.scr) |
| 007 | custom block definition | define function | 3 | 4 | `(925, 57)` | [`007_define_function.scr`](scripts/007_define_function.scr) |
| 008 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`008_when_green_flag_clicked.scr`](scripts/008_when_green_flag_clicked.scr) |
| 009 | custom block definition | define play loop %s | 10 | 20 | `(516, 106)` | [`009_define_play_loop_arg.scr`](scripts/009_define_play_loop_arg.scr) |
| 010 | custom block definition | define Switch Costume %s | 9 | 15 | `(1943, 106)` | [`010_define_Switch_Costume_arg.scr`](scripts/010_define_Switch_Costume_arg.scr) |
| 011 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 240)` | [`011_when_I_receive_Start_Polo.scr`](scripts/011_when_I_receive_Start_Polo.scr) |
| 012 | custom block definition | define Stuff %s | 8 | 11 | `(1300, 263)` | [`012_define_Stuff_arg.scr`](scripts/012_define_Stuff_arg.scr) |
| 013 | custom block definition | define shakey shakey | 19 | 20 | `(908, 767)` | [`013_define_shakey_shakey.scr`](scripts/013_define_shakey_shakey.scr) |
| 014 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1433, 1095)` | [`014_when_I_receive_Start_Polo.scr`](scripts/014_when_I_receive_Start_Polo.scr) |
| 015 | custom block definition | define loop stuff %s | 7 | 13 | `(-448, 1198)` | [`015_define_loop_stuff_arg.scr`](scripts/015_define_loop_stuff_arg.scr) |
| 016 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(70, 1364)` | [`016_when_I_receive_Loop_1.scr`](scripts/016_when_I_receive_Loop_1.scr) |
| 017 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(376, 1374)` | [`017_when_I_receive_Loop_2.scr`](scripts/017_when_I_receive_Loop_2.scr) |
| 018 | click hat | when this sprite clicked | 2 | 2 | `(96, 1608)` | [`018_when_this_sprite_clicked.scr`](scripts/018_when_this_sprite_clicked.scr) |
| 019 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`019_when_I_receive_Restart.scr`](scripts/019_when_I_receive_Restart.scr) |
| 020 | custom block definition | define shakey shakey 2 | 10 | 11 | `(908, 1921)` | [`020_define_shakey_shakey_2.scr`](scripts/020_define_shakey_shakey_2.scr) |
| 021 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`021_define_go_down.scr`](scripts/021_define_go_down.scr) |

## Costumes (14)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(85.01, 171.22)` | [876921f082afc3d621d511481167abc4.svg](../../assets/costumes/876921f082afc3d621d511481167abc4.svg) |
| 2 | idle2 | `svg` | `(90.3, 156.06)` | [e6c8a300c38a43c2dbb90f64537e6cfd.svg](../../assets/costumes/e6c8a300c38a43c2dbb90f64537e6cfd.svg) |
| 3 | anim | `svg` | `(89, 172.75)` | [38add8d0e41a04b9a5d14e855acbdaaa.svg](../../assets/costumes/38add8d0e41a04b9a5d14e855acbdaaa.svg) |
| 4 | anim2 | `svg` | `(90.04, 173.5)` | [bf614aba859b37bfd7213f67f92ed8ba.svg](../../assets/costumes/bf614aba859b37bfd7213f67f92ed8ba.svg) |
| 5 | anim3 | `svg` | `(76.66, 163.95)` | [736c12fd29f778d567381c67a4c214ef.svg](../../assets/costumes/736c12fd29f778d567381c67a4c214ef.svg) |
| 6 | anim4 | `svg` | `(79.91, 167.65)` | [8ffd72fada67b9ebd8f10f95be6587b4.svg](../../assets/costumes/8ffd72fada67b9ebd8f10f95be6587b4.svg) |
| 7 | anim5 | `svg` | `(89, 172.75)` | [d84998fc888ff5404ea91bcab5bbc589.svg](../../assets/costumes/d84998fc888ff5404ea91bcab5bbc589.svg) |
| 8 | anim6 | `svg` | `(90.04, 173.5)` | [9f141b786d05d4c3b9c6f42e152dff7a.svg](../../assets/costumes/9f141b786d05d4c3b9c6f42e152dff7a.svg) |
| 9 | anim7 | `svg` | `(76.66, 163.95)` | [7a7506f1b2761f0d2e1bd07777ed1fe6.svg](../../assets/costumes/7a7506f1b2761f0d2e1bd07777ed1fe6.svg) |
| 10 | anim8 | `svg` | `(79.91, 167.65)` | [8da6a94cba1e18547efbd568e8398f6d.svg](../../assets/costumes/8da6a94cba1e18547efbd568e8398f6d.svg) |
| 11 | anim??? | `svg` | `(89.3, 163.74)` | [75410e9a167f71372a39d423de55e9fa.svg](../../assets/costumes/75410e9a167f71372a39d423de55e9fa.svg) |
| 12 | anim???2 | `svg` | `(96.6, 150.07)` | [ecfd8e41101e0d559b9dfd0a912ad54e.svg](../../assets/costumes/ecfd8e41101e0d559b9dfd0a912ad54e.svg) |
| 13 | anim???3 | `svg` | `(89.52, 159.39)` | [08df184dc591c9c67082d8871bbaa6a9.svg](../../assets/costumes/08df184dc591c9c67082d8871bbaa6a9.svg) |
| 14 | anim???4 | `svg` | `(91.3, 146.33)` | [270a8e8be43360898bccd0985a3dcf78.svg](../../assets/costumes/270a8e8be43360898bccd0985a3dcf78.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | shaky shaky | `wav` | 5.04 | 44100 | [7f08e76918d14fdfa46c4c61728808fc.wav](../../assets/sounds/7f08e76918d14fdfa46c4c61728808fc.wav) |
| 2 | shaky shaky2 | `wav` | 5.04 | 44100 | [7f08e76918d14fdfa46c4c61728808fc.wav](../../assets/sounds/7f08e76918d14fdfa46c4c61728808fc.wav) |
| 3 | shakey | `wav` | 7.15 | 44100 | [9a64e35275249dafad42b40a2aedf53d.wav](../../assets/sounds/9a64e35275249dafad42b40a2aedf53d.wav) |
| 4 | shakey2 | `wav` | 7.15 | 44100 | [9a64e35275249dafad42b40a2aedf53d.wav](../../assets/sounds/9a64e35275249dafad42b40a2aedf53d.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **210**
- Accounted for: **210** (`0` unaccounted)
- Rendered in code/reporters/menus: **203**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
