# All scripts — Accent color

Target folder: [`30-Accent_color/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive Phase 2](#script-001) — `broadcast hat` — 4 lines · [`.scr`](scripts/001_when_I_receive_Phase_2.scr)
- [002. when green flag clicked](#script-002) — `green-flag hat` — 10 lines · [`.scr`](scripts/002_when_green_flag_clicked.scr)
- [003. when I receive settings](#script-003) — `broadcast hat` — 5 lines · [`.scr`](scripts/003_when_I_receive_settings.scr)
- [004. when this sprite clicked](#script-004) — `click hat` — 5 lines · [`.scr`](scripts/004_when_this_sprite_clicked.scr)
- [005. when I receive close](#script-005) — `broadcast hat` — 4 lines · [`.scr`](scripts/005_when_I_receive_close.scr)

---

<a id="script-001"></a>

### 001. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `as+_mkQmi%dj*D9sQ{n:` · [Open `.scr`](scripts/001_when_I_receive_Phase_2.scr)

```text
# Target: Accent color (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: as+_mkQmi%dj*D9sQ{n:
# Workspace position: (x=570, y=60)
# Code blocks in script: 5 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
stop other scripts in sprite
switch costume to ("6")
set `Accent color` to (0)
```

---

<a id="script-002"></a>

### 002. when green flag clicked

Category: `green-flag hat` · Root block ID: `W^` · [Open `.scr`](scripts/002_when_green_flag_clicked.scr)

```text
# Target: Accent color (Sprite)
# Script 002 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: W^
# Workspace position: (x=48, y=64)
# Code blocks in script: 13 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
switch costume to ("0")
hide
go to x=(183) y=(39)
forever:
    set `Accent color` to (costume name)
    if (touching?(mouse-pointer)) then:
        set brightness effect to (5)
    else:
        set brightness effect to (0)
```

---

<a id="script-003"></a>

### 003. when I receive settings

Category: `broadcast hat` · Root block ID: `W~` · [Open `.scr`](scripts/003_when_I_receive_settings.scr)

```text
# Target: Accent color (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive settings
# Root Scratch block ID: W~
# Workspace position: (x=48, y=664)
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

<a id="script-004"></a>

### 004. when this sprite clicked

Category: `click hat` · Root block ID: `Xb` · [Open `.scr`](scripts/004_when_this_sprite_clicked.scr)

```text
# Target: Accent color (Sprite)
# Script 004 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: Xb
# Workspace position: (x=48, y=984)
# Code blocks in script: 10 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
if (not (costume name = 6)) then:
    next costume
    if (costume name = 6) then:
        next costume
```

---

<a id="script-005"></a>

### 005. when I receive close

Category: `broadcast hat` · Root block ID: `Xd` · [Open `.scr`](scripts/005_when_I_receive_close.scr)

```text
# Target: Accent color (Sprite)
# Script 005 | broadcast hat
# Entry: when I receive close
# Root Scratch block ID: Xd
# Workspace position: (x=43, y=1378)
# Code blocks in script: 4 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "close"
repeat (2) times:
    change ghost effect by (50)
hide
```
