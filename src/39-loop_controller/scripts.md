# All scripts — loop controller

Target folder: [`39-loop_controller/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive Start loop](#script-001) — `broadcast hat` — 4 lines · [`.scr`](scripts/001_when_I_receive_Start_loop.scr)
- [002. when I receive Start loop](#script-002) — `broadcast hat` — 13 lines · [`.scr`](scripts/002_when_I_receive_Start_loop.scr)
- [003. when I receive Phase 2](#script-003) — `broadcast hat` — 6 lines · [`.scr`](scripts/003_when_I_receive_Phase_2.scr)

---

<a id="script-001"></a>

### 001. when I receive Start loop

Category: `broadcast hat` · Root block ID: `y5bVR4o)a~uFN1nnYcw|` · [Open `.scr`](scripts/001_when_I_receive_Start_loop.scr)

```text
# Target: loop controller (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive Start loop
# Root Scratch block ID: y5bVR4o)a~uFN1nnYcw|
# Workspace position: (x=296, y=-3)
# Code blocks in script: 5 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start loop"
wait until (`Putted characters` = 0)
stop other scripts in sprite
stop all sounds
```

---

<a id="script-002"></a>

### 002. when I receive Start loop

Category: `broadcast hat` · Root block ID: `cSPk?^E-AURYobT9UvxS` · [Open `.scr`](scripts/002_when_I_receive_Start_loop.scr)

```text
# Target: loop controller (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Start loop
# Root Scratch block ID: cSPk?^E-AURYobT9UvxS
# Workspace position: (x=-474, y=51)
# Code blocks in script: 22 | body lines: 13
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start loop"
forever:
    if ((not (`Putted characters` = 0)) or (`Auto mode` = 1)) then:
        wait (1) seconds
        repeat until (`Putted characters` = 0):
            if (not (`Putted characters` = 0)) then:
                reset timer
                broadcast ("Loop 1")
                wait (`Delay`) seconds
            if (not (`Putted characters` = 0)) then:
                reset timer
                broadcast ("Loop 2")
                wait (`Delay`) seconds
```

---

<a id="script-003"></a>

### 003. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `|7RI__}-(6fNCp*K,q12` · [Open `.scr`](scripts/003_when_I_receive_Phase_2.scr)

```text
# Target: loop controller (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: |7RI__}-(6fNCp*K,q12
# Workspace position: (x=298, y=267)
# Code blocks in script: 6 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
reset timer
stop other scripts in sprite
stop all sounds
wait (2) seconds
broadcast ("Start loop")
```
