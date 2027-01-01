# All scripts — More button

Target folder: [`26-More_button/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when this sprite clicked](#script-001) — `click hat` — 2 lines · [`.scr`](scripts/001_when_this_sprite_clicked.scr)
- [002. when I receive Layer 1](#script-002) — `broadcast hat` — 2 lines · [`.scr`](scripts/002_when_I_receive_Layer_1.scr)
- [003. when green flag clicked](#script-003) — `green-flag hat` — 2 lines · [`.scr`](scripts/003_when_green_flag_clicked.scr)
- [004. when I receive start](#script-004) — `broadcast hat` — 18 lines · [`.scr`](scripts/004_when_I_receive_start.scr)

---

<a id="script-001"></a>

### 001. when this sprite clicked

Category: `click hat` · Root block ID: `Lr` · [Open `.scr`](scripts/001_when_this_sprite_clicked.scr)

```text
# Target: More button (Sprite)
# Script 001 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: Lr
# Workspace position: (x=48, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
broadcast ("settings")
```

---

<a id="script-002"></a>

### 002. when I receive Layer 1

Category: `broadcast hat` · Root block ID: `Lv` · [Open `.scr`](scripts/002_when_I_receive_Layer_1.scr)

```text
# Target: More button (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Layer 1
# Root Scratch block ID: Lv
# Workspace position: (x=557, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Layer 1"
go to front layer
```

---

<a id="script-003"></a>

### 003. when green flag clicked

Category: `green-flag hat` · Root block ID: `Lx` · [Open `.scr`](scripts/003_when_green_flag_clicked.scr)

```text
# Target: More button (Sprite)
# Script 003 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Lx
# Workspace position: (x=557, y=240)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-004"></a>

### 004. when I receive start

Category: `broadcast hat` · Root block ID: `Lz` · [Open `.scr`](scripts/004_when_I_receive_start.scr)

```text
# Target: More button (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive start
# Root Scratch block ID: Lz
# Workspace position: (x=557, y=416)
# Code blocks in script: 20 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "start"
show
forever:
    go to x=(-211) y=(153)
    if (touching?(mouse-pointer)) then:
        if (`Dark mode` = 0) then:
            set brightness effect to (-5)
        else:
            set brightness effect to (5)
    else:
        set brightness effect to (0)
    if (`Auto mode` = 1) then:
        hide
    else:
        if (x position > 240) then:
            hide
        else:
            show
```
