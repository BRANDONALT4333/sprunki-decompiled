# Purple (Durple)

**Type:** Sprite · **Target index in `project.json`:** 12 · **Blocks:** 312 · **Scripts / stacks:** 17 · **Custom block definitions:** 7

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
| `layerOrder` | `21` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `-65` |
| `y` | `-210.56889399196035` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (16)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics`[id:5oOPFqSV] `` | `Graphics` | sprite-local | `-40` | `5o:~OPFqSVrjbHacerp?` |
| `` `Polo Im On RN`[id:wQIwIwX0] `` | `Polo Im On RN` | sprite-local | `"3"` | `wQIw|I/wX06uu^MvOkoG` |
| `` `MuteEnable`[id:CrrKy2k4] `` | `MuteEnable` | sprite-local | `"1"` | `/Crr(Ky2k`4/^ooAg4mL` |
| `` `Graphics`[id:7hFICwfu] `` | `Graphics` | sprite-local | `0` | `7hF`}IC.w%fuy`rW7E5Y` |
| `` `Polo Im On RN`[id:3iClZbtH] `` | `Polo Im On RN` | sprite-local | `0` | `3iC}*l:)ZbtH{v#-ST5j` |
| `` `MuteEnable`[id:UlSbTYTn] `` | `MuteEnable` | sprite-local | `0` | `UlS:bTYTnKXwm}1vv8qQ` |
| `` `Graphics`[id:0RsU7qxd] `` | `Graphics` | sprite-local | `0` | `0RsU7qxd}%*lEOIUxFO]` |
| `` `Polo Im On RN`[id:s287krDj] `` | `Polo Im On RN` | sprite-local | `0` | `s{2_87^kr?Dj%HM9!*%+` |
| `` `MuteEnable`[id:FQ3lZ0tN] `` | `MuteEnable` | sprite-local | `0` | `[F},Q/3`],lZ0tNl|F?8` |
| `` `Graphics`[id:LTPPWA5P] `` | `Graphics` | sprite-local | `0` | `L|T.PPWA5%P7-~4)vnX~` |
| `` `Polo Im On RN`[id:0s3eXBxF] `` | `Polo Im On RN` | sprite-local | `0` | `-`_0:s3eXB|xF`[tz(`S` |
| `` `MuteEnable`[id:00xwBfpY] `` | `MuteEnable` | sprite-local | `0` | `00@xwBfp%YC#e.wte}T?` |
| `` `Graphics`[id:eaoEkJ3F] `` | `Graphics` | sprite-local | `0` | `ea#oE-+k;J{3Fn2Cvx:v` |
| `` `Polo Im On RN`[id:weDzuZch] `` | `Polo Im On RN` | sprite-local | `0` | `we-[._Dzu@]Z+c.h))T!` |
| `` `MuteEnable`[id:SNtezWau] `` | `MuteEnable` | sprite-local | `0` | `)#SN=tez]Wau2*1ER97+` |
| `` `Place taken` `` | `Place taken` | sprite-local | `0` | `8850HBtz?$lZ-9u6kCGW` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (7)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `D/U3eH%XRH(xiX+0W!CQ` | `Stuff (loop)` | loop | yes | [open](scripts/001_define_Stuff_arg.scr) |
| `nR%tihR4L~m7HZI/z6Z=` | `function` | — | yes | [open](scripts/002_define_function.scr) |
| `op` | `play loop (loop)` | loop | no | [open](scripts/006_define_play_loop_arg.scr) |
| `Z-JOTvkN5woFvK!L!+ff` | `Switch Costume (cos)` | cos | yes | [open](scripts/007_define_Switch_Costume_arg.scr) |
| `xxBLlbKjI`VroH0ww/CT` | `loop stuff (loop)` | loop | no | [open](scripts/010_define_loop_stuff_arg.scr) |
| `9|!{++xE1_CE9V?+QG/)` | `waah` | — | no | [open](scripts/012_define_waah.scr) |
| `oy` | `go down` | — | no | [open](scripts/017_define_go_down.scr) |

## Scripts and top-level stacks (17)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Stuff %s | 8 | 11 | `(1353, -355)` | [`001_define_Stuff_arg.scr`](scripts/001_define_Stuff_arg.scr) |
| 002 | custom block definition | define function | 3 | 4 | `(498, -176)` | [`002_define_function.scr`](scripts/002_define_function.scr) |
| 003 | green-flag hat | when green flag clicked | 2 | 2 | `(66, -132)` | [`003_when_green_flag_clicked.scr`](scripts/003_when_green_flag_clicked.scr) |
| 004 | broadcast hat | when I receive Kill someone | 3 | 4 | `(-395, -78)` | [`004_when_I_receive_Kill_someone.scr`](scripts/004_when_I_receive_Kill_someone.scr) |
| 005 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 34)` | [`005_when_I_receive_Start_Polo.scr`](scripts/005_when_I_receive_Start_Polo.scr) |
| 006 | custom block definition | define play loop %s | 110 | 120 | `(554, 134)` | [`006_define_play_loop_arg.scr`](scripts/006_define_play_loop_arg.scr) |
| 007 | custom block definition | define Switch Costume %s | 9 | 15 | `(1771, 135)` | [`007_define_Switch_Costume_arg.scr`](scripts/007_define_Switch_Costume_arg.scr) |
| 008 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-339, 160)` | [`008_when_I_receive_Phase_2.scr`](scripts/008_when_I_receive_Phase_2.scr) |
| 009 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1506, 719)` | [`009_when_I_receive_Start_Polo.scr`](scripts/009_when_I_receive_Start_Polo.scr) |
| 010 | custom block definition | define loop stuff %s | 7 | 13 | `(-529, 1057)` | [`010_define_loop_stuff_arg.scr`](scripts/010_define_loop_stuff_arg.scr) |
| 011 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(43, 1121)` | [`011_when_I_receive_Loop_1.scr`](scripts/011_when_I_receive_Loop_1.scr) |
| 012 | custom block definition | define waah | 12 | 13 | `(1009, 1128)` | [`012_define_waah.scr`](scripts/012_define_waah.scr) |
| 013 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(55, 1288)` | [`013_when_I_receive_Loop_2.scr`](scripts/013_when_I_receive_Loop_2.scr) |
| 014 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`014_when_this_sprite_clicked.scr`](scripts/014_when_this_sprite_clicked.scr) |
| 015 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`015_when_I_receive_Restart.scr`](scripts/015_when_I_receive_Restart.scr) |
| 016 | top-level stack (no event hat) | stack procedures_call | 25 | 24 | `(986, 2005)` | [`016_stack_procedures_call.scr`](scripts/016_stack_procedures_call.scr) |
| 017 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`017_define_go_down.scr`](scripts/017_define_go_down.scr) |

