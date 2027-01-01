# All scripts — Dark mode

Target folder: [`29-Dark_mode/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when green flag clicked](#script-001) — `green-flag hat` — 10 lines · [`.scr`](scripts/001_when_green_flag_clicked.scr)
- [002. when I receive Phase 2](#script-002) — `broadcast hat` — 4 lines · [`.scr`](scripts/002_when_I_receive_Phase_2.scr)
- [003. when I receive settings](#script-003) — `broadcast hat` — 5 lines · [`.scr`](scripts/003_when_I_receive_settings.scr)
- [004. when this sprite clicked](#script-004) — `click hat` — 3 lines · [`.scr`](scripts/004_when_this_sprite_clicked.scr)
- [005. shadow looks_costume](#script-005) — `loose shadow/menu block on canvas` — 1 lines · [`.scr`](scripts/005_shadow_looks_costume.scr)
- [006. when I receive close](#script-006) — `broadcast hat` — 4 lines · [`.scr`](scripts/006_when_I_receive_close.scr)

---

<a id="script-001"></a>

### 001. when green flag clicked

Category: `green-flag hat` · Root block ID: `W*` · [Open `.scr`](scripts/001_when_green_flag_clicked.scr)

```text
# Target: Dark mode (Sprite)
# Script 001 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: W*
# Workspace position: (x=48, y=64)
# Code blocks in script: 13 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
switch costume to ("1")
hide
go to x=(183) y=(86)
forever:
    set `Dark mode` to (costume name)
    if (touching?(mouse-pointer)) then:
        set brightness effect to (5)
    else:
        set brightness effect to (0)
```

---

<a id="script-002"></a>

### 002. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `O@FI4wD;+EMR[un-oyS(` · [Open `.scr`](scripts/002_when_I_receive_Phase_2.scr)

```text
# Target: Dark mode (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: O@FI4wD;+EMR[un-oyS(
# Workspace position: (x=563, y=94)
# Code blocks in script: 5 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
stop other scripts in sprite
switch costume to ("2")
set `Dark mode` to (1)
```

---

<a id="script-003"></a>

### 003. when I receive settings

Category: `broadcast hat` · Root block ID: `W/` · [Open `.scr`](scripts/003_when_I_receive_settings.scr)

```text
# Target: Dark mode (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive settings
# Root Scratch block ID: W/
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

Category: `click hat` · Root block ID: `W;` · [Open `.scr`](scripts/004_when_this_sprite_clicked.scr)

```text
# Target: Dark mode (Sprite)
# Script 004 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: W;
# Workspace position: (x=48, y=984)
# Code blocks in script: 8 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
if (not (costume name = 2)) then:
    switch costume to (3 - costume number)
```

---

<a id="script-005"></a>

### 005. shadow looks_costume

Category: `loose shadow/menu block on canvas` · Root block ID: `SJBT!)4RPL^Mu`t4?u3X` · [Open `.scr`](scripts/005_shadow_looks_costume.scr)

```text
# Target: Dark mode (Sprite)
# Script 005 | loose shadow/menu block on canvas
# Entry: shadow looks_costume
# Root Scratch block ID: SJBT!)4RPL^Mu`t4?u3X
# Workspace position: (x=207, y=1104)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Standalone reporter/shadow expression: "2"
```

---

<a id="script-006"></a>

### 006. when I receive close

Category: `broadcast hat` · Root block ID: `W?` · [Open `.scr`](scripts/006_when_I_receive_close.scr)

```text
# Target: Dark mode (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive close
# Root Scratch block ID: W?
# Workspace position: (x=56, y=1345)
# Code blocks in script: 4 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "close"
repeat (2) times:
    change ghost effect by (50)
hide
```
