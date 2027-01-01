# Yellow (Simon)

**Type:** Sprite · **Target index in `project.json`:** 14 · **Blocks:** 260 · **Scripts / stacks:** 16 · **Custom block definitions:** 7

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
| `layerOrder` | `23` |
| `currentCostume` | `0` |
| `visible` | `false` |
| `x` | `65` |
| `y` | `-205.7615922677361` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `5USD7soqHMuQ`MtKSVM%` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"5"` | `ctjyyBb0ne6Quc}unU;U` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"0"` | `urnjv9WMmtdn:eJ8Aw+c` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (7)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `3Sa)t[%VqZL2q,A^MXVA` | `function` | — | yes | [open](scripts/003_define_function.scr) |
| `7]D[Hep5#a:6Kv3qrasO` | `Switch Costume (cos)` | cos | yes | [open](scripts/006_define_Switch_Costume_arg.scr) |
| `~1te0]D!jRP^e^O)y9D_` | `Stuff (loop)` | loop | yes | [open](scripts/007_define_Stuff_arg.scr) |
| `o3` | `play loop (loop)` | loop | no | [open](scripts/009_define_play_loop_arg.scr) |
| `GICQ].4XOoKw[*@#sI~2` | `loop stuff (loop)` | loop | no | [open](scripts/010_define_loop_stuff_arg.scr) |
| `])[6mgf#~[QDK*|!b2B$` | `erherityioreotofwe (delay)` | delay | no | [open](scripts/013_define_erherityioreotofwe_arg.scr) |
| `o%` | `go down` | — | no | [open](scripts/016_define_go_down.scr) |

## Scripts and top-level stacks (16)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | broadcast hat | when I receive Kill someone | 3 | 4 | `(295, 35)` | [`001_when_I_receive_Kill_someone.scr`](scripts/001_when_I_receive_Kill_someone.scr) |
| 002 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(44, 44)` | [`002_when_I_receive_Phase_2.scr`](scripts/002_when_I_receive_Phase_2.scr) |
| 003 | custom block definition | define function | 3 | 4 | `(613, 62)` | [`003_define_function.scr`](scripts/003_define_function.scr) |
| 004 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`004_when_green_flag_clicked.scr`](scripts/004_when_green_flag_clicked.scr) |
| 005 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 240)` | [`005_when_I_receive_Start_Polo.scr`](scripts/005_when_I_receive_Start_Polo.scr) |
| 006 | custom block definition | define Switch Costume %s | 9 | 15 | `(1740, 249)` | [`006_define_Switch_Costume_arg.scr`](scripts/006_define_Switch_Costume_arg.scr) |
| 007 | custom block definition | define Stuff %s | 8 | 11 | `(1074, 376)` | [`007_define_Stuff_arg.scr`](scripts/007_define_Stuff_arg.scr) |
| 008 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1378, 1001)` | [`008_when_I_receive_Start_Polo.scr`](scripts/008_when_I_receive_Start_Polo.scr) |
| 009 | custom block definition | define play loop %s | 65 | 75 | `(567, 1014)` | [`009_define_play_loop_arg.scr`](scripts/009_define_play_loop_arg.scr) |
| 010 | custom block definition | define loop stuff %s | 7 | 13 | `(-563, 1098)` | [`010_define_loop_stuff_arg.scr`](scripts/010_define_loop_stuff_arg.scr) |
| 011 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(-34, 1334)` | [`011_when_I_receive_Loop_1.scr`](scripts/011_when_I_receive_Loop_1.scr) |
| 012 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(202, 1335)` | [`012_when_I_receive_Loop_2.scr`](scripts/012_when_I_receive_Loop_2.scr) |
| 013 | custom block definition | define erherityioreotofwe %s | 20 | 29 | `(1003, 1549)` | [`013_define_erherityioreotofwe_arg.scr`](scripts/013_define_erherityioreotofwe_arg.scr) |
| 014 | click hat | when this sprite clicked | 2 | 2 | `(41, 1559)` | [`014_when_this_sprite_clicked.scr`](scripts/014_when_this_sprite_clicked.scr) |
| 015 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`015_when_I_receive_Restart.scr`](scripts/015_when_I_receive_Restart.scr) |
| 016 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`016_define_go_down.scr`](scripts/016_define_go_down.scr) |

## Costumes (11)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(94.29, 142.36)` | [543119325edb49e5294dd252d196b479.svg](../../assets/costumes/543119325edb49e5294dd252d196b479.svg) |
| 2 | idle2 | `svg` | `(91.42, 142.02)` | [8c42261018dd75b744c8aaee4fb14aef.svg](../../assets/costumes/8c42261018dd75b744c8aaee4fb14aef.svg) |
| 3 | anim | `svg` | `(94.29, 139.36)` | [b9bcc18cb723e4ad40970c1555bdfa9e.svg](../../assets/costumes/b9bcc18cb723e4ad40970c1555bdfa9e.svg) |
| 4 | anim2 | `svg` | `(94.29, 142.36)` | [24ee553af60b7cdf5e9df7ff52a97712.svg](../../assets/costumes/24ee553af60b7cdf5e9df7ff52a97712.svg) |
| 5 | anim3 | `svg` | `(94.29, 145.36)` | [8c8d599b5c24e7ca6e59961afea99a97.svg](../../assets/costumes/8c8d599b5c24e7ca6e59961afea99a97.svg) |
| 6 | anim4 | `svg` | `(94.29, 141.36)` | [6ee8d9d2af684aab7278f8d5f518e08c.svg](../../assets/costumes/6ee8d9d2af684aab7278f8d5f518e08c.svg) |
| 7 | anim5 | `svg` | `(94.29, 137.36)` | [199a02b3cae70cfa3bec3fb95395c76d.svg](../../assets/costumes/199a02b3cae70cfa3bec3fb95395c76d.svg) |
| 8 | anim??? | `svg` | `(89.42, 168.27)` | [fce797298111f143fa9144c7f20c5f99.svg](../../assets/costumes/fce797298111f143fa9144c7f20c5f99.svg) |
| 9 | anim???2 | `svg` | `(72.64, 133.61)` | [8f65ab6b31f90df8b168e73d89d7b866.svg](../../assets/costumes/8f65ab6b31f90df8b168e73d89d7b866.svg) |
| 10 | anim???3 | `svg` | `(109.63, 140.68)` | [cc90653c7cfc2270d5ad59fbfc75b8b2.svg](../../assets/costumes/cc90653c7cfc2270d5ad59fbfc75b8b2.svg) |
| 11 | anim???4 | `svg` | `(61.59, 138.16)` | [2b3f173449b5d1646d6eb17856e10721.svg](../../assets/costumes/2b3f173449b5d1646d6eb17856e10721.svg) |

