# All scripts — Gallery

Target folder: [`42-Gallery/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when green flag clicked](#script-001) — `green-flag hat` — 9 lines · [`.scr`](scripts/001_when_green_flag_clicked.scr)
- [002. when I receive close](#script-002) — `broadcast hat` — 4 lines · [`.scr`](scripts/002_when_I_receive_close.scr)
- [003. when I receive gallery](#script-003) — `broadcast hat` — 5 lines · [`.scr`](scripts/003_when_I_receive_gallery.scr)

---

<a id="script-001"></a>

### 001. when green flag clicked

Category: `green-flag hat` · Root block ID: `~-U`}O4HxVYOtNTWs1vS` · [Open `.scr`](scripts/001_when_green_flag_clicked.scr)

```text
# Target: Gallery (Sprite)
# Script 001 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: ~-U`}O4HxVYOtNTWs1vS
# Workspace position: (x=237, y=-736)
# Code blocks in script: 14 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
switch costume to (round(0))
set `max gallery` to (costume number)
switch costume to ("phase2section")
set `gallery phase2 page` to (costume number)
switch costume to ("warning")
hide
forever:
    switch costume to (`gallery page`)
```

---

<a id="script-002"></a>

### 002. when I receive close

Category: `broadcast hat` · Root block ID: `=~5bsp)H##3mE`qY*HO6` · [Open `.scr`](scripts/002_when_I_receive_close.scr)

```text
# Target: Gallery (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive close
# Root Scratch block ID: =~5bsp)H##3mE`qY*HO6
# Workspace position: (x=409, y=38)
# Code blocks in script: 4 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "close"
repeat (2) times:
    change ghost effect by (50)
hide
```

---

<a id="script-003"></a>

### 003. when I receive gallery

Category: `broadcast hat` · Root block ID: `P`f-(qmJlacpBIWS??9T` · [Open `.scr`](scripts/003_when_I_receive_gallery.scr)

```text
# Target: Gallery (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive gallery
# Root Scratch block ID: P`f-(qmJlacpBIWS??9T
# Workspace position: (x=44, y=44)
# Code blocks in script: 5 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "gallery"
wait (0.1) seconds
set ghost effect to (0)
go to front layer
show
```
