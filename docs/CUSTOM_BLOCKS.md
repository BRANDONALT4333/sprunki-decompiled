# Custom blocks (procedures)

**190** custom block definitions, **938** call sites. 70 definitions have `warp=true` (run without screen refresh); 0 declare a `%b` boolean parameter.

In `.scr` files, calls use the exact `proccode` label with `%s`/`%b` replaced by grouped argument expressions. Definitions show `define <signature>` with parameter names in parentheses.

## [Stage](../src/00-Stage/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Set Delay %s` | `Set Delay (DELAY)` | DELAY | yes | no | [open](../src/00-Stage/scripts/004_define_Set_Delay_arg.scr) |
| `reset characters` | `reset characters` | — | yes | no | [open](../src/00-Stage/scripts/012_define_reset_characters.scr) |

## [Orange (Oren)](../src/01-Orange_Oren/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/01-Orange_Oren/scripts/003_define_Stuff_arg.scr) |
| `boom %s` | `boom (length)` | length | no | no | [open](../src/01-Orange_Oren/scripts/005_define_boom_arg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/01-Orange_Oren/scripts/006_define_play_loop_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/01-Orange_Oren/scripts/008_define_loop_stuff_arg.scr) |
| `same` | `same` | — | no | no | [open](../src/01-Orange_Oren/scripts/010_define_same.scr) |
| `delay kick` | `delay kick` | — | no | no | [open](../src/01-Orange_Oren/scripts/012_define_delay_kick.scr) |
| `same2` | `same2` | — | no | no | [open](../src/01-Orange_Oren/scripts/013_define_same2.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/01-Orange_Oren/scripts/014_define_Switch_Costume_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/01-Orange_Oren/scripts/020_define_go_down.scr) |
| `function` | `function` | — | yes | no | [open](../src/01-Orange_Oren/scripts/021_define_function.scr) |

## [Red (Raddy)](../src/02-Red_Raddy/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/02-Red_Raddy/scripts/001_define_Switch_Costume_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/02-Red_Raddy/scripts/002_define_Stuff_arg.scr) |
| `same` | `same` | — | no | no | [open](../src/02-Red_Raddy/scripts/007_define_same.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/02-Red_Raddy/scripts/008_define_play_loop_arg.scr) |
| `pssh` | `pssh` | — | no | no | [open](../src/02-Red_Raddy/scripts/009_define_pssh.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/02-Red_Raddy/scripts/011_define_loop_stuff_arg.scr) |
| `same again` | `same again` | — | no | no | [open](../src/02-Red_Raddy/scripts/012_define_same_again.scr) |
| `go down` | `go down` | — | no | no | [open](../src/02-Red_Raddy/scripts/017_define_go_down.scr) |
| `function` | `function` | — | yes | no | [open](../src/02-Red_Raddy/scripts/018_define_function.scr) |

## [Silver (Clukr)](../src/03-Silver_Clukr/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/03-Silver_Clukr/scripts/003_define_Stuff_arg.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/03-Silver_Clukr/scripts/005_define_Switch_Costume_arg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/03-Silver_Clukr/scripts/007_define_play_loop_arg.scr) |
| `same` | `same` | — | no | no | [open](../src/03-Silver_Clukr/scripts/008_define_same.scr) |
| `function` | `function` | — | yes | no | [open](../src/03-Silver_Clukr/scripts/010_define_function.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/03-Silver_Clukr/scripts/011_define_loop_stuff_arg.scr) |
| `knock knock` | `knock knock` | — | no | no | [open](../src/03-Silver_Clukr/scripts/012_define_knock_knock.scr) |
| `go down` | `go down` | — | no | no | [open](../src/03-Silver_Clukr/scripts/017_define_go_down.scr) |

## [Fun Bot](../src/04-Fun_Bot/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/04-Fun_Bot/scripts/001_define_Switch_Costume_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/04-Fun_Bot/scripts/003_define_Stuff_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/04-Fun_Bot/scripts/006_define_function.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/04-Fun_Bot/scripts/009_define_play_loop_arg.scr) |
| `blabla` | `blabla` | — | no | no | [open](../src/04-Fun_Bot/scripts/011_define_blabla.scr) |
| `amen break ya` | `amen break ya` | — | no | no | [open](../src/04-Fun_Bot/scripts/012_define_amen_break_ya.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/04-Fun_Bot/scripts/013_define_loop_stuff_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/04-Fun_Bot/scripts/018_define_go_down.scr) |

