# All scripts — Bars

Target folder: [`24-Bars/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive start](#script-001) — `broadcast hat` — 3 lines · [`.scr`](scripts/001_when_I_receive_start.scr)
- [002. when green flag clicked](#script-002) — `green-flag hat` — 41 lines · [`.scr`](scripts/002_when_green_flag_clicked.scr)

---

<a id="script-001"></a>

### 001. when I receive start

Category: `broadcast hat` · Root block ID: `N?` · [Open `.scr`](scripts/001_when_I_receive_start.scr)

```text
# Target: Bars (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive start
# Root Scratch block ID: N?
# Workspace position: (x=48, y=64)
# Code blocks in script: 3 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "start"
broadcast ("Layer 1")
show
```

---

<a id="script-002"></a>

### 002. when green flag clicked

Category: `green-flag hat` · Root block ID: `NU` · [Open `.scr`](scripts/002_when_green_flag_clicked.scr)

```text
# Target: Bars (Sprite)
# Script 002 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: NU
# Workspace position: (x=48, y=285)
# Code blocks in script: 54 | body lines: 41
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
go to x=(0) y=(0)
go to front layer
forever:
    if (`Auto mode` = 1) then:
        switch costume to ("Auto")
    else:
        if (`Accent color` = 0) then:
            switch costume to ("No color")
            set color effect to (0)
            if (`Dark mode` = 1) then:
                set brightness effect to (-95)
            else:
                set brightness effect to (0)
        else:
            switch costume to ("Color")
            if (`Dark mode` = 1) then:
                set brightness effect to (-85)
                if (`Accent color` = 1) then:
                    set color effect to (0)
                if (`Accent color` = 2) then:
                    set color effect to (31)
                if (`Accent color` = 3) then:
                    set color effect to (40)
                if (`Accent color` = 4) then:
                    set color effect to (105)
                if (`Accent color` = 5) then:
                    set color effect to (165)
            else:
                set brightness effect to (70)
                if (`Accent color` = 1) then:
                    set color effect to (0)
                if (`Accent color` = 2) then:
                    set color effect to (5)
                if (`Accent color` = 3) then:
                    set color effect to (70)
                if (`Accent color` = 4) then:
                    set color effect to (80)
                if (`Accent color` = 5) then:
                    set color effect to (137)
```
