# All scripts — Preview

Target folder: [`23-Preview/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive Phase 2](#script-001) — `broadcast hat` — 2 lines · [`.scr`](scripts/001_when_I_receive_Phase_2.scr)
- [002. when green flag clicked](#script-002) — `green-flag hat` — 6 lines · [`.scr`](scripts/002_when_green_flag_clicked.scr)

---

<a id="script-001"></a>

### 001. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `}~.8(L|H|9E_2aO7Y^9v` · [Open `.scr`](scripts/001_when_I_receive_Phase_2.scr)

```text
# Target: Preview (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: }~.8(L|H|9E_2aO7Y^9v
# Workspace position: (x=-335, y=172)
# Code blocks in script: 3 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
switch costume to ("Preview4")
```

---

<a id="script-002"></a>

### 002. when green flag clicked

Category: `green-flag hat` · Root block ID: `C*` · [Open `.scr`](scripts/002_when_green_flag_clicked.scr)

```text
# Target: Preview (Sprite)
# Script 002 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: C*
# Workspace position: (x=30, y=175)
# Code blocks in script: 7 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
switch costume to ("Preview3")
set ghost effect to (100)
go to x=(0) y=(0)
forever:
    go to front layer
```
