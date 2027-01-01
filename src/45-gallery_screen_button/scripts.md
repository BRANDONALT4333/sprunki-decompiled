# All scripts — gallery screen + button

Target folder: [`45-gallery_screen_button/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when right arrow key pressed](#script-001) — `key hat` — 3 lines · [`.scr`](scripts/001_when_right_arrow_key_pressed.scr)
- [002. when left arrow key pressed](#script-002) — `key hat` — 3 lines · [`.scr`](scripts/002_when_left_arrow_key_pressed.scr)
- [003. define change page by %s](#script-003) — `custom block definition` — 14 lines · [`.scr`](scripts/003_define_change_page_by_arg.scr)
- [004. when this sprite clicked](#script-004) — `click hat` — 5 lines · [`.scr`](scripts/004_when_this_sprite_clicked.scr)
- [005. when green flag clicked](#script-005) — `green-flag hat` — 7 lines · [`.scr`](scripts/005_when_green_flag_clicked.scr)
- [006. when I start as a clone](#script-006) — `clone hat` — 10 lines · [`.scr`](scripts/006_when_I_start_as_a_clone.scr)
- [007. when I receive close](#script-007) — `broadcast hat` — 5 lines · [`.scr`](scripts/007_when_I_receive_close.scr)
- [008. when I receive gallery](#script-008) — `broadcast hat` — 8 lines · [`.scr`](scripts/008_when_I_receive_gallery.scr)
- [009. define setup](#script-009) — `custom block definition` — 12 lines · [`.scr`](scripts/009_define_setup.scr)
- [010. when I receive close](#script-010) — `broadcast hat` — 8 lines · [`.scr`](scripts/010_when_I_receive_close.scr)

---

<a id="script-001"></a>

### 001. when right arrow key pressed

Category: `key hat` · Root block ID: `~z#(g^z%,.t_$2r@SbWX` · [Open `.scr`](scripts/001_when_right_arrow_key_pressed.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 001 | key hat
# Entry: when right arrow key pressed
# Root Scratch block ID: ~z#(g^z%,.t_$2r@SbWX
# Workspace position: (x=-638, y=-509)
# Code blocks in script: 6 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when right arrow key pressed
if ((`clone id` = 0) and (`allow key?` = 1)) then:
    change page by (1)
```

---

<a id="script-002"></a>

### 002. when left arrow key pressed

Category: `key hat` · Root block ID: `!Ru@dBmUA!#1Dtf9p$VI` · [Open `.scr`](scripts/002_when_left_arrow_key_pressed.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 002 | key hat
# Entry: when left arrow key pressed
# Root Scratch block ID: !Ru@dBmUA!#1Dtf9p$VI
# Workspace position: (x=-1230, y=-497)
# Code blocks in script: 6 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when left arrow key pressed
if ((`clone id` = 0) and (`allow key?` = 1)) then:
    change page by (-1)
```

---

<a id="script-003"></a>

### 003. define change page by %s

Category: `custom block definition` · Root block ID: `%=nv7=u1B+EyE6s5..I.` · [Open `.scr`](scripts/003_define_change_page_by_arg.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 003 | custom block definition
# Entry: define change page by %s
# Root Scratch block ID: %=nv7=u1B+EyE6s5..I.
# Workspace position: (x=-1656, y=-293)
# Code blocks in script: 24 | body lines: 14
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define change page by (page)  # warp: run without screen refresh
    change `gallery page` by (arg(page))
    if (`gallery page` = `gallery phase2 page`) then:
        change `gallery page` by (arg(page))
    if (`phase` = 2) then:
        if (`gallery page` > `max gallery`) then:
            set `gallery page` to (1)
        if (`gallery page` < 1) then:
            set `gallery page` to (`max gallery`)
    else:
        if (`gallery page` > (`gallery phase2 page` - 1)) then:
            set `gallery page` to (1)
        if (`gallery page` < 1) then:
            set `gallery page` to (`gallery phase2 page` - 1)
```

---

<a id="script-004"></a>

### 004. when this sprite clicked

Category: `click hat` · Root block ID: `|ZM)wuPz@gXWmvgofsSb` · [Open `.scr`](scripts/004_when_this_sprite_clicked.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 004 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: |ZM)wuPz@gXWmvgofsSb
# Workspace position: (x=-900, y=-93)
# Code blocks in script: 7 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
if (`clone id` = 1) then:
    change page by (-1)
if (`clone id` = 2) then:
    change page by (1)
```

---

<a id="script-005"></a>

### 005. when green flag clicked

Category: `green-flag hat` · Root block ID: `2OX=sAd`?6lf?S5l%24H` · [Open `.scr`](scripts/005_when_green_flag_clicked.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 005 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: 2OX=sAd`?6lf?S5l%24H
# Workspace position: (x=51, y=-20)
# Code blocks in script: 7 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
set `allow key?` to (0)
set `Window` to (0)
set `gallery page` to (1)
hide
forever:
    switch costume to (`Dark mode`)
```

---

<a id="script-006"></a>

### 006. when I start as a clone

Category: `clone hat` · Root block ID: `,J9XQo1~[7[y^*:-$Yf%` · [Open `.scr`](scripts/006_when_I_start_as_a_clone.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 006 | clone hat
# Entry: when I start as a clone
# Root Scratch block ID: ,J9XQo1~[7[y^*:-$Yf%
# Workspace position: (x=-594, y=230)
# Code blocks in script: 11 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I start as a clone
if (`clone id` = 1) then:
    go to x=(-220) y=(-30)
else:
    go to x=(220) y=(-30)
forever:
    if (touching?(mouse-pointer)) then:
        set size to (110) %
    else:
        set size to (100) %
```

---

<a id="script-007"></a>

### 007. when I receive close

Category: `broadcast hat` · Root block ID: `V;YL?iu|,S@cdRB!LD=O` · [Open `.scr`](scripts/007_when_I_receive_close.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive close
# Root Scratch block ID: V;YL?iu|,S@cdRB!LD=O
# Workspace position: (x=453, y=395)
# Code blocks in script: 5 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "close"
set `Window` to (0)
repeat (2) times:
    change ghost effect by (50)
hide
```

---

<a id="script-008"></a>

### 008. when I receive gallery

Category: `broadcast hat` · Root block ID: `bSD,{SXjE:-=?TFepc{|` · [Open `.scr`](scripts/008_when_I_receive_gallery.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 008 | broadcast hat
# Entry: when I receive gallery
# Root Scratch block ID: bSD,{SXjE:-=?TFepc{|
# Workspace position: (x=48, y=408)
# Code blocks in script: 8 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "gallery"
set `Window` to (1)
set ghost effect to (100)
go to front layer
show
repeat (2) times:
    change ghost effect by (-50)
setup
```

---

<a id="script-009"></a>

### 009. define setup

Category: `custom block definition` · Root block ID: `;RuGemZNZ*iv-xfWsRkw` · [Open `.scr`](scripts/009_define_setup.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 009 | custom block definition
# Entry: define setup
# Root Scratch block ID: ;RuGemZNZ*iv-xfWsRkw
# Workspace position: (x=447, y=806)
# Code blocks in script: 15 | body lines: 12
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define setup  # warp: run without screen refresh
    set `allow key?` to (1)
    go to x=(0) y=(0)
    set `clone id` to (0)
    switch costume to ("prev")
    repeat (2) times:
        change `clone id` by (1)
        create clone of (myself)
        next costume
    switch costume to (`Dark mode`)
    go backward (2) layers
    set `clone id` to (0)
```

---

<a id="script-010"></a>

### 010. when I receive close

Category: `broadcast hat` · Root block ID: `Or9rXSQ37~(rnhJP8-yq` · [Open `.scr`](scripts/010_when_I_receive_close.scr)

```text
# Target: gallery screen + button (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive close
# Root Scratch block ID: Or9rXSQ37~(rnhJP8-yq
# Workspace position: (x=37, y=922)
# Code blocks in script: 8 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "close"
repeat (1) times:
    delete this clone
set `allow key?` to (0)
set `Window` to (0)
repeat (2) times:
    change ghost effect by (50)
hide
```