## Sounds (6)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | square1 | `wav` | 4.82 | 44100 | [5a09fb11b6441a49fc732a93b3b86b00.wav](../../assets/sounds/5a09fb11b6441a49fc732a93b3b86b00.wav) |
| 2 | square2 | `wav` | 4.82 | 44100 | [cd2290c8ad545070517a54f007060c68.wav](../../assets/sounds/cd2290c8ad545070517a54f007060c68.wav) |
| 3 | square new1 | `wav` | 6.87 | 44100 | [6f69ede8c2c180e12261d088adf4b8b2.wav](../../assets/sounds/6f69ede8c2c180e12261d088adf4b8b2.wav) |
| 4 | square new2 | `wav` | 6.87 | 44100 | [57f635c1d4fa2890299d33a8693f6629.wav](../../assets/sounds/57f635c1d4fa2890299d33a8693f6629.wav) |
| 5 | square old | `wav` | 6.87 | 44100 | [47b17dfa93445ecd1184cdfab4c0e09a.wav](../../assets/sounds/47b17dfa93445ecd1184cdfab4c0e09a.wav) |
| 6 | square old2 | `wav` | 6.87 | 44100 | [65b35bccccee72ec1afbcb69269e9d46.wav](../../assets/sounds/65b35bccccee72ec1afbcb69269e9d46.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **260**
- Accounted for: **260** (`0` unaccounted)
- Rendered in code/reporters/menus: **252**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **8**
