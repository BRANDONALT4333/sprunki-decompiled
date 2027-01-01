# All scripts — Reset button

Target folder: [`27-Reset_button/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when green flag clicked](#script-001) — `green-flag hat` — 2 lines · [`.scr`](scripts/001_when_green_flag_clicked.scr)
- [002. when I receive start](#script-002) — `broadcast hat` — 2 lines · [`.scr`](scripts/002_when_I_receive_start.scr)
- [003. when I receive Layer 1](#script-003) — `broadcast hat` — 2 lines · [`.scr`](scripts/003_when_I_receive_Layer_1.scr)
- [004. define do functions](#script-004) — `custom block definition` — 21 lines · [`.scr`](scripts/004_define_do_functions.scr)
- [005. when this sprite clicked](#script-005) — `click hat` — 3 lines · [`.scr`](scripts/005_when_this_sprite_clicked.scr)
- [006. when I receive Start loop](#script-006) — `broadcast hat` — 6 lines · [`.scr`](scripts/006_when_I_receive_Start_loop.scr)
- [007. when I receive Phase 2](#script-007) — `broadcast hat` — 3 lines · [`.scr`](scripts/007_when_I_receive_Phase_2.scr)
- [008. when space key pressed](#script-008) — `key hat` — 3 lines · [`.scr`](scripts/008_when_space_key_pressed.scr)
- [009. when I receive Restart](#script-009) — `broadcast hat` — 4 lines · [`.scr`](scripts/009_when_I_receive_Restart.scr)
- [010. when I receive Loop 1](#script-010) — `broadcast hat` — 8 lines · [`.scr`](scripts/010_when_I_receive_Loop_1.scr)
- [011. when I receive Loop 2](#script-011) — `broadcast hat` — 5 lines · [`.scr`](scripts/011_when_I_receive_Loop_2.scr)

---

<a id="script-001"></a>

### 001. when green flag clicked

Category: `green-flag hat` · Root block ID: `Ln` · [Open `.scr`](scripts/001_when_green_flag_clicked.scr)

```text
# Target: Reset button (Sprite)
# Script 001 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Ln
# Workspace position: (x=48, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-002"></a>

### 002. when I receive start

Category: `broadcast hat` · Root block ID: `Lp` · [Open `.scr`](scripts/002_when_I_receive_start.scr)

```text
# Target: Reset button (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive start
# Root Scratch block ID: Lp
# Workspace position: (x=48, y=240)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "start"
show
```

---

<a id="script-003"></a>

### 003. when I receive Layer 1

Category: `broadcast hat` · Root block ID: `Ll` · [Open `.scr`](scripts/003_when_I_receive_Layer_1.scr)

```text
# Target: Reset button (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Layer 1
# Root Scratch block ID: Ll
# Workspace position: (x=48, y=416)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Layer 1"
go to front layer
```

---

<a id="script-004"></a>

### 004. define do functions

Category: `custom block definition` · Root block ID: `qG` · [Open `.scr`](scripts/004_define_do_functions.scr)

```text
# Target: Reset button (Sprite)
# Script 004 | custom block definition
# Entry: define do functions
# Root Scratch block ID: qG
# Workspace position: (x=48, y=592)
# Code blocks in script: 28 | body lines: 21
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define do functions
    forever:
        go to x=(211) y=(153)
        if (touching?(mouse-pointer) and (not (timer = 0))) then:
            if (`Dark mode` = 0) then:
                set brightness effect to (-5)
            else:
                set brightness effect to (5)
        else:
            set brightness effect to (0)
        if (`Putted characters` = 0) then:
            set ghost effect to (50)
        else:
            change ghost effect by (-7)
        if (`Auto mode` = 1) then:
            hide
        else:
            if (x position > 240) then:
                hide
            else:
                show
```

---

<a id="script-005"></a>

### 005. when this sprite clicked

Category: `click hat` · Root block ID: `K#` · [Open `.scr`](scripts/005_when_this_sprite_clicked.scr)

```text
# Target: Reset button (Sprite)
# Script 005 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: K#
# Workspace position: (x=48, y=1864)
# Code blocks in script: 6 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
if (not (timer = 0)) then:
    broadcast ("Restart")
```

---

<a id="script-006"></a>

### 006. when I receive Start loop

Category: `broadcast hat` · Root block ID: `--H.hSS;kVH:hSpa*+)n` · [Open `.scr`](scripts/006_when_I_receive_Start_loop.scr)

```text
# Target: Reset button (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Start loop
# Root Scratch block ID: --H.hSS;kVH:hSpa*+)n
# Workspace position: (x=581, y=2096)
# Code blocks in script: 8 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start loop"
do functions
wait until (`Putted characters` = 0)
stop other scripts in sprite
switch costume to ("0")
do functions
```

---

<a id="script-007"></a>

### 007. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `vO*WE6h]4RJUQ4OEQaU@` · [Open `.scr`](scripts/007_when_I_receive_Phase_2.scr)

```text
# Target: Reset button (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: vO*WE6h]4RJUQ4OEQaU@
# Workspace position: (x=980, y=2107)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
stop other scripts in sprite
switch costume to ("0")
```

---

<a id="script-008"></a>

### 008. when space key pressed

Category: `key hat` · Root block ID: `Lf` · [Open `.scr`](scripts/008_when_space_key_pressed.scr)

```text
# Target: Reset button (Sprite)
# Script 008 | key hat
# Entry: when space key pressed
# Root Scratch block ID: Lf
# Workspace position: (x=48, y=2136)
# Code blocks in script: 6 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when space key pressed
if (not (timer = 0)) then:
    broadcast ("Restart")
```

---

<a id="script-009"></a>

### 009. when I receive Restart

Category: `broadcast hat` · Root block ID: `Li` · [Open `.scr`](scripts/009_when_I_receive_Restart.scr)

```text
# Target: Reset button (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: Li
# Workspace position: (x=48, y=2408)
# Code blocks in script: 5 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
stop other scripts in sprite
switch costume to ("0")
do functions
```

---

<a id="script-010"></a>

### 010. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `K)` · [Open `.scr`](scripts/010_when_I_receive_Loop_1.scr)

```text
# Target: Reset button (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: K)
# Workspace position: (x=48, y=2680)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
switch costume to ("1")
repeat (7) times:
    wait (`Delay` / 8) seconds
    if (`Putted characters` = 0) then:
        switch costume to ("0")
    else:
        next costume
```

---

<a id="script-011"></a>

### 011. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `K/` · [Open `.scr`](scripts/011_when_I_receive_Loop_2.scr)

```text
# Target: Reset button (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: K/
# Workspace position: (x=48, y=3208)
# Code blocks in script: 7 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
switch costume to ("9")
repeat (7) times:
    wait (`Delay` / 8) seconds
    next costume
```
