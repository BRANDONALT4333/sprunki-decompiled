# Polo 3

**Type:** Sprite · **Target index in `project.json`:** 33 · **Blocks:** 332 · **Scripts / stacks:** 9 · **Custom block definitions:** 3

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
| `layerOrder` | `3` |
| `currentCostume` | `0` |
| `visible` | `true` |
| `x` | `-65` |
| `y` | `-2.049932292421346` |
| `size` | `55.00000000000001` |
| `direction` | `89.5599898453753` |
| `rotationStyle` | `"left-right"` |
| `draggable` | `false` |

## Variables (3)

Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.

| Rendered label | Name | Scope | Initial value | Full variable ID |
|---|---|---|---|---|
| `` `Random` `` | `Random` | sprite-local | `2.2497106825211954` | `?{H_m;wi)lVemo^-#/?T` |
| `` `Is active?` `` | `Is active?` | sprite-local | `"1"` | `J34-lCuYSCLoyT(h0Zxp` |
| `` `Animation playing` `` | `Animation playing` | sprite-local | `"0"` | `aWrS+{4CV!Y=Fmp[hL;5` |

## Lists (0)

_No lists owned directly by this target._

## Custom block definitions (3)

| Definition | Signature | Parameters | Warp | Script |
|---|---|---|---|---|
| `u`` | `Restart Polo` | — | no | [open](scripts/003_define_Restart_Polo.scr) |
| `u]` | `Go up` | — | no | [open](scripts/007_define_Go_up.scr) |
| `v/` | `eye animation (eye animation)` | eye animation | no | [open](scripts/008_define_eye_animation_arg.scr) |

## Scripts and top-level stacks (9)

| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |
|---:|---|---|---:|---:|---|---|
| 001 | green-flag hat | when green flag clicked | 3 | 3 | `(20, 20)` | [`001_when_green_flag_clicked.scr`](scripts/001_when_green_flag_clicked.scr) |
| 002 | green-flag hat | when green flag clicked | 9 | 147 | `(20, 220)` | [`002_when_green_flag_clicked.scr`](scripts/002_when_green_flag_clicked.scr) |
| 003 | custom block definition | define Restart Polo | 26 | 44 | `(271, 878)` | [`003_define_Restart_Polo.scr`](scripts/003_define_Restart_Polo.scr) |
| 004 | broadcast hat | when I receive Restart | 3 | 3 | `(20, 900)` | [`004_when_I_receive_Restart.scr`](scripts/004_when_I_receive_Restart.scr) |
| 005 | broadcast hat | when I receive Phase 2 | 2 | 3 | `(1082, 2105)` | [`005_when_I_receive_Phase_2.scr`](scripts/005_when_I_receive_Phase_2.scr) |
| 006 | green-flag hat | when green flag clicked | 6 | 13 | `(444, 2231)` | [`006_when_green_flag_clicked.scr`](scripts/006_when_green_flag_clicked.scr) |
| 007 | custom block definition | define Go up | 5 | 7 | `(20, 2460)` | [`007_define_Go_up.scr`](scripts/007_define_Go_up.scr) |
| 008 | custom block definition | define eye animation %s | 60 | 109 | `(20, 2820)` | [`008_define_eye_animation_arg.scr`](scripts/008_define_eye_animation_arg.scr) |
| 009 | broadcast hat | when I receive home | 2 | 2 | `(20, 6060)` | [`009_when_I_receive_home.scr`](scripts/009_when_I_receive_home.scr) |

## Costumes (15)

| Scratch # | Costume name | Format | Center (x, y) | Asset file |
|---:|---|---|---|---|
| 1 | 0 | `svg` | `(65.16, 133.61)` | [3873553b70f47cea890d109d94a8e50a.svg](../../assets/costumes/3873553b70f47cea890d109d94a8e50a.svg) |
| 2 | 1 | `svg` | `(65.16, 133.61)` | [5a9092c0bdbe2a766d5a9f22f3d36905.svg](../../assets/costumes/5a9092c0bdbe2a766d5a9f22f3d36905.svg) |
| 3 | 2 | `svg` | `(65.16, 133.61)` | [b45b35738e342369a5ba69cdca7f76c5.svg](../../assets/costumes/b45b35738e342369a5ba69cdca7f76c5.svg) |
| 4 | 3 | `svg` | `(65.16, 133.61)` | [c267938c045bec325811570df74ad053.svg](../../assets/costumes/c267938c045bec325811570df74ad053.svg) |
| 5 | 4 | `svg` | `(65.16, 133.61)` | [858397a103d47fd216c140a12d9181bf.svg](../../assets/costumes/858397a103d47fd216c140a12d9181bf.svg) |
| 6 | 5 | `svg` | `(65.16, 133.61)` | [0528d7553448f4e53d5c7c951fbdeedd.svg](../../assets/costumes/0528d7553448f4e53d5c7c951fbdeedd.svg) |
| 7 | 6 | `svg` | `(65.16, 133.61)` | [913a17931adb00dca17b79623eba1a83.svg](../../assets/costumes/913a17931adb00dca17b79623eba1a83.svg) |
| 8 | 7 | `svg` | `(65.16, 133.61)` | [cfefc331a1f967f7f663a76f6d7f8a12.svg](../../assets/costumes/cfefc331a1f967f7f663a76f6d7f8a12.svg) |
| 9 | 8 | `svg` | `(65.16, 133.61)` | [51dc80d6a9b02054db34a3861250da30.svg](../../assets/costumes/51dc80d6a9b02054db34a3861250da30.svg) |
| 10 | 9 | `svg` | `(65.16, 133.61)` | [46f82e288b4419962b6567d7f2e45e64.svg](../../assets/costumes/46f82e288b4419962b6567d7f2e45e64.svg) |
| 11 | 10 | `svg` | `(65.16, 133.61)` | [9863092e59e32e006e4492a2eff53259.svg](../../assets/costumes/9863092e59e32e006e4492a2eff53259.svg) |
| 12 | 11 | `svg` | `(65.16, 133.61)` | [afc3bb479930e8560889b2fdd76d2101.svg](../../assets/costumes/afc3bb479930e8560889b2fdd76d2101.svg) |
| 13 | 12 | `svg` | `(65.16, 133.61)` | [0509d9e5c0757ab879730986ba7a5c0e.svg](../../assets/costumes/0509d9e5c0757ab879730986ba7a5c0e.svg) |
| 14 | 13 | `svg` | `(63.83, 133.61)` | [fb8fc8dd192b6ce54b53e2f69080fc1a.svg](../../assets/costumes/fb8fc8dd192b6ce54b53e2f69080fc1a.svg) |
| 15 | 14 | `svg` | `(64.16, 133.61)` | [845259bde5a22366c5a6e0a9c734e980.svg](../../assets/costumes/845259bde5a22366c5a6e0a9c734e980.svg) |

## Sounds (0)

_No sounds._

## Original Scratch comments

- Total comments in this target: **8**
- Attached notes preserved inline in `.scr` scripts: **0**
- Unattached workspace notes: **8**

### Unattached workspace notes

**Note `],ZBEsPmSL%:R|d:o|Bp` at (504, -567):**

> This instantly generates all of the buttons and also fills up the 2 lists up to their needed length.

**Note `7DKD@gM:oDEb`@z0eIL4` at (885, -25):**

> OG size at 70

**Note `gpM*}H1Gh%.2~~j~oN+4` at (-2332, 551):**

> Code for buttons appearing + disappearing. 

**Note ``k2.fN1I`((4UYmU%:A-` at (875, 876):**

> Makes buttons glow when hovered over

**Note `e`;TQAtw)rgWm:Z2S7#T` at (220, 1371):**

> Button Functionality

**Note `-DD:_s]E]jSam:h?g#2J` at (470, 1532):**

> Mute button functionality

**Note `=$FRpVC*|6-f+qZkC/Mk` at (513, 2134):**

> Solo button functionality

**Note `{i]hq1K?4u%$Do5+;b.:` at (541, 2570):**

> Remove button functionality

## Block accounting

- Block IDs in original target: **332**
- Accounted for: **332** (`0` unaccounted)
- Rendered in code/reporters/menus: **331**
- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **1**