## Costumes (29)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(79.67, 163.38)` | [89536b13f86fa5415b0d51716634fa9e.svg](../../assets/costumes/89536b13f86fa5415b0d51716634fa9e.svg) |
| 2 | idle2 | `svg` | `(78.67, 157.75)` | [70a9972e0b69781017187642e8a2d7bd.svg](../../assets/costumes/70a9972e0b69781017187642e8a2d7bd.svg) |
| 3 | anim | `svg` | `(79.67, 163.38)` | [4767571f3fa108616d22fe1fe412864f.svg](../../assets/costumes/4767571f3fa108616d22fe1fe412864f.svg) |
| 4 | anim2 | `svg` | `(79.67, 164.38)` | [84d98778bf55399b6f308cfad1091784.svg](../../assets/costumes/84d98778bf55399b6f308cfad1091784.svg) |
| 5 | anim3 | `svg` | `(79.67, 165.38)` | [d3c7b8d629c4f4493a5e15872d2fdfb5.svg](../../assets/costumes/d3c7b8d629c4f4493a5e15872d2fdfb5.svg) |
| 6 | anim4 | `svg` | `(79.67, 162.38)` | [c05c276a4e105bf5e8e1c8fd6268b25a.svg](../../assets/costumes/c05c276a4e105bf5e8e1c8fd6268b25a.svg) |
| 7 | anim5 | `svg` | `(79.67, 163.38)` | [16e7e7c0fde7cce06ade37deec452b76.svg](../../assets/costumes/16e7e7c0fde7cce06ade37deec452b76.svg) |
| 8 | anim6 | `svg` | `(81.67, 161.38)` | [b4fa32afc5410c06088296fdb04a60fa.svg](../../assets/costumes/b4fa32afc5410c06088296fdb04a60fa.svg) |
| 9 | anim7 | `svg` | `(80.67, 162.38)` | [e6a52c52b2e7a452a74972d571d4ba77.svg](../../assets/costumes/e6a52c52b2e7a452a74972d571d4ba77.svg) |
| 10 | anim8 | `svg` | `(77.67, 161.38)` | [ef57346837f5252c4e7698aed067f02d.svg](../../assets/costumes/ef57346837f5252c4e7698aed067f02d.svg) |
| 11 | anim9 | `svg` | `(78.67, 162.38)` | [e6c513e1011a5af67d71840a9a5fde76.svg](../../assets/costumes/e6c513e1011a5af67d71840a9a5fde76.svg) |
| 12 | anim10 | `svg` | `(79.67, 167.38)` | [b5c3c94ae6d752f32cb87df1a335e4af.svg](../../assets/costumes/b5c3c94ae6d752f32cb87df1a335e4af.svg) |
| 13 | anim11 | `svg` | `(79.67, 165.38)` | [46594bafc86ab163fed27ba3bbaf29c1.svg](../../assets/costumes/46594bafc86ab163fed27ba3bbaf29c1.svg) |
| 14 | anim12 | `svg` | `(79.67, 160.38)` | [f4271aab34a695e26eb6f7adbfeb3565.svg](../../assets/costumes/f4271aab34a695e26eb6f7adbfeb3565.svg) |
| 15 | anim13 | `svg` | `(79.67, 161.38)` | [285c68a9b4d342ac86d21a19d48f61ac.svg](../../assets/costumes/285c68a9b4d342ac86d21a19d48f61ac.svg) |
| 16 | anim14 | `svg` | `(79.67, 162.38)` | [67239acc2199a21681763df4000a455d.svg](../../assets/costumes/67239acc2199a21681763df4000a455d.svg) |
| 17 | anim15 | `svg` | `(79.67, 163.38)` | [08ebc95124d4b19d5ca820af40bb0a5f.svg](../../assets/costumes/08ebc95124d4b19d5ca820af40bb0a5f.svg) |
| 18 | anim??? | `svg` | `(78.67, 160.75)` | [a420a8c6d770a3e964ae94e1e41bd55e.svg](../../assets/costumes/a420a8c6d770a3e964ae94e1e41bd55e.svg) |
| 19 | anim???2 | `svg` | `(78.67, 162.75)` | [d7824f74368f27c3227b0749ae9e1af8.svg](../../assets/costumes/d7824f74368f27c3227b0749ae9e1af8.svg) |
| 20 | anim???3 | `svg` | `(78.67, 152.75)` | [8ef0cc5d3a4523974b7b123e77b7abcc.svg](../../assets/costumes/8ef0cc5d3a4523974b7b123e77b7abcc.svg) |
| 21 | anim???4 | `svg` | `(78.67, 150.88)` | [c6a62d64fc2e57a0976c1b981baee01a.svg](../../assets/costumes/c6a62d64fc2e57a0976c1b981baee01a.svg) |
| 22 | anim???5 | `svg` | `(78.86, 152.56)` | [186f3c63ddecb201b77ecc86d8636d30.svg](../../assets/costumes/186f3c63ddecb201b77ecc86d8636d30.svg) |
| 23 | anim???6 | `svg` | `(78.67, 156.75)` | [c452b267e2d79ddaa1e7902aa88d37e2.svg](../../assets/costumes/c452b267e2d79ddaa1e7902aa88d37e2.svg) |
| 24 | anim???7 | `svg` | `(79.27, 156.49)` | [aa001dbb47f60177e758bab3522d471c.svg](../../assets/costumes/aa001dbb47f60177e758bab3522d471c.svg) |
| 25 | anim???8 | `svg` | `(77.8, 156.92)` | [5fffcf256ba81c2f02e37921869894f7.svg](../../assets/costumes/5fffcf256ba81c2f02e37921869894f7.svg) |
| 26 | anim???9 | `svg` | `(79.27, 156.49)` | [0f8bf1d675102e9a0a5d0ccc7f9eca79.svg](../../assets/costumes/0f8bf1d675102e9a0a5d0ccc7f9eca79.svg) |
| 27 | anim???11 | `svg` | `(77.97, 157.72)` | [d1588d6ba97c41a278df2ce26a973e83.svg](../../assets/costumes/d1588d6ba97c41a278df2ce26a973e83.svg) |
| 28 | anim???10 | `svg` | `(79.1, 151.7)` | [b087e8e87b5c61e845f567d0e3e2ed0f.svg](../../assets/costumes/b087e8e87b5c61e845f567d0e3e2ed0f.svg) |
| 29 | anim???12 | `svg` | `(78.86, 152.56)` | [915c4a74e00e678094b1b706966e140f.svg](../../assets/costumes/915c4a74e00e678094b1b706966e140f.svg) |

