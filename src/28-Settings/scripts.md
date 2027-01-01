# All scripts — Settings

Target folder: [`28-Settings/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when green flag clicked](#script-001) — `green-flag hat` — 5 lines · [`.scr`](scripts/001_when_green_flag_clicked.scr)
- [002. when I receive settings](#script-002) — `broadcast hat` — 7 lines · [`.scr`](scripts/002_when_I_receive_settings.scr)
- [003. when I receive close](#script-003) — `broadcast hat` — 5 lines · [`.scr`](scripts/003_when_I_receive_close.scr)

---

<a id="script-001"></a>

### 001. when green flag clicked

Category: `green-flag hat` · Root block ID: `WZ` · [Open `.scr`](scripts/001_when_green_flag_clicked.scr)

```text
# Target: Settings (Sprite)
# Script 001 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: WZ
# Workspace position: (x=48, y=64)
# Code blocks in script: 5 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
set `Window` to (0)
hide
forever:
    switch costume to (`Dark mode`)
```

---

<a id="script-002"></a>

### 002. when I receive settings

Category: `broadcast hat` · Root block ID: `W1` · [Open `.scr`](scripts/002_when_I_receive_settings.scr)

```text
# Target: Settings (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive settings
# Root Scratch block ID: W1
# Workspace position: (x=48, y=408)
# Code blocks in script: 7 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "settings"
set `Window` to (1)
set ghost effect to (100)
go to front layer
show
repeat (2) times:
    change ghost effect by (-50)
```

---

<a id="script-003"></a>

### 003. when I receive close

Category: `broadcast hat` · Root block ID: `W3` · [Open `.scr`](scripts/003_when_I_receive_close.scr)

```text
# Target: Settings (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive close
# Root Scratch block ID: W3
# Workspace position: (x=48, y=856)
# Code blocks in script: 5 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "close"
set `Window` to (0)
repeat (2) times:
    change ghost effect by (50)
hide
```
