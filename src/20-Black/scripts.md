# All scripts — Black?

Target folder: [`20-Black/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Switch Costume %s](#script-001) — `custom block definition` — 6 lines · [`.scr`](scripts/001_define_Switch_Costume_arg.scr)
- [002. define play loop %s](#script-002) — `custom block definition` — 2 lines · [`.scr`](scripts/002_define_play_loop_arg.scr)
- [003. when green flag clicked](#script-003) — `green-flag hat` — 2 lines · [`.scr`](scripts/003_when_green_flag_clicked.scr)
- [004. when I receive Kill someone](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Kill_someone.scr)
- [005. define function](#script-005) — `custom block definition` — 3 lines · [`.scr`](scripts/005_define_function.scr)
- [006. when I receive Start Polo](#script-006) — `broadcast hat` — 19 lines · [`.scr`](scripts/006_when_I_receive_Start_Polo.scr)
- [007. when I receive Start Polo](#script-007) — `broadcast hat` — 21 lines · [`.scr`](scripts/007_when_I_receive_Start_Polo.scr)
- [008. when I receive Loop 1](#script-008) — `broadcast hat` — 4 lines · [`.scr`](scripts/008_when_I_receive_Loop_1.scr)
- [009. when I receive Loop 2](#script-009) — `broadcast hat` — 4 lines · [`.scr`](scripts/009_when_I_receive_Loop_2.scr)
- [010. define Stuff %s](#script-010) — `custom block definition` — 8 lines · [`.scr`](scripts/010_define_Stuff_arg.scr)
- [011. when this sprite clicked](#script-011) — `click hat` — 2 lines · [`.scr`](scripts/011_when_this_sprite_clicked.scr)
- [012. when I receive Restart](#script-012) — `broadcast hat` — 3 lines · [`.scr`](scripts/012_when_I_receive_Restart.scr)
- [013. define go down](#script-013) — `custom block definition` — 13 lines · [`.scr`](scripts/013_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define Switch Costume %s

Category: `custom block definition` · Root block ID: `~fNo0hF])Fa.yHB@pnJ%` · [Open `.scr`](scripts/001_define_Switch_Costume_arg.scr)

```text
# Target: Black? (Sprite)
# Script 001 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: ~fNo0hF])Fa.yHB@pnJ%
# Workspace position: (x=1669, y=-397)
# Code blocks in script: 11 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`) = 1) then:
        switch costume to (arg(cos))
    else:
        if (`Freeze Muted Polos?` = 1) then:
            switch costume to ("idle")
```

---

<a id="script-002"></a>

### 002. define play loop %s

Category: `custom block definition` · Root block ID: `qb` · [Open `.scr`](scripts/002_define_play_loop_arg.scr)

```text
# Target: Black? (Sprite)
# Script 002 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: qb
# Workspace position: (x=639, y=-47)
# Code blocks in script: 4 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
```

---

<a id="script-003"></a>

### 003. when green flag clicked

Category: `green-flag hat` · Root block ID: `Kx` · [Open `.scr`](scripts/003_when_green_flag_clicked.scr)

```text
# Target: Black? (Sprite)
# Script 003 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Kx
# Workspace position: (x=-173, y=-3)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-004"></a>

### 004. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `xyR#].}oX(`@al[@EZKK` · [Open `.scr`](scripts/004_when_I_receive_Kill_someone.scr)

```text
# Target: Black? (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: xyR#].}oX(`@al[@EZKK
# Workspace position: (x=41, y=0)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`) then:
    go down
```

---

<a id="script-005"></a>

### 005. define function

Category: `custom block definition` · Root block ID: `DR=yA*2!H!9a!X?dVq,Z` · [Open `.scr`](scripts/005_define_function.scr)

```text
# Target: Black? (Sprite)
# Script 005 | custom block definition
# Entry: define function
# Root Scratch block ID: DR=yA*2!H!9a!X?dVq,Z
# Workspace position: (x=1458, y=3)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-006"></a>

### 006. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `v^)Xz@nB{?+)KJiD-mp(` · [Open `.scr`](scripts/006_when_I_receive_Start_Polo.scr)

```text
# Target: Black? (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: v^)Xz@nB{?+)KJiD-mp(
# Workspace position: (x=1682, y=204)
# Code blocks in script: 28 | body lines: 19
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 20) = 1) and (`MuteEnable` = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`) = 0) then:
            set volume to (0) %
            set brightness effect to (-85)
            if (`Freeze Muted Polos?` = 1) then:
                switch costume to ("idle")
        else:
            set brightness effect to (-50)
            set volume to (100) %
    else:
        set volume to (0) %
        if (item(@("Enabled List"), `Polo Im On RN`) = 0) then:
            set brightness effect to (-85)
            if (`Freeze Muted Polos?` = 1) then:
                switch costume to ("idle")
        else:
            set brightness effect to (-50)
