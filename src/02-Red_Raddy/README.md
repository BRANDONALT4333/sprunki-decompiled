# Red (Raddy)

**Type:** Sprite · **Target index in `project.json`:** 2 · **Blocks:** 219 · **Scripts / stacks:** 18 · **Custom block definitions:** 9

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
| `layerOrder` | `10` |
| `currentCostume` | `0` |
| `visible` | `true` |
| `x` | `-130` |
| `y` | `-0.8627338227404628` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (9)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Graphics`[id:db3Kn12G] `` | `Graphics` | sprite-local | `-40` | `~db3K%n12^[Gz`vRu3|w` |
| `` `Polo Im On RN`[id:XsmRz6zE] `` | `Polo Im On RN` | sprite-local | `"2"` | ``Xsm{Rz6z,?ETGc^+F`}` |
| `` `MuteEnable`[id:85kIRnHZ] `` | `MuteEnable` | sprite-local | `"1"` | `8_5~kIRnHZGgRnC1AyAe` |
| `` `Graphics`[id:wOF3kiLF] `` | `Graphics` | sprite-local | `0` | `wO|F3|#kiLF}*!9XwTBS` |
| `` `Polo Im On RN`[id:ygT1HrYK] `` | `Polo Im On RN` | sprite-local | `0` | `}ygT1=Hr(YK,2q~D:Dp1` |
| `` `MuteEnable`[id:kfNIzUbP] `` | `MuteEnable` | sprite-local | `0` | `kfNIz-UbP[f(Yrfg!*o%` |
| `` `Graphics`[id:UIKcIGt8] `` | `Graphics` | sprite-local | `0` | `UIKcIGt8|n=H,]eka@lo` |
| `` `Polo Im On RN`[id:jowX5Ybo] `` | `Polo Im On RN` | sprite-local | `0` | `jow+X5YboB.E3NYpTw[U` |
| `` `MuteEnable`[id:is1H06DQ] `` | `MuteEnable` | sprite-local | `0` | `is1H06DQmSTWuR*{2Zr3` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (9)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `(e4~zjaCSxi(8|k`zYBP` | `Switch Costume (cos)` | cos | yes | [open](scripts/001_define_Switch_Costume_arg.scr) |
| `T6qFFaNa-5}|i@PV5+!(` | `Stuff (loop)` | loop | yes | [open](scripts/002_define_Stuff_arg.scr) |
| `Vv`Oa1HednO9}@@oB|e|` | `same` | — | no | [open](scripts/007_define_same.scr) |
| `l=` | `play loop (loop)` | loop | no | [open](scripts/008_define_play_loop_arg.scr) |
| `Lzguhg^k)8*Oa;pj1T2n` | `pssh` | — | no | [open](scripts/009_define_pssh.scr) |
| `|K*G#dYesI1b/PHLF=k,` | `loop stuff (loop)` | loop | no | [open](scripts/011_define_loop_stuff_arg.scr) |
| `(DiC#yMb93a%vLawY0y8` | `same again` | — | no | [open](scripts/012_define_same_again.scr) |
| `l|` | `go down` | — | no | [open](scripts/017_define_go_down.scr) |
| `,P2co4PSK}M]46L{Mp?`` | `function` | — | yes | [open](scripts/018_define_function.scr) |

## Scripts and top-level stacks (18)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | custom block definition | define Switch Costume %s | 9 | 15 | `(340, -490)` | [`001_define_Switch_Costume_arg.scr`](scripts/001_define_Switch_Costume_arg.scr) |
| 002 | custom block definition | define Stuff %s | 8 | 11 | `(1044, -443)` | [`002_define_Stuff_arg.scr`](scripts/002_define_Stuff_arg.scr) |
| 003 | broadcast hat | when I receive Kill someone | 3 | 4 | `(-331, -370)` | [`003_when_I_receive_Kill_someone.scr`](scripts/003_when_I_receive_Kill_someone.scr) |
| 004 | broadcast hat | when I receive Phase 2 | 3 | 5 | `(-328, -127)` | [`004_when_I_receive_Phase_2.scr`](scripts/004_when_I_receive_Phase_2.scr) |
| 005 | green-flag hat | when green flag clicked | 2 | 2 | `(-248, 103)` | [`005_when_green_flag_clicked.scr`](scripts/005_when_green_flag_clicked.scr) |
| 006 | broadcast hat | when I receive Start Polo | 18 | 23 | `(133, 179)` | [`006_when_I_receive_Start_Polo.scr`](scripts/006_when_I_receive_Start_Polo.scr) |
| 007 | custom block definition | define same | 12 | 13 | `(1090, 373)` | [`007_define_same.scr`](scripts/007_define_same.scr) |
| 008 | custom block definition | define play loop %s | 10 | 20 | `(626, 385)` | [`008_define_play_loop_arg.scr`](scripts/008_define_play_loop_arg.scr) |
| 009 | custom block definition | define pssh | 10 | 11 | `(1403, 389)` | [`009_define_pssh.scr`](scripts/009_define_pssh.scr) |
| 010 | broadcast hat | when I receive Start Polo | 25 | 36 | `(1953, 576)` | [`010_when_I_receive_Start_Polo.scr`](scripts/010_when_I_receive_Start_Polo.scr) |
| 011 | custom block definition | define loop stuff %s | 7 | 13 | `(-529, 1075)` | [`011_define_loop_stuff_arg.scr`](scripts/011_define_loop_stuff_arg.scr) |
| 012 | custom block definition | define same again | 16 | 17 | `(1197, 1091)` | [`012_define_same_again.scr`](scripts/012_define_same_again.scr) |
| 013 | broadcast hat | when I receive Loop 1 | 2 | 2 | `(-44, 1304)` | [`013_when_I_receive_Loop_1.scr`](scripts/013_when_I_receive_Loop_1.scr) |
| 014 | broadcast hat | when I receive Loop 2 | 2 | 2 | `(227, 1310)` | [`014_when_I_receive_Loop_2.scr`](scripts/014_when_I_receive_Loop_2.scr) |
| 015 | click hat | when this sprite clicked | 2 | 2 | `(48, 1592)` | [`015_when_this_sprite_clicked.scr`](scripts/015_when_this_sprite_clicked.scr) |
| 016 | broadcast hat | when I receive Restart | 3 | 5 | `(48, 1768)` | [`016_when_I_receive_Restart.scr`](scripts/016_when_I_receive_Restart.scr) |
| 017 | custom block definition | define go down | 19 | 27 | `(48, 2024)` | [`017_define_go_down.scr`](scripts/017_define_go_down.scr) |
| 018 | custom block definition | define function | 3 | 4 | `(624, 2250)` | [`018_define_function.scr`](scripts/018_define_function.scr) |

## Costumes (11)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | idle | `svg` | `(87.22, 132.41)` | [d7dc847b001632e8bdf1a390145f10ac.svg](../../assets/costumes/d7dc847b001632e8bdf1a390145f10ac.svg) |
| 2 | idle2 | `svg` | `(84.84, 240.58)` | [217147c1bdbfca856acbcbbeaab0436d.svg](../../assets/costumes/217147c1bdbfca856acbcbbeaab0436d.svg) |
| 3 | anim | `svg` | `(87.22, 132.41)` | [7a79a7bb6be5c36ba78dc5ea3e4076ee.svg](../../assets/costumes/7a79a7bb6be5c36ba78dc5ea3e4076ee.svg) |
| 4 | anim2 | `svg` | `(87.22, 132.41)` | [82f9ed328ac6adedbe0c71a05fe86ce1.svg](../../assets/costumes/82f9ed328ac6adedbe0c71a05fe86ce1.svg) |
| 5 | anim3 | `svg` | `(87.22, 132.41)` | [90825947579f9483a56b643ab2808742.svg](../../assets/costumes/90825947579f9483a56b643ab2808742.svg) |
| 6 | anim4 | `svg` | `(87.22, 132.41)` | [f496aca64564c8b04d91b2d492b7f1c5.svg](../../assets/costumes/f496aca64564c8b04d91b2d492b7f1c5.svg) |
| 7 | anim??? | `svg` | `(83.84, 240.58)` | [0e2fd1cfbb2945a3843a1733565a4b1f.svg](../../assets/costumes/0e2fd1cfbb2945a3843a1733565a4b1f.svg) |
| 8 | anim???2 | `svg` | `(89.84, 240.58)` | [e06f929f494171aa6ba90bcf7986dca4.svg](../../assets/costumes/e06f929f494171aa6ba90bcf7986dca4.svg) |
| 9 | anim???3 | `svg` | `(87.84, 240.58)` | [77b7ca46d5b9d15e73354a66e60bda3b.svg](../../assets/costumes/77b7ca46d5b9d15e73354a66e60bda3b.svg) |
| 10 | anim???4 | `svg` | `(86.84, 240.58)` | [0d353a99139a9cccbe6d97973483242c.svg](../../assets/costumes/0d353a99139a9cccbe6d97973483242c.svg) |
| 11 | anim???5 | `svg` | `(85.84, 240.58)` | [21dba1fb96be6f9de4b4456101954282.svg](../../assets/costumes/21dba1fb96be6f9de4b4456101954282.svg) |

## Sounds (4)

| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |
|---:|---|---|---:|---:|---|
| 1 | snare | `wav` | 5.18 | 44100 | [ae111f7b2abb4ffe113d49e85cadcf7c.wav](../../assets/sounds/ae111f7b2abb4ffe113d49e85cadcf7c.wav) |
| 2 | snare2 | `wav` | 5.18 | 44100 | [ae111f7b2abb4ffe113d49e85cadcf7c.wav](../../assets/sounds/ae111f7b2abb4ffe113d49e85cadcf7c.wav) |
| 3 | snare3 | `wav` | 11.54 | 44100 | [dfc4e0e27b844fefd14c04892a578aa0.wav](../../assets/sounds/dfc4e0e27b844fefd14c04892a578aa0.wav) |
| 4 | snare4 | `wav` | 11.54 | 44100 | [dfc4e0e27b844fefd14c04892a578aa0.wav](../../assets/sounds/dfc4e0e27b844fefd14c04892a578aa0.wav) |

## Stage monitors tied to this target's variables/lists (5)

| Mode | Label | Visible | Position (x, y) | Initial displayed value |
|---|---|---|---|---|
| default | Graphics | False | `(5, 33)` | `-40` |
| default | Polo Im On RN | False | `(5, 5)` | `0` |
| default | Polo Im On RN | False | `(5, 5)` | `0` |
| default | MuteEnable | False | `(5, 5)` | `0` |
| default | MuteEnable | False | `(5, 5)` | `0` |

## Original Scratch comments

- Total comments in this target: **8**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **8**

### Unattached workspace notes

**Note `@8Hu@TN?+)jER-=?h*O5` at (1789, -271):**

> Plays the sound for each loop, and disables the polo if it is muted.

**Note `[]{Zfv*iP:{WU_UHDQu~` at (2529, -191):**

> Constantly disables the polo if it is muted, or enables it if it is not muted.

**Note `~_8A1MR.c!0V%vCq!:V|` at (969, 171):**

> Animation for loop 1

**Note `XaUz]B7G62v!QFj14td{` at (1841, 282):**

> --READ THIS PLEASE--
> (you can delete these 2 blocks after)
> 
> - These 2 blocks do the same thing, but the red block will only change the costume if the polo is not muted. 
> 
> - Use the red block instead of the purple one when making animations. 
> 
> - If you don't use the red block, the polo will try to do it's animation while muted, and that will cause it to stutter
> 
> - The only drawback to using the red block is that you have to type in the name of the costume instead of selecting it from the drop-down menu that the purple block has.
> 
> - If you have any questions, ask me in the comments.
> 
> ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

**Note `!4(Ixud6zMKZ=XPe;LLf` at (979, 340):**

> Animation for loop 2

**Note `f(6aHg-RP}iAQ)WC7Xpi` at (1732, 940):**

> This is the code for the previously mentioned red block. First, it checks if the current polo that this sprite is located on is muted. Then it either sets this sprite to the specified costume, or sets it to the default.

**Note `LE+fHQ4(OiDTK4lVYkt=` at (2104, 1998):**

> Update: change this to a  0 if you want to override the system above.

**Note `ei(`an@j*fVjQre`dMK^` at (561, 2101):**

> When you remove a soloed character, the rest get unmuted

## Block accounting

- Block IDs in original target: **219**
- Accounted for: **219** (`0` unaccounted)
- Rendered in code/reporters/menus: **212**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **7**
