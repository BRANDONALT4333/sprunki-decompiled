# All scripts — Polo 6

Target folder: [`36-Polo_6/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when green flag clicked](#script-001) — `green-flag hat` — 3 lines · [`.scr`](scripts/001_when_green_flag_clicked.scr)
- [002. when green flag clicked](#script-002) — `green-flag hat` — 9 lines · [`.scr`](scripts/002_when_green_flag_clicked.scr)
- [003. define Restart Polo](#script-003) — `custom block definition` — 26 lines · [`.scr`](scripts/003_define_Restart_Polo.scr)
- [004. when I receive Restart](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Restart.scr)
- [005. when green flag clicked](#script-005) — `green-flag hat` — 6 lines · [`.scr`](scripts/005_when_green_flag_clicked.scr)
- [006. when I receive Phase 2](#script-006) — `broadcast hat` — 2 lines · [`.scr`](scripts/006_when_I_receive_Phase_2.scr)
- [007. define Go up](#script-007) — `custom block definition` — 5 lines · [`.scr`](scripts/007_define_Go_up.scr)
- [008. define eye animation %s](#script-008) — `custom block definition` — 60 lines · [`.scr`](scripts/008_define_eye_animation_arg.scr)
- [009. when I receive home](#script-009) — `broadcast hat` — 2 lines · [`.scr`](scripts/009_when_I_receive_home.scr)

---

<a id="script-001"></a>

### 001. when green flag clicked

Category: `green-flag hat` · Root block ID: `U,` · [Open `.scr`](scripts/001_when_green_flag_clicked.scr)

```text
# Target: Polo 6 (Sprite)
# Script 001 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: U,
# Workspace position: (x=20, y=20)
# Code blocks in script: 3 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
wait (0.2) seconds
go to back layer
```

---

<a id="script-002"></a>

### 002. when green flag clicked

Category: `green-flag hat` · Root block ID: `UA` · [Open `.scr`](scripts/002_when_green_flag_clicked.scr)

```text
# Target: Polo 6 (Sprite)
# Script 002 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: UA
# Workspace position: (x=20, y=220)
# Code blocks in script: 147 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
forever:
    if ((((((((((((((((((((touching?("Orange (Oren)") and (distance_to("Orange (Oren)") < 10)) or (touching?("Red (Raddy)") and (distance_to("Red (Raddy)") < 10))) or (touching?("Silver (Clukr)") and (distance_to("Silver (Clukr)") < 10))) or (touching?("Fun Bot") and (distance_to("Fun Bot") < 10))) or (touching?("Green (Vineria)") and (distance_to("Green (Vineria)") < 10))) or (touching?("Gray (Gray)") and (distance_to("Gray (Gray)") < 10))) or (touching?("Brown (brud)") and (distance_to("Brown (brud)") < 10))) or (touching?("Gold (Garnold)") and (distance_to("Gold (Garnold)") < 10))) or (touching?("Lime (OWAKCX)") and (distance_to("Lime (OWAKCX)") < 10))) or (touching?("Sky blue (Sky)") and (distance_to("Sky blue (Sky)") < 10))) or (touching?("Mr. Sun") and (distance_to("Mr. Sun") < 10))) or (touching?("Purple (Durple)") and (distance_to("Purple (Durple)") < 10))) or (touching?("Mr. Tree") and (distance_to("Mr. Tree") < 10))) or (touching?("Yellow (Simon)") and (distance_to("Yellow (Simon)") < 10))) or (touching?("Tan (Tunner)") and (distance_to("Tan (Tunner)") < 10))) or (touching?("Mr. Fun Computer") and (distance_to("Mr. Fun Computer") < 10))) or (touching?("White (Wenda)") and (distance_to("White (Wenda)") < 10))) or (touching?("Pink (Pinki)") and (distance_to("Pink (Pinki)") < 10))) or (touching?("Blue (Jevin)") and (distance_to("Blue (Jevin)") < 10))) or (touching?("Black?") and (distance_to("Black?") < 10))) then:
        set `Is active?` to (1)
        replace item (6) of @Polos with (1)
    else:
        set `Is active?` to (0)
        replace item (6) of @Polos with (0)
```

---

<a id="script-003"></a>

### 003. define Restart Polo

Category: `custom block definition` · Root block ID: `zn` · [Open `.scr`](scripts/003_define_Restart_Polo.scr)

```text
# Target: Polo 6 (Sprite)
# Script 003 | custom block definition
# Entry: define Restart Polo
# Root Scratch block ID: zn
# Workspace position: (x=290, y=883)
# Code blocks in script: 44 | body lines: 26
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Restart Polo
    go to x=(130) y=(-100)
    if (`phase` = 2) then:
        switch costume to ("13")
    else:
        switch costume to ("0")
    set size to (55) %
    set ghost effect to (0)
    show
    Go up
    repeat until (`Is active?` = 1):
        if ((touching?(mouse-pointer) and (mouse y > -45)) and (mouse down? and (`Icon taken?` = 1))) then:
            if (`phase` = 2) then:
                switch costume to ("14")
            else:
                switch costume to ("1")
        else:
            if (`Animation playing` = 0) then:
                if (`phase` = 2) then:
                    switch costume to ("13")
                else:
                    switch costume to ("0")
    set ghost effect to (100)
    wait until (`Is active?` = 0)
    wait (0.35) seconds
    Restart Polo
```

---

<a id="script-004"></a>

### 004. when I receive Restart

Category: `broadcast hat` · Root block ID: `Uj` · [Open `.scr`](scripts/004_when_I_receive_Restart.scr)

```text
# Target: Polo 6 (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: Uj
# Workspace position: (x=20, y=900)
# Code blocks in script: 3 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
wait (0.35) seconds
Restart Polo
```

---

<a id="script-005"></a>

### 005. when green flag clicked

Category: `green-flag hat` · Root block ID: `Vx` · [Open `.scr`](scripts/005_when_green_flag_clicked.scr)

```text
# Target: Polo 6 (Sprite)
# Script 005 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Vx
# Workspace position: (x=484, y=2339)
# Code blocks in script: 13 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
repeat until (`phase` = 2):
    if ((`Is active?` = 0) and (`Icon taken?` = 0)) then:
        wait (random(1, 10)) seconds
        if (`phase` = 1) then:
            eye animation (random(1, 5))
```

---

<a id="script-006"></a>

### 006. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `O@PM=Ub}5Q0(@|2}v9D5` · [Open `.scr`](scripts/006_when_I_receive_Phase_2.scr)

```text
# Target: Polo 6 (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: O@PM=Ub}5Q0(@|2}v9D5
# Workspace position: (x=1140, y=2349)
# Code blocks in script: 3 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
switch costume to ("13")
```

---

<a id="script-007"></a>

### 007. define Go up

Category: `custom block definition` · Root block ID: `zk` · [Open `.scr`](scripts/007_define_Go_up.scr)

```text
# Target: Polo 6 (Sprite)
# Script 007 | custom block definition
# Entry: define Go up
# Root Scratch block ID: zk
# Workspace position: (x=20, y=2460)
# Code blocks in script: 7 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Go up
    repeat (5) times:
        change y by (random(19.5, 26.7))
    repeat (3) times:
        change y by (-3)
