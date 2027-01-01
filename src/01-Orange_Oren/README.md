# Orange (Oren)

**Type:** Sprite · **Target index in `project.json`:** 1 · **Blocks:** 243 · **Scripts / stacks:** 21 · **Custom block definitions:** 10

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
| `layerOrder` | `9` |
| `currentCostume` | `5` |
| `visible` | `true` |
| `x` | `-195` |
| `y` | `8.616435697997826` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics` `` | `Graphics` | sprite-local | `-40` | `UIKcIGt8|n=H,]eka@lo` |
| `` `Polo Im On RN` `` | `Polo Im On RN` | sprite-local | `"1"` | `jow+X5YboB.E3NYpTw[U` |
| `` `MuteEnable` `` | `MuteEnable` | sprite-local | `"1"` | `is1H06DQmSTWuR*{2Zr3` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (10)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `BgJ(`-mHOc%I,oNdx;N{` | `Stuff (loop)` | loop | yes | [open](scripts/003_define_Stuff_arg.scr) |
| `gp1``*P=7QYxPDIN)j[p` | `boom (length)` | length | no | [open](scripts/005_define_boom_arg.scr) |
| `l4` | `play loop (loop)` | loop | no | [open](scripts/006_define_play_loop_arg.scr) |
| `!?J~EC~=HK78z8{y66hs` | `loop stuff (loop)` | loop | no | [open](scripts/008_define_loop_stuff_arg.scr) |
| `j+:nJL,+17=2!wde^#{n` | `same` | — | no | [open](scripts/010_define_same.scr) |
| `c.`gI|#nN)_Xww0qQ+e$` | `delay kick` | — | no | [open](scripts/012_define_delay_kick.scr) |
| `O[uAv.tV,}s^C0*yxwl6` | `same2` | — | no | [open](scripts/013_define_same2.scr) |
| `)H8|67[Z+PoXyu+X$5vP` | `Switch Costume (cos)` | cos | yes | [open](scripts/014_define_Switch_Costume_arg.scr) |
| `l%` | `go down` | — | no | [open](scripts/020_define_go_down.scr) |
| `@rWI9p9[|R~T)Nwt/|jX` | `function` | — | yes | [open](scripts/021_define_function.scr) |

## Scripts and top-level stacks (21)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | broadcast hat | when I receive Start Polo | 26 | 36 | `(2196, -316)` | [`001_when_I_receive_Start_Polo.scr`](scripts/001_when_I_receive_Start_Polo.scr) |
| 002 | broadcast hat | when I receive Start Polo | 18 | 23 | `(171, -241)` | [`002_when_I_receive_Start_Polo.scr`](scripts/002_when_I_receive_Start_Polo.scr) |
| 003 | custom block definition | define Stuff %s | 9 | 11 | `(1575, -168)` | [`003_define_Stuff_arg.scr`](scripts/003_define_Stuff_arg.scr) |
| 004 | green-flag hat | when green flag clicked | 2 | 2 | `(-54, 46)` | [`004_when_green_flag_clicked.scr`](scripts/004_when_green_flag_clicked.scr) |
| 005 | custom block definition | define boom %s | 15 | 18 | `(1217, 138)` | [`005_define_boom_arg.scr`](scripts/005_define_boom_arg.scr) |
| 006 | custom block definition | define play loop %s | 12 | 20 | `(682, 200)` | [`006_define_play_loop_arg.scr`](scripts/006_define_play_loop_arg.scr) |
| 007 | top-level stack (no event hat) | stack procedures_call | 16 | 3 | `(1602, 417)` | [`007_stack_procedures_call.scr`](scripts/007_stack_procedures_call.scr) |
| 008 | custom block definition | define loop stuff %s | 7 | 13 | `(-592, 816)` | [`008_define_loop_stuff_arg.scr`](scripts/008_define_loop_stuff_arg.scr) |
| 009 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(74, 830)` | [`009_when_I_receive_Loop_1.scr`](scripts/009_when_I_receive_Loop_1.scr) |
| 010 | custom block definition | define same | 25 | 26 | `(1266, 1030)` | [`010_define_same.scr`](scripts/010_define_same.scr) |
| 011 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(52, 1047)` | [`011_when_I_receive_Loop_2.scr`](scripts/011_when_I_receive_Loop_2.scr) |
| 012 | custom block definition | define delay kick | 10 | 11 | `(923, 1065)` | [`012_define_delay_kick.scr`](scripts/012_define_delay_kick.scr) |
| 013 | custom block definition | define same2 | 6 | 7 | `(567, 1072)` | [`013_define_same2.scr`](scripts/013_define_same2.scr) |
| 014 | custom block definition | define Switch Costume %s | 10 | 15 | `(1733, 1174)` | [`014_define_Switch_Costume_arg.scr`](scripts/014_define_Switch_Costume_arg.scr) |
| 015 | broadcast hat | when I receive Kill someone | 3 | 4 | `(2367, 1287)` | [`015_when_I_receive_Kill_someone.scr`](scripts/015_when_I_receive_Kill_someone.scr) |
| 016 | click hat | when this sprite clicked | 2 | 2 | `(8, 1478)` | [`016_when_this_sprite_clicked.scr`](scripts/016_when_this_sprite_clicked.scr) |
| 017 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-308, 1757)` | [`017_when_I_receive_Phase_2.scr`](scripts/017_when_I_receive_Phase_2.scr) |
| 018 | broadcast hat | when I receive Restart | 3 | 5 | `(96, 1774)` | [`018_when_I_receive_Restart.scr`](scripts/018_when_I_receive_Restart.scr) |
| 019 | green-flag hat | when green flag clicked | 3 | 2 | `(1746, 1977)` | [`019_when_green_flag_clicked.scr`](scripts/019_when_green_flag_clicked.scr) |
| 020 | custom block definition | define go down | 16 | 24 | `(48, 2009)` | [`020_define_go_down.scr`](scripts/020_define_go_down.scr) |
| 021 | custom block definition | define function | 4 | 4 | `(525, 2386)` | [`021_define_function.scr`](scripts/021_define_function.scr) |

## Costumes (12)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(92.94, 135.23)` | [5f188f291a010091bd38162b7642e9f4.svg](../../assets/costumes/5f188f291a010091bd38162b7642e9f4.svg) |
| 2 | idle2 | `svg` | `(103, 166.5)` | [59fa7b8e5c0027b9462a2b70c57e5b90.svg](../../assets/costumes/59fa7b8e5c0027b9462a2b70c57e5b90.svg) |
| 3 | anim | `svg` | `(92.94, 137.23)` | [7b6ec8b2454b1aa6133d54579c44c54c.svg](../../assets/costumes/7b6ec8b2454b1aa6133d54579c44c54c.svg) |
| 4 | anim2 | `svg` | `(92.94, 138.23)` | [4bcb1beebb183ea2011fa08140e87636.svg](../../assets/costumes/4bcb1beebb183ea2011fa08140e87636.svg) |
| 5 | anim3 | `svg` | `(92.94, 133.61)` | [394b63197c3fe5b4954e7aa4e5d30c27.svg](../../assets/costumes/394b63197c3fe5b4954e7aa4e5d30c27.svg) |
| 6 | anim4 | `svg` | `(92.94, 133.61)` | [7392d7c090c806099c9140aaaaf89f5b.svg](../../assets/costumes/7392d7c090c806099c9140aaaaf89f5b.svg) |
| 7 | anim5 | `svg` | `(92.94, 134.23)` | [ce31253e12891ffaf177ed789c93f55b.svg](../../assets/costumes/ce31253e12891ffaf177ed789c93f55b.svg) |
| 8 | anim6 | `svg` | `(92.94, 135.23)` | [f46ec2e9eb122836aa733b7c4f989540.svg](../../assets/costumes/f46ec2e9eb122836aa733b7c4f989540.svg) |
| 9 | anim??? | `svg` | `(103, 166.5)` | [7129bb76569c49aaa2029f0b178a7c3a.svg](../../assets/costumes/7129bb76569c49aaa2029f0b178a7c3a.svg) |
| 10 | anim???2 | `svg` | `(103, 166.5)` | [445e6bc3b3724ec8d16ce08faaf380dc.svg](../../assets/costumes/445e6bc3b3724ec8d16ce08faaf380dc.svg) |
| 11 | anim???3 | `svg` | `(103, 166.5)` | [f21f1f3e3d68538438d17cdaaba25589.svg](../../assets/costumes/f21f1f3e3d68538438d17cdaaba25589.svg) |
| 12 | anim???4 | `svg` | `(103, 166.5)` | [f214304407e8b76f7d5eb35bb3e45397.svg](../../assets/costumes/f214304407e8b76f7d5eb35bb3e45397.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | kick | `wav` | 4.97 | 44100 | [2ff9e556ae0b3cb4f9e4750dbe9b17d4.wav](../../assets/sounds/2ff9e556ae0b3cb4f9e4750dbe9b17d4.wav) |
| 2 | kick2 | `wav` | 4.97 | 44100 | [2ff9e556ae0b3cb4f9e4750dbe9b17d4.wav](../../assets/sounds/2ff9e556ae0b3cb4f9e4750dbe9b17d4.wav) |
| 3 | kick3 | `wav` | 9.25 | 44100 | [010667e9c7c5d755a22e2e04508088ed.wav](../../assets/sounds/010667e9c7c5d755a22e2e04508088ed.wav) |
| 4 | kick4 | `wav` | 9.25 | 44100 | [010667e9c7c5d755a22e2e04508088ed.wav](../../assets/sounds/010667e9c7c5d755a22e2e04508088ed.wav) |

## Stage monitors tied to this target's variables/lists (3)

| Mode | Label | Visible | Position (x, y) | Initial displayed value |
|---|---|---|---|---|
| default | Graphics | False | `(5, 33)` | `-40` |
| default | Polo Im On RN | False | `(5, 5)` | `0` |
| default | MuteEnable | False | `(5, 5)` | `0` |

## Original Scratch comments

- Total comments in this target: **10**
- Attached notes preserved inline in `.scr` scripts: **8**
- Unattached workspace notes: **2**

### Unattached workspace notes

**Note `Xh` at (613, -102):**

> In this and identical sprites you need to add design, animation and sound for first and second loops.

**Note `;.c)]8u8W@Y-`dc#/[*]` at (980, -101):**

> To change the tempo (BPM) of the project, go to the stage tab and change the value of BPM.

## Block accounting

- Block IDs in original target: **243**
- Accounted for: **243** (`0` unaccounted)
- Rendered in code/reporters/menus: **235**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **8**
