# Brown (brud)

**Type:** Sprite · **Target index in `project.json`:** 7 · **Blocks:** 239 · **Scripts / stacks:** 17 · **Custom block definitions:** 8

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
| `layerOrder` | `13` |
| `currentCostume` | `2` |
| `visible` | `true` |
| `x` | `65` |
| `y` | `14.232027738472247` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (6)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics`[id:ojkVb8Uz] `` | `Graphics` | sprite-local | `-40` | `oj/?kV.!b?%8Uz}7+9is` |
| `` `Polo Im On RN`[id:9YD7LgA4] `` | `Polo Im On RN` | sprite-local | `"5"` | `9?YD7L}|g~A48+20.+3V` |
| `` `MuteEnable`[id:pnoH8keh] `` | `MuteEnable` | sprite-local | `"1"` | `p)n[oH8ke_hYn2cakR+a` |
| `` `Graphics`[id:7hFICwfu] `` | `Graphics` | sprite-local | `0` | `7hF`}IC.w%fuy`rW7E5Y` |
| `` `Polo Im On RN`[id:3iClZbtH] `` | `Polo Im On RN` | sprite-local | `0` | `3iC}*l:)ZbtH{v#-ST5j` |
| `` `MuteEnable`[id:UlSbTYTn] `` | `MuteEnable` | sprite-local | `0` | `UlS:bTYTnKXwm}1vv8qQ` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (8)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `H(odyZ2Ptv;9@,h-S5a2` | `Switch Costume (cos)` | cos | yes | [open](scripts/001_define_Switch_Costume_arg.scr) |
| `F-GN!@Nwg+2FPw4J^Eiz` | `function` | — | yes | [open](scripts/005_define_function.scr) |
| `K8P~JU4nApiq#nS!fOI2` | `Stuff (loop)` | loop | yes | [open](scripts/006_define_Stuff_arg.scr) |
| `z_R|k|C+TiUulQ+st+3#` | `same` | — | no | [open](scripts/008_define_same.scr) |
| `nb` | `play loop (loop)` | loop | no | [open](scripts/009_define_play_loop_arg.scr) |
| `mm[sy^9Yc!Dr=p-MywqR` | `loop stuff (loop)` | loop | no | [open](scripts/011_define_loop_stuff_arg.scr) |
| `/_SL_!yZG]}f7OUU_/S-` | `gwah` | — | no | [open](scripts/012_define_gwah.scr) |
| `nk` | `go down` | — | no | [open](scripts/017_define_go_down.scr) |

## Scripts and top-level stacks (17)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Switch Costume %s | 8 | 13 | `(1365, -320)` | [`001_define_Switch_Costume_arg.scr`](scripts/001_define_Switch_Costume_arg.scr) |
| 002 | green-flag hat | when green flag clicked | 2 | 2 | `(-396, -119)` | [`002_when_green_flag_clicked.scr`](scripts/002_when_green_flag_clicked.scr) |
| 003 | broadcast hat | when I receive Start Polo | 18 | 23 | `(25, -4)` | [`003_when_I_receive_Start_Polo.scr`](scripts/003_when_I_receive_Start_Polo.scr) |
| 004 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-407, 51)` | [`004_when_I_receive_Phase_2.scr`](scripts/004_when_I_receive_Phase_2.scr) |
| 005 | custom block definition | define function | 3 | 4 | `(568, 155)` | [`005_define_function.scr`](scripts/005_define_function.scr) |
| 006 | custom block definition | define Stuff %s | 8 | 11 | `(1571, 266)` | [`006_define_Stuff_arg.scr`](scripts/006_define_Stuff_arg.scr) |
| 007 | broadcast hat | when I receive Kill someone | 3 | 4 | `(-415, 292)` | [`007_when_I_receive_Kill_someone.scr`](scripts/007_when_I_receive_Kill_someone.scr) |
| 008 | custom block definition | define same | 23 | 24 | `(973, 375)` | [`008_define_same.scr`](scripts/008_define_same.scr) |
| 009 | custom block definition | define play loop %s | 10 | 20 | `(607, 462)` | [`009_define_play_loop_arg.scr`](scripts/009_define_play_loop_arg.scr) |
| 010 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1688, 802)` | [`010_when_I_receive_Start_Polo.scr`](scripts/010_when_I_receive_Start_Polo.scr) |
| 011 | custom block definition | define loop stuff %s | 7 | 13 | `(-561, 1080)` | [`011_define_loop_stuff_arg.scr`](scripts/011_define_loop_stuff_arg.scr) |
| 012 | custom block definition | define gwah | 41 | 42 | `(621, 1200)` | [`012_define_gwah.scr`](scripts/012_define_gwah.scr) |
| 013 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(112, 1216)` | [`013_when_I_receive_Loop_1.scr`](scripts/013_when_I_receive_Loop_1.scr) |
| 014 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(48, 1328)` | [`014_when_I_receive_Loop_2.scr`](scripts/014_when_I_receive_Loop_2.scr) |
| 015 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`015_when_this_sprite_clicked.scr`](scripts/015_when_this_sprite_clicked.scr) |
| 016 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`016_when_I_receive_Restart.scr`](scripts/016_when_I_receive_Restart.scr) |
| 017 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`017_define_go_down.scr`](scripts/017_define_go_down.scr) |

