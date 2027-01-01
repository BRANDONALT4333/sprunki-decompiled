# All scripts — other controller

Target folder: [`40-other_controller/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when green flag clicked](#script-001) — `green-flag hat` — 5 lines · [`.scr`](scripts/001_when_green_flag_clicked.scr)
- [002. when green flag clicked](#script-002) — `green-flag hat` — 3 lines · [`.scr`](scripts/002_when_green_flag_clicked.scr)

---

<a id="script-001"></a>

### 001. when green flag clicked

Category: `green-flag hat` · Root block ID: `4v*z.Z!?Pa(C*X0~-{02` · [Open `.scr`](scripts/001_when_green_flag_clicked.scr)

```text
# Target: other controller (Sprite)
# Script 001 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: 4v*z.Z!?Pa(C*X0~-{02
# Workspace position: (x=-806, y=335)
# Code blocks in script: 8 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
forever:
    wait until (not (`Putted characters` = 0))
    broadcast ("Start loop")
    wait until (`Putted characters` = 0)
```

---

<a id="script-002"></a>

### 002. when green flag clicked

Category: `green-flag hat` · Root block ID: `/J)-C6GIskC43{6sS/UU` · [Open `.scr`](scripts/002_when_green_flag_clicked.scr)

```text
# Target: other controller (Sprite)
# Script 002 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: /J)-C6GIskC43{6sS/UU
# Workspace position: (x=-169, y=364)
# Code blocks in script: 42 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
forever:
    set `Putted characters` to (item(@Characters, 1) + (item(@Characters, 2) + (item(@Characters, 3) + (item(@Characters, 4) + (item(@Characters, 5) + (item(@Characters, 6) + (item(@Characters, 7) + (item(@Characters, 8) + (item(@Characters, 9) + (item(@Characters, 10) + (item(@Characters, 11) + (item(@Characters, 12) + (item(@Characters, 13) + (item(@Characters, 14) + (item(@Characters, 15) + (item(@Characters, 16) + (item(@Characters, 17) + (item(@Characters, 18) + (item(@Characters, 19) + item(@Characters, 20))))))))))))))))))))
```
