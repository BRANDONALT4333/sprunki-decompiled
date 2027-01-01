# All scripts — Close button

Target folder: [`25-Close_button/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive gallery](#script-001) — `broadcast hat` — 5 lines · [`.scr`](scripts/001_when_I_receive_gallery.scr)
- [002. when I receive settings](#script-002) — `broadcast hat` — 5 lines · [`.scr`](scripts/002_when_I_receive_settings.scr)
- [003. when green flag clicked](#script-003) — `green-flag hat` — 8 lines · [`.scr`](scripts/003_when_green_flag_clicked.scr)
- [004. when this sprite clicked](#script-004) — `click hat` — 5 lines · [`.scr`](scripts/004_when_this_sprite_clicked.scr)

---

<a id="script-001"></a>

### 001. when I receive gallery

Category: `broadcast hat` · Root block ID: `w{|kavJm/]kmup({mm7O` · [Open `.scr`](scripts/001_when_I_receive_gallery.scr)

```text
# Target: Close button (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive gallery
# Root Scratch block ID: w{|kavJm/]kmup({mm7O
# Workspace position: (x=336, y=49)
# Code blocks in script: 5 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "gallery"
wait (0.1) seconds
set ghost effect to (0)
go to front layer
show
```

---

<a id="script-002"></a>

### 002. when I receive settings

Category: `broadcast hat` · Root block ID: `W(` · [Open `.scr`](scripts/002_when_I_receive_settings.scr)

```text
# Target: Close button (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive settings
# Root Scratch block ID: W(
# Workspace position: (x=48, y=64)
# Code blocks in script: 5 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "settings"
wait (0.1) seconds
set ghost effect to (0)
go to front layer
show
```

---

<a id="script-003"></a>

### 003. when green flag clicked

Category: `green-flag hat` · Root block ID: `W9` · [Open `.scr`](scripts/003_when_green_flag_clicked.scr)

```text
# Target: Close button (Sprite)
# Script 003 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: W9
# Workspace position: (x=48, y=384)
# Code blocks in script: 9 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
go to x=(210) y=(153)
forever:
    if (touching?(mouse-pointer)) then:
        set brightness effect to (5)
    else:
        set brightness effect to (0)
```

---

<a id="script-004"></a>

### 004. when this sprite clicked

Category: `click hat` · Root block ID: `W6` · [Open `.scr`](scripts/004_when_this_sprite_clicked.scr)

```text
# Target: Close button (Sprite)
# Script 004 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: W6
# Workspace position: (x=48, y=888)
# Code blocks in script: 5 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
broadcast ("close")
repeat (2) times:
    change ghost effect by (50)
hide
```