## [Green (Vineria)](../src/05-Green_Vineria/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `function` | `function` | — | yes | no | [open](../src/05-Green_Vineria/scripts/007_define_function.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/05-Green_Vineria/scripts/009_define_play_loop_arg.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/05-Green_Vineria/scripts/010_define_Switch_Costume_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/05-Green_Vineria/scripts/012_define_Stuff_arg.scr) |
| `shakey shakey` | `shakey shakey` | — | no | no | [open](../src/05-Green_Vineria/scripts/013_define_shakey_shakey.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/05-Green_Vineria/scripts/015_define_loop_stuff_arg.scr) |
| `shakey shakey 2` | `shakey shakey 2` | — | no | no | [open](../src/05-Green_Vineria/scripts/020_define_shakey_shakey_2.scr) |
| `go down` | `go down` | — | no | no | [open](../src/05-Green_Vineria/scripts/021_define_go_down.scr) |

## [Gray (Gray)](../src/06-Gray_Gray/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/06-Gray_Gray/scripts/001_define_Switch_Costume_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/06-Gray_Gray/scripts/002_define_function.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/06-Gray_Gray/scripts/003_define_Stuff_arg.scr) |
| `me when same note` | `me when same note` | — | no | no | [open](../src/06-Gray_Gray/scripts/008_define_me_when_same_note.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/06-Gray_Gray/scripts/009_define_play_loop_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/06-Gray_Gray/scripts/011_define_loop_stuff_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/06-Gray_Gray/scripts/016_define_go_down.scr) |

## [Brown (brud)](../src/07-Brown_brud/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/07-Brown_brud/scripts/001_define_Switch_Costume_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/07-Brown_brud/scripts/005_define_function.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/07-Brown_brud/scripts/006_define_Stuff_arg.scr) |
| `same` | `same` | — | no | no | [open](../src/07-Brown_brud/scripts/008_define_same.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/07-Brown_brud/scripts/009_define_play_loop_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/07-Brown_brud/scripts/011_define_loop_stuff_arg.scr) |
| `gwah` | `gwah` | — | no | no | [open](../src/07-Brown_brud/scripts/012_define_gwah.scr) |
| `go down` | `go down` | — | no | no | [open](../src/07-Brown_brud/scripts/017_define_go_down.scr) |

## [Gold (Garnold)](../src/08-Gold_Garnold/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/08-Gold_Garnold/scripts/001_define_Switch_Costume_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/08-Gold_Garnold/scripts/002_define_function.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/08-Gold_Garnold/scripts/004_define_Stuff_arg.scr) |
| `boringgggg` | `boringgggg` | — | no | no | [open](../src/08-Gold_Garnold/scripts/008_define_boringgggg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/08-Gold_Garnold/scripts/009_define_play_loop_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/08-Gold_Garnold/scripts/011_define_loop_stuff_arg.scr) |
| `idk` | `idk` | — | no | no | [open](../src/08-Gold_Garnold/scripts/014_define_idk.scr) |
| `go down` | `go down` | — | no | no | [open](../src/08-Gold_Garnold/scripts/017_define_go_down.scr) |

## [Lime (OWAKCX)](../src/09-Lime_OWAKCX/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `function` | `function` | — | yes | no | [open](../src/09-Lime_OWAKCX/scripts/001_define_function.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/09-Lime_OWAKCX/scripts/004_define_Switch_Costume_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/09-Lime_OWAKCX/scripts/005_define_Stuff_arg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/09-Lime_OWAKCX/scripts/008_define_play_loop_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/09-Lime_OWAKCX/scripts/010_define_loop_stuff_arg.scr) |
| `twitchin %s` | `twitchin (costume)` | costume | no | no | [open](../src/09-Lime_OWAKCX/scripts/013_define_twitchin_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/09-Lime_OWAKCX/scripts/016_define_go_down.scr) |

## [Sky blue (Sky)](../src/10-Sky_blue_Sky/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `function` | `function` | — | yes | no | [open](../src/10-Sky_blue_Sky/scripts/001_define_function.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/10-Sky_blue_Sky/scripts/005_define_Switch_Costume_arg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/10-Sky_blue_Sky/scripts/007_define_play_loop_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/10-Sky_blue_Sky/scripts/008_define_Stuff_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/10-Sky_blue_Sky/scripts/010_define_loop_stuff_arg.scr) |
| `mmmm` | `mmmm` | — | no | no | [open](../src/10-Sky_blue_Sky/scripts/013_define_mmmm.scr) |
| `go down` | `go down` | — | no | no | [open](../src/10-Sky_blue_Sky/scripts/016_define_go_down.scr) |