## Costumes (19)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(65.16, 191.52)` | [d8d68126b5adc22c77480dd7d6bef466.svg](../../assets/costumes/d8d68126b5adc22c77480dd7d6bef466.svg) |
| 2 | idle2 | `svg` | `(63.91, 133.61)` | [ea45f13a799706ddf7fb1b07422625a4.svg](../../assets/costumes/ea45f13a799706ddf7fb1b07422625a4.svg) |
| 3 | anim | `svg` | `(65.16, 196.52)` | [872792c52e3181209e0307c4b2a78897.svg](../../assets/costumes/872792c52e3181209e0307c4b2a78897.svg) |
| 4 | anim2 | `svg` | `(65.16, 194.52)` | [8d804f94ad4149c42ca0c4923b719b79.svg](../../assets/costumes/8d804f94ad4149c42ca0c4923b719b79.svg) |
| 5 | anim3 | `svg` | `(65.16, 193.52)` | [ec954a0be3126da2552799cf415a0485.svg](../../assets/costumes/ec954a0be3126da2552799cf415a0485.svg) |
| 6 | anim4 | `svg` | `(68.16, 189.52)` | [e4c8d359335490bf3c8c52010cbd09ff.svg](../../assets/costumes/e4c8d359335490bf3c8c52010cbd09ff.svg) |
| 7 | anim5 | `svg` | `(67.16, 190.52)` | [1548c6d9a5dc2e7bf1ec567ec8924e6c.svg](../../assets/costumes/1548c6d9a5dc2e7bf1ec567ec8924e6c.svg) |
| 8 | anim6 | `svg` | `(66.16, 191.52)` | [79accc0607a884099d08c57247bbe3d9.svg](../../assets/costumes/79accc0607a884099d08c57247bbe3d9.svg) |
| 9 | anim7 | `svg` | `(62.16, 189.52)` | [7fddf5dab621bb1cce90c2e25d2514d2.svg](../../assets/costumes/7fddf5dab621bb1cce90c2e25d2514d2.svg) |
| 10 | anim8 | `svg` | `(63.16, 190.52)` | [692065e87668aec7c87ee19b010351bc.svg](../../assets/costumes/692065e87668aec7c87ee19b010351bc.svg) |
| 11 | anim9 | `svg` | `(64.16, 191.52)` | [3759155fe0d195a7b9f885bdc34b14e1.svg](../../assets/costumes/3759155fe0d195a7b9f885bdc34b14e1.svg) |
| 12 | anim??? | `svg` | `(63.91, 133.61)` | [51e9e6032821c0756eca633500e03340.svg](../../assets/costumes/51e9e6032821c0756eca633500e03340.svg) |
| 13 | anim???2 | `svg` | `(63.91, 133.61)` | [eb9bd9ec88dd4539baca146b5ee0daad.svg](../../assets/costumes/eb9bd9ec88dd4539baca146b5ee0daad.svg) |
| 14 | anim???3 | `svg` | `(63.91, 133.61)` | [38bf140a375b3e686e6a5e72ba756bc5.svg](../../assets/costumes/38bf140a375b3e686e6a5e72ba756bc5.svg) |
| 15 | anim???4 | `svg` | `(63.91, 133.61)` | [5f2508d7416b5eb2fd500ee2e18320e7.svg](../../assets/costumes/5f2508d7416b5eb2fd500ee2e18320e7.svg) |
| 16 | anim???5 | `svg` | `(66.91, 133.61)` | [9e4cc824105eca0301becf0ce416c9aa.svg](../../assets/costumes/9e4cc824105eca0301becf0ce416c9aa.svg) |
| 17 | anim???6 | `svg` | `(65.91, 133.61)` | [1201b0d196d10f73094c7610b7fc5989.svg](../../assets/costumes/1201b0d196d10f73094c7610b7fc5989.svg) |
| 18 | anim???7 | `svg` | `(61.59, 133.61)` | [a5ff1eb07ea50bf7c26137616c7641b8.svg](../../assets/costumes/a5ff1eb07ea50bf7c26137616c7641b8.svg) |
| 19 | anim???8 | `svg` | `(61.91, 133.61)` | [7e3afca1877d497b87badc248bf17a0c.svg](../../assets/costumes/7e3afca1877d497b87badc248bf17a0c.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | goofy ahh thing | `wav` | 4.81 | 44100 | [ef3c0e50f5c2ac26bfc5700fce42db63.wav](../../assets/sounds/ef3c0e50f5c2ac26bfc5700fce42db63.wav) |
| 2 | goofy ahh thing2 | `wav` | 4.81 | 44100 | [ef3c0e50f5c2ac26bfc5700fce42db63.wav](../../assets/sounds/ef3c0e50f5c2ac26bfc5700fce42db63.wav) |
| 3 | weird sound | `wav` | 6.88 | 44100 | [347dead247cb42851bb4f766ad2da762.wav](../../assets/sounds/347dead247cb42851bb4f766ad2da762.wav) |
| 4 | weird sound2 | `wav` | 6.88 | 44100 | [d7dff4e0ca2d49846587f42fe1ee1c8f.wav](../../assets/sounds/d7dff4e0ca2d49846587f42fe1ee1c8f.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **239**
- Accounted for: **239** (`0` unaccounted)
- Rendered in code/reporters/menus: **232**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