## Sounds (6)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | tromp new1 | `wav` | 4.82 | 44100 | [a61d4acb6949d64706ec7246eefc7e96.wav](../../assets/sounds/a61d4acb6949d64706ec7246eefc7e96.wav) |
| 2 | tromp new2 | `wav` | 4.82 | 44100 | [d10ff60c2885d6eb682e8ad375a08612.wav](../../assets/sounds/d10ff60c2885d6eb682e8ad375a08612.wav) |
| 3 | horns1 | `wav` | 12.04 | 44100 | [d4559705743f97dfb16350a2e199ac41.wav](../../assets/sounds/d4559705743f97dfb16350a2e199ac41.wav) |
| 4 | horns2 | `wav` | 11.96 | 44100 | [9898ece4ca9a389e15dab39b981757ce.wav](../../assets/sounds/9898ece4ca9a389e15dab39b981757ce.wav) |
| 5 | tromp1 old | `wav` | 4.98 | 44100 | [11c71cb1a330eb37ef0e620f5fbad195.wav](../../assets/sounds/11c71cb1a330eb37ef0e620f5fbad195.wav) |
| 6 | tromp2 old | `wav` | 4.98 | 44100 | [0217bdff028fdb9a21b92a172f36fbe8.wav](../../assets/sounds/0217bdff028fdb9a21b92a172f36fbe8.wav) |

## Stage monitors tied to this target's variables/lists (1)

| Mode | Label | Visible | Position (x, y) | Initial displayed value |
|---|---|---|---|---|
| default | Place taken | False | `(5, 5)` | `0` |

## Original Scratch comments

- Total comments in this target: **1**
- Attached notes preserved inline in `.scr` scripts: **1**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **312**
- Accounted for: **312** (`0` unaccounted)
- Rendered in code/reporters/menus: **305**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