## [Mr. Sun](../src/11-Mr._Sun/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `function` | `function` | — | yes | no | [open](../src/11-Mr._Sun/scripts/001_define_function.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/11-Mr._Sun/scripts/002_define_Switch_Costume_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/11-Mr._Sun/scripts/003_define_Stuff_arg.scr) |
| `:D` | `:D` | — | no | no | [open](../src/11-Mr._Sun/scripts/007_define_D.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/11-Mr._Sun/scripts/009_define_play_loop_arg.scr) |
| `(o) %s` | `(o) (delay)` | delay | no | no | [open](../src/11-Mr._Sun/scripts/011_define_o_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/11-Mr._Sun/scripts/012_define_loop_stuff_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/11-Mr._Sun/scripts/017_define_go_down.scr) |

## [Purple (Durple)](../src/12-Purple_Durple/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/12-Purple_Durple/scripts/001_define_Stuff_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/12-Purple_Durple/scripts/002_define_function.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/12-Purple_Durple/scripts/006_define_play_loop_arg.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/12-Purple_Durple/scripts/007_define_Switch_Costume_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/12-Purple_Durple/scripts/010_define_loop_stuff_arg.scr) |
| `waah` | `waah` | — | no | no | [open](../src/12-Purple_Durple/scripts/012_define_waah.scr) |
| `go down` | `go down` | — | no | no | [open](../src/12-Purple_Durple/scripts/017_define_go_down.scr) |

## [Mr. Tree](../src/13-Mr._Tree/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/13-Mr._Tree/scripts/001_define_Stuff_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/13-Mr._Tree/scripts/002_define_function.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/13-Mr._Tree/scripts/005_define_Switch_Costume_arg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/13-Mr._Tree/scripts/008_define_play_loop_arg.scr) |
| `same` | `same` | — | no | no | [open](../src/13-Mr._Tree/scripts/009_define_same.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/13-Mr._Tree/scripts/011_define_loop_stuff_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/13-Mr._Tree/scripts/016_define_go_down.scr) |

## [Yellow (Simon)](../src/14-Yellow_Simon/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `function` | `function` | — | yes | no | [open](../src/14-Yellow_Simon/scripts/003_define_function.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/14-Yellow_Simon/scripts/006_define_Switch_Costume_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/14-Yellow_Simon/scripts/007_define_Stuff_arg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/14-Yellow_Simon/scripts/009_define_play_loop_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/14-Yellow_Simon/scripts/010_define_loop_stuff_arg.scr) |
| `erherityioreotofwe %s` | `erherityioreotofwe (delay)` | delay | no | no | [open](../src/14-Yellow_Simon/scripts/013_define_erherityioreotofwe_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/14-Yellow_Simon/scripts/016_define_go_down.scr) |

## [Tan (Tunner)](../src/15-Tan_Tunner/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `function` | `function` | — | yes | no | [open](../src/15-Tan_Tunner/scripts/001_define_function.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/15-Tan_Tunner/scripts/002_define_Stuff_arg.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/15-Tan_Tunner/scripts/003_define_Switch_Costume_arg.scr) |
| `uhhh` | `uhhh` | — | no | no | [open](../src/15-Tan_Tunner/scripts/009_define_uhhh.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/15-Tan_Tunner/scripts/010_define_play_loop_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/15-Tan_Tunner/scripts/011_define_loop_stuff_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/15-Tan_Tunner/scripts/016_define_go_down.scr) |
| `anim whistle %s %s` | `anim whistle (costume) (loop)` | costume, loop | no | no | [open](../src/15-Tan_Tunner/scripts/017_define_anim_whistle_arg_arg.scr) |

## [Mr. Fun Computer](../src/16-Mr._Fun_Computer/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/16-Mr._Fun_Computer/scripts/001_define_Switch_Costume_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/16-Mr._Fun_Computer/scripts/002_define_function.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/16-Mr._Fun_Computer/scripts/006_define_play_loop_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/16-Mr._Fun_Computer/scripts/008_define_Stuff_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/16-Mr._Fun_Computer/scripts/010_define_loop_stuff_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/16-Mr._Fun_Computer/scripts/015_define_go_down.scr) |