```

---

<a id="script-007"></a>

### 007. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `Kz` · [Open `.scr`](scripts/007_when_I_receive_Start_Polo.scr)

```text
# Target: Black? (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: Kz
# Workspace position: (x=48, y=240)
# Code blocks in script: 25 | body lines: 21
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 20) then:
    set `MuteEnable` to (0)
    set `Polo Im On RN` to (`Polo number`)
    go to (join("Polo ", `Polo number`))
    change y by (-3)
    switch costume to ("idle")
    go to back layer
    go forward (`Polo number` + 7) layers
    show
    if (`phase` = 1) then:
        set `phase` to (2)
        broadcast ("Phase 2")
        wait (2) seconds
        replace item (20) of @Characters with (1)
    else:
        repeat (3) times:
            change y by (2)
        repeat (2) times:
            change y by (-1)
        replace item (20) of @Characters with (1)
```

---

<a id="script-008"></a>

### 008. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `KS` · [Open `.scr`](scripts/008_when_I_receive_Loop_1.scr)

```text
# Target: Black? (Sprite)
# Script 008 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: KS
# Workspace position: (x=677, y=746)
# Code blocks in script: 6 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
if (item(@Characters, 20) = 1) then:
    set `MuteEnable` to (1)
    play loop (1)
```

---

<a id="script-009"></a>

### 009. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `KV` · [Open `.scr`](scripts/009_when_I_receive_Loop_2.scr)

```text
# Target: Black? (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: KV
# Workspace position: (x=675, y=1092)
# Code blocks in script: 6 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
if (item(@Characters, 20) = 1) then:
    set `MuteEnable` to (1)
    play loop (2)
```

---

<a id="script-010"></a>

### 010. define Stuff %s

Category: `custom block definition` · Root block ID: `XvM`7iKQ1`I%lu)yQH^e` · [Open `.scr`](scripts/010_define_Stuff_arg.scr)

```text
# Target: Black? (Sprite)
# Script 010 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: XvM`7iKQ1`I%lu)yQH^e
# Workspace position: (x=1625, y=1362)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`) = 0) then:
        set volume to (0) %
        set brightness effect to (-85)
    else:
        set brightness effect to (-50)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-011"></a>

### 011. when this sprite clicked

Category: `click hat` · Root block ID: `KN` · [Open `.scr`](scripts/011_when_this_sprite_clicked.scr)

```text
# Target: Black? (Sprite)
# Script 011 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: KN
# Workspace position: (x=48, y=1592)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-012"></a>

### 012. when I receive Restart

Category: `broadcast hat` · Root block ID: `KP` · [Open `.scr`](scripts/012_when_I_receive_Restart.scr)

```text
# Target: Black? (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: KP
# Workspace position: (x=48, y=1768)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-013"></a>

### 013. define go down

Category: `custom block definition` · Root block ID: `qk` · [Open `.scr`](scripts/013_define_go_down.scr)

```text
# Target: Black? (Sprite)
# Script 013 | custom block definition
# Entry: define go down
# Root Scratch block ID: qk
# Workspace position: (x=48, y=2024)
# Code blocks in script: 20 | body lines: 13
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define go down
    function
    if (timer > (`Delay` - 1)) then:
        wait until (timer < 1)
    stop other scripts in sprite
    switch costume to ("idle")
    set volume to (0) %
    set `Graphics` to (0)
    replace item (20) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```
