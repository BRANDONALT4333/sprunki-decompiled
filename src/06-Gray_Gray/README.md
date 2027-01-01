# Gray (Gray)

**Type:** Sprite · **Target index in `project.json`:** 6 · **Blocks:** 245 · **Scripts / stacks:** 16 · **Custom block definitions:** 7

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
| `layerOrder` | `12` |
| `currentCostume` | `3` |
| `visible` | `true` |
| `x` | `0` |
| `y` | `3.8254257483095095` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `7hF`}IC.w%fuy`rW7E5Y` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"4"` | `3iC}*l:)ZbtH{v#-ST5j` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"1"` | `UlS:bTYTnKXwm}1vv8qQ` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (7)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `tS0=c7ogA*dQIV[aXR{1` | `Switch Costume (cos)` | cos | yes | [open](scripts/001_define_Switch_Costume_arg.scr) |
| `S9/ZlFcKewkDYb;wRBX8` | `function` | — | yes | [open](scripts/002_define_function.scr) |
| `23A!G4mm{z(O%.-(7(hi` | `Stuff (loop)` | loop | yes | [open](scripts/003_define_Stuff_arg.scr) |
| `.w~O??F1]IEFrFydRmzR` | `me when same note` | — | no | [open](scripts/008_define_me_when_same_note.scr) |
| `m+` | `play loop (loop)` | loop | no | [open](scripts/009_define_play_loop_arg.scr) |
| `A.XGE8ri`?a/FW!VN^[c` | `loop stuff (loop)` | loop | no | [open](scripts/011_define_loop_stuff_arg.scr) |
| `m@` | `go down` | — | no | [open](scripts/016_define_go_down.scr) |

## Scripts and top-level stacks (16)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Switch Costume %s | 8 | 13 | `(807, -317)` | [`001_define_Switch_Costume_arg.scr`](scripts/001_define_Switch_Costume_arg.scr) |
| 002 | custom block definition | define function | 3 | 4 | `(-68, -127)` | [`002_define_function.scr`](scripts/002_define_function.scr) |
| 003 | custom block definition | define Stuff %s | 8 | 11 | `(1505, -78)` | [`003_define_Stuff_arg.scr`](scripts/003_define_Stuff_arg.scr) |
| 004 | broadcast hat | when I receive Kill someone | 3 | 4 | `(44, 44)` | [`004_when_I_receive_Kill_someone.scr`](scripts/004_when_I_receive_Kill_someone.scr) |
| 005 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(44, 44)` | [`005_when_I_receive_Phase_2.scr`](scripts/005_when_I_receive_Phase_2.scr) |
| 006 | green-flag hat | when green flag clicked | 2 | 2 | `(48, 64)` | [`006_when_green_flag_clicked.scr`](scripts/006_when_green_flag_clicked.scr) |
| 007 | broadcast hat | when I receive Start Polo | 18 | 23 | `(48, 240)` | [`007_when_I_receive_Start_Polo.scr`](scripts/007_when_I_receive_Start_Polo.scr) |
| 008 | custom block definition | define me when same note | 18 | 19 | `(1082, 316)` | [`008_define_me_when_same_note.scr`](scripts/008_define_me_when_same_note.scr) |
| 009 | custom block definition | define play loop %s | 63 | 73 | `(688, 338)` | [`009_define_play_loop_arg.scr`](scripts/009_define_play_loop_arg.scr) |
| 010 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1609, 861)` | [`010_when_I_receive_Start_Polo.scr`](scripts/010_when_I_receive_Start_Polo.scr) |
| 011 | custom block definition | define loop stuff %s | 7 | 13 | `(-578, 1121)` | [`011_define_loop_stuff_arg.scr`](scripts/011_define_loop_stuff_arg.scr) |
| 012 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(182, 1320)` | [`012_when_I_receive_Loop_2.scr`](scripts/012_when_I_receive_Loop_2.scr) |
| 013 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(-85, 1325)` | [`013_when_I_receive_Loop_1.scr`](scripts/013_when_I_receive_Loop_1.scr) |
| 014 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`014_when_this_sprite_clicked.scr`](scripts/014_when_this_sprite_clicked.scr) |
| 015 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`015_when_I_receive_Restart.scr`](scripts/015_when_I_receive_Restart.scr) |
| 016 | custom block definition | define go down | 16 | 24 | `(48, 2024)` | [`016_define_go_down.scr`](scripts/016_define_go_down.scr) |

## Costumes (21)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(85.83, 133.61)` | [2b0d707dc5b6ea94ca34186218819915.svg](../../assets/costumes/2b0d707dc5b6ea94ca34186218819915.svg) |
| 2 | idle2 | `svg` | `(97.68, 133.61)` | [752ddb8b3986c55b8cfa8ff7e82d2c70.svg](../../assets/costumes/752ddb8b3986c55b8cfa8ff7e82d2c70.svg) |
| 3 | anim | `svg` | `(86.33, 133.81)` | [59eede4230ab01c5288e98a495703b94.svg](../../assets/costumes/59eede4230ab01c5288e98a495703b94.svg) |
| 4 | anim2 | `svg` | `(85.33, 133.81)` | [7b9e756d2390d80af8aea3b244ecbae9.svg](../../assets/costumes/7b9e756d2390d80af8aea3b244ecbae9.svg) |
| 5 | anim3 | `svg` | `(66.83, 133.81)` | [a674c20baa8bb65d46488bf3a84e3c37.svg](../../assets/costumes/a674c20baa8bb65d46488bf3a84e3c37.svg) |
| 6 | anim4 | `svg` | `(66.83, 133.81)` | [57a24fbd9ee00fd3731779d2c5173251.svg](../../assets/costumes/57a24fbd9ee00fd3731779d2c5173251.svg) |
| 7 | anim5 | `svg` | `(66.83, 133.81)` | [3bf9d6f64caf91d384e7e0cd8c234bc1.svg](../../assets/costumes/3bf9d6f64caf91d384e7e0cd8c234bc1.svg) |
| 8 | anim6 | `svg` | `(68.33, 133.81)` | [9e9584f86f881a3d7e72f53ce7dbd1e8.svg](../../assets/costumes/9e9584f86f881a3d7e72f53ce7dbd1e8.svg) |
| 9 | anim7 | `svg` | `(65.33, 133.81)` | [becac4f2710b8ccfb70f462d651dbd32.svg](../../assets/costumes/becac4f2710b8ccfb70f462d651dbd32.svg) |
| 10 | anim8 | `svg` | `(67.83, 133.81)` | [621c3795f5d151fad36e187924698527.svg](../../assets/costumes/621c3795f5d151fad36e187924698527.svg) |
| 11 | anim9 | `svg` | `(65.83, 133.81)` | [886f2379e69f33b29900d3a86d207ab0.svg](../../assets/costumes/886f2379e69f33b29900d3a86d207ab0.svg) |
| 12 | anim10 | `svg` | `(86.83, 133.65)` | [ba07e86822ad36c2d7235ce4879ef373.svg](../../assets/costumes/ba07e86822ad36c2d7235ce4879ef373.svg) |
| 13 | anim11 | `svg` | `(84.83, 133.65)` | [0c693f1924511dacc26e71007e40d4a2.svg](../../assets/costumes/0c693f1924511dacc26e71007e40d4a2.svg) |
| 14 | anim??? | `svg` | `(98.01, 133.61)` | [ad63e4009cbc362cba82b49d1079ad62.svg](../../assets/costumes/ad63e4009cbc362cba82b49d1079ad62.svg) |
| 15 | anim???2 | `svg` | `(97.34, 133.61)` | [5744408fc830f15ba9cef82bb4cbcaf1.svg](../../assets/costumes/5744408fc830f15ba9cef82bb4cbcaf1.svg) |
| 16 | anim???3 | `svg` | `(98.18, 133.61)` | [43ae651d1b91a272da095595c51f677d.svg](../../assets/costumes/43ae651d1b91a272da095595c51f677d.svg) |
| 17 | anim???4 | `svg` | `(97.18, 133.61)` | [088c276a81910d3ed9b86ecd91c6d0e7.svg](../../assets/costumes/088c276a81910d3ed9b86ecd91c6d0e7.svg) |
| 18 | anim???5 | `svg` | `(98.68, 133.61)` | [7e0d06d8168f72bb6a155c67cd56e700.svg](../../assets/costumes/7e0d06d8168f72bb6a155c67cd56e700.svg) |
| 19 | anim???6 | `svg` | `(96.68, 133.61)` | [243f75b37dd2c5c087ec359f24673ad5.svg](../../assets/costumes/243f75b37dd2c5c087ec359f24673ad5.svg) |
| 20 | anim???7 | `svg` | `(98.18, 133.61)` | [f5c63bb00c9e112c183f348053560813.svg](../../assets/costumes/f5c63bb00c9e112c183f348053560813.svg) |
| 21 | anim???8 | `svg` | `(97.18, 133.61)` | [daabd3f2bb4822ad45e63afaaf966a47.svg](../../assets/costumes/daabd3f2bb4822ad45e63afaaf966a47.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | bass1 | `wav` | 4.82 | 44100 | [ac76a6a92f290e7fac145dd9cf8c2b32.wav](../../assets/sounds/ac76a6a92f290e7fac145dd9cf8c2b32.wav) |
| 2 | bass2 | `wav` | 4.82 | 44100 | [c2923c409173fa2ca34dc532a894f9f7.wav](../../assets/sounds/c2923c409173fa2ca34dc532a894f9f7.wav) |
| 3 | bass3 | `wav` | 7.18 | 44100 | [7ad41cc2db9d0d788120792fd804a8ba.wav](../../assets/sounds/7ad41cc2db9d0d788120792fd804a8ba.wav) |
| 4 | bass4 | `wav` | 7.50 | 44100 | [2644a35847318d88e0cc230566e53a40.wav](../../assets/sounds/2644a35847318d88e0cc230566e53a40.wav) |

## Original Scratch comments

- Total comments in this target: **0**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **0**

## Block accounting

- Block IDs in original target: **245**
- Accounted for: **245** (`0` unaccounted)
- Rendered in code/reporters/menus: **238**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