## [White (Wenda)](../src/17-White_Wenda/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `function` | `function` | — | yes | no | [open](../src/17-White_Wenda/scripts/001_define_function.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/17-White_Wenda/scripts/004_define_Switch_Costume_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/17-White_Wenda/scripts/005_define_Stuff_arg.scr) |
| `same` | `same` | — | no | no | [open](../src/17-White_Wenda/scripts/008_define_same.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/17-White_Wenda/scripts/009_define_play_loop_arg.scr) |
| `prepare` | `prepare` | — | no | no | [open](../src/17-White_Wenda/scripts/010_define_prepare.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/17-White_Wenda/scripts/012_define_loop_stuff_arg.scr) |
| `crazy %s` | `crazy (delay)` | delay | no | no | [open](../src/17-White_Wenda/scripts/015_define_crazy_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/17-White_Wenda/scripts/018_define_go_down.scr) |
| `yadayadayada %s %s` | `yadayadayada (ya delay) (repeat)` | ya delay, repeat | no | no | [open](../src/17-White_Wenda/scripts/019_define_yadayadayada_arg_arg.scr) |

## [Pink (Pinki)](../src/18-Pink_Pinki/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `ahhh` | `ahhh` | — | no | no | [open](../src/18-Pink_Pinki/scripts/002_define_ahhh.scr) |
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/18-Pink_Pinki/scripts/003_define_Switch_Costume_arg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/18-Pink_Pinki/scripts/006_define_play_loop_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/18-Pink_Pinki/scripts/008_define_function.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/18-Pink_Pinki/scripts/009_define_Stuff_arg.scr) |
| `left` | `left` | — | no | no | [open](../src/18-Pink_Pinki/scripts/010_define_left.scr) |
| `right` | `right` | — | no | no | [open](../src/18-Pink_Pinki/scripts/011_define_right.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/18-Pink_Pinki/scripts/012_define_loop_stuff_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/18-Pink_Pinki/scripts/018_define_go_down.scr) |

## [Blue (Jevin)](../src/19-Blue_Jevin/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/19-Blue_Jevin/scripts/001_define_Switch_Costume_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/19-Blue_Jevin/scripts/004_define_function.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/19-Blue_Jevin/scripts/007_define_play_loop_arg.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/19-Blue_Jevin/scripts/008_define_Stuff_arg.scr) |
| `loop stuff %s` | `loop stuff (loop)` | loop | no | no | [open](../src/19-Blue_Jevin/scripts/011_define_loop_stuff_arg.scr) |
| `same again` | `same again` | — | no | no | [open](../src/19-Blue_Jevin/scripts/012_define_same_again.scr) |
| `go down` | `go down` | — | no | no | [open](../src/19-Blue_Jevin/scripts/017_define_go_down.scr) |
| `same` | `same` | — | no | no | [open](../src/19-Blue_Jevin/scripts/018_define_same.scr) |

## [Black?](../src/20-Black/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Switch Costume %s` | `Switch Costume (cos)` | cos | yes | no | [open](../src/20-Black/scripts/001_define_Switch_Costume_arg.scr) |
| `play loop %s` | `play loop (loop)` | loop | no | no | [open](../src/20-Black/scripts/002_define_play_loop_arg.scr) |
| `function` | `function` | — | yes | no | [open](../src/20-Black/scripts/005_define_function.scr) |
| `Stuff %s` | `Stuff (loop)` | loop | yes | no | [open](../src/20-Black/scripts/010_define_Stuff_arg.scr) |
| `go down` | `go down` | — | no | no | [open](../src/20-Black/scripts/013_define_go_down.scr) |

## [Icons](../src/22-Icons/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Create icons` | `Create icons` | — | yes | no | [open](../src/22-Icons/scripts/007_define_Create_icons.scr) |
| `Start Polo %s with Character %s` | `Start Polo (Polo number) with Character (Character)` | Polo number, Character | no | no | [open](../src/22-Icons/scripts/008_define_Start_Polo_arg_with_Character_arg.scr) |
| `do functions` | `do functions` | — | no | no | [open](../src/22-Icons/scripts/010_define_do_functions.scr) |

## [Reset button](../src/27-Reset_button/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `do functions` | `do functions` | — | no | no | [open](../src/27-Reset_button/scripts/004_define_do_functions.scr) |

## [Polo 1](../src/31-Polo_1/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Restart Polo` | `Restart Polo` | — | no | no | [open](../src/31-Polo_1/scripts/003_define_Restart_Polo.scr) |
| `Go up` | `Go up` | — | no | no | [open](../src/31-Polo_1/scripts/006_define_Go_up.scr) |
| `eye animation %s` | `eye animation (eye animation)` | eye animation | no | no | [open](../src/31-Polo_1/scripts/007_define_eye_animation_arg.scr) |