```

---

<a id="script-008"></a>

### 008. define eye animation %s

Category: `custom block definition` · Root block ID: `Ad` · [Open `.scr`](scripts/008_define_eye_animation_arg.scr)

```text
# Target: Polo 6 (Sprite)
# Script 008 | custom block definition
# Entry: define eye animation %s
# Root Scratch block ID: Ad
# Workspace position: (x=20, y=2820)
# Code blocks in script: 109 | body lines: 60
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define eye animation (eye animation)
    set `Animation playing` to (1)
    if (not ((touching?(mouse-pointer) and (mouse y > -45)) and (mouse down? and (`Icon taken?` = 1)))) then:
        if (arg(eye animation) = 1) then:
            switch costume to ("2")
            wait (0.04) seconds
            switch costume to ("3")
            wait (0.04) seconds
            switch costume to ("2")
            wait (0.04) seconds
            switch costume to ("0")
        if (arg(eye animation) = 2) then:
            switch costume to ("10")
            wait (0.6) seconds
            switch costume to ("3")
            wait (0.04) seconds
            switch costume to ("2")
            wait (0.04) seconds
            switch costume to ("10")
            wait (0.08) seconds
            switch costume to ("3")
            wait (0.07) seconds
            switch costume to ("10")
            wait (0.5) seconds
            switch costume to ("0")
        if (arg(eye animation) = 3) then:
            switch costume to ("10")
            wait (0.4) seconds
            switch costume to ("11")
            wait (0.4) seconds
            switch costume to ("2")
            wait (0.04) seconds
            switch costume to ("3")
            wait (0.04) seconds
            switch costume to ("2")
            wait (0.04) seconds
            switch costume to ("0")
        if (arg(eye animation) = 4) then:
            switch costume to ("4")
            wait (0.04) seconds
            switch costume to ("5")
            wait (0.04) seconds
            switch costume to ("4")
            wait (0.04) seconds
            switch costume to ("0")
        if (arg(eye animation) = 5) then:
            switch costume to ("4")
            wait (0.04) seconds
            switch costume to ("5")
            wait (0.04) seconds
            switch costume to ("6")
            wait (0.04) seconds
            switch costume to ("7")
            wait (0.04) seconds
            switch costume to ("8")
            wait (0.04) seconds
            switch costume to ("9")
            wait (0.04) seconds
            switch costume to ("0")
    set `Animation playing` to (0)
```

---

<a id="script-009"></a>

### 009. when I receive home

Category: `broadcast hat` · Root block ID: `VC` · [Open `.scr`](scripts/009_when_I_receive_home.scr)

```text
# Target: Polo 6 (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive home
# Root Scratch block ID: VC
# Workspace position: (x=20, y=6060)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "home"
hide
```