## [Polo 2](../src/32-Polo_2/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Restart Polo` | `Restart Polo` | — | no | no | [open](../src/32-Polo_2/scripts/003_define_Restart_Polo.scr) |
| `Go up` | `Go up` | — | no | no | [open](../src/32-Polo_2/scripts/007_define_Go_up.scr) |
| `eye animation %s` | `eye animation (eye animation)` | eye animation | no | no | [open](../src/32-Polo_2/scripts/008_define_eye_animation_arg.scr) |

## [Polo 3](../src/33-Polo_3/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Restart Polo` | `Restart Polo` | — | no | no | [open](../src/33-Polo_3/scripts/003_define_Restart_Polo.scr) |
| `Go up` | `Go up` | — | no | no | [open](../src/33-Polo_3/scripts/007_define_Go_up.scr) |
| `eye animation %s` | `eye animation (eye animation)` | eye animation | no | no | [open](../src/33-Polo_3/scripts/008_define_eye_animation_arg.scr) |

## [Polo 4](../src/34-Polo_4/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Restart Polo` | `Restart Polo` | — | no | no | [open](../src/34-Polo_4/scripts/003_define_Restart_Polo.scr) |
| `Go up` | `Go up` | — | no | no | [open](../src/34-Polo_4/scripts/007_define_Go_up.scr) |
| `eye animation %s` | `eye animation (eye animation)` | eye animation | no | no | [open](../src/34-Polo_4/scripts/008_define_eye_animation_arg.scr) |

## [Polo 5](../src/35-Polo_5/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Restart Polo` | `Restart Polo` | — | no | no | [open](../src/35-Polo_5/scripts/003_define_Restart_Polo.scr) |
| `Go up` | `Go up` | — | no | no | [open](../src/35-Polo_5/scripts/007_define_Go_up.scr) |
| `eye animation %s` | `eye animation (eye animation)` | eye animation | no | no | [open](../src/35-Polo_5/scripts/008_define_eye_animation_arg.scr) |

## [Polo 6](../src/36-Polo_6/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Restart Polo` | `Restart Polo` | — | no | no | [open](../src/36-Polo_6/scripts/003_define_Restart_Polo.scr) |
| `Go up` | `Go up` | — | no | no | [open](../src/36-Polo_6/scripts/007_define_Go_up.scr) |
| `eye animation %s` | `eye animation (eye animation)` | eye animation | no | no | [open](../src/36-Polo_6/scripts/008_define_eye_animation_arg.scr) |

## [Polo 7](../src/37-Polo_7/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `Restart Polo` | `Restart Polo` | — | no | no | [open](../src/37-Polo_7/scripts/003_define_Restart_Polo.scr) |
| `Go up` | `Go up` | — | no | no | [open](../src/37-Polo_7/scripts/007_define_Go_up.scr) |
| `eye animation %s` | `eye animation (eye animation)` | eye animation | no | no | [open](../src/37-Polo_7/scripts/008_define_eye_animation_arg.scr) |

## [Mute Buttons](../src/38-Mute_Buttons/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `DO IT` | `DO IT` | — | yes | no | [open](../src/38-Mute_Buttons/scripts/002_define_DO_IT.scr) |
| `Solo Function` | `Solo Function` | — | no | no | [open](../src/38-Mute_Buttons/scripts/010_define_Solo_Function.scr) |
| `Solo (Unmute)` | `Solo (Unmute)` | — | yes | no | [open](../src/38-Mute_Buttons/scripts/011_define_Solo_Unmute.scr) |
| `Solo (Select)` | `Solo (Select)` | — | yes | no | [open](../src/38-Mute_Buttons/scripts/013_define_Solo_Select.scr) |
| `remove function for non-x button users` | `remove function for non-x button users` | — | yes | no | [open](../src/38-Mute_Buttons/scripts/014_define_remove_function_for_non-x_button_users.scr) |
| `Remove Function` | `Remove Function` | — | yes | no | [open](../src/38-Mute_Buttons/scripts/015_define_Remove_Function.scr) |

## [gallery screen + button](../src/45-gallery_screen_button/README.md)

| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |
|---|---|---|---|---|---|
| `change page by %s` | `change page by (page)` | page | yes | no | [open](../src/45-gallery_screen_button/scripts/003_define_change_page_by_arg.scr) |
| `setup` | `setup` | — | yes | no | [open](../src/45-gallery_screen_button/scripts/009_define_setup.scr) |
