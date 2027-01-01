# All scripts — Mr. Tree

Target folder: [`13-Mr._Tree/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Stuff %s](#script-001) — `custom block definition` — 8 lines · [`.scr`](scripts/001_define_Stuff_arg.scr)
- [002. define function](#script-002) — `custom block definition` — 3 lines · [`.scr`](scripts/002_define_function.scr)
- [003. when I receive Kill someone](#script-003) — `broadcast hat` — 3 lines · [`.scr`](scripts/003_when_I_receive_Kill_someone.scr)
- [004. when I receive Phase 2](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Phase_2.scr)
- [005. define Switch Costume %s](#script-005) — `custom block definition` — 9 lines · [`.scr`](scripts/005_define_Switch_Costume_arg.scr)
- [006. when green flag clicked](#script-006) — `green-flag hat` — 2 lines · [`.scr`](scripts/006_when_green_flag_clicked.scr)
- [007. when I receive Start Polo](#script-007) — `broadcast hat` — 18 lines · [`.scr`](scripts/007_when_I_receive_Start_Polo.scr)
- [008. define play loop %s](#script-008) — `custom block definition` — 6 lines · [`.scr`](scripts/008_define_play_loop_arg.scr)
- [009. define same](#script-009) — `custom block definition` — 26 lines · [`.scr`](scripts/009_define_same.scr)
- [010. when I receive Start Polo](#script-010) — `broadcast hat` — 25 lines · [`.scr`](scripts/010_when_I_receive_Start_Polo.scr)
- [011. define loop stuff %s](#script-011) — `custom block definition` — 7 lines · [`.scr`](scripts/011_define_loop_stuff_arg.scr)
- [012. when I receive Loop 1](#script-012) — `broadcast hat` — 2 lines · [`.scr`](scripts/012_when_I_receive_Loop_1.scr)
- [013. when I receive Loop 2](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_2.scr)
- [014. when this sprite clicked](#script-014) — `click hat` — 2 lines · [`.scr`](scripts/014_when_this_sprite_clicked.scr)
- [015. when I receive Restart](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Restart.scr)
- [016. define go down](#script-016) — `custom block definition` — 16 lines · [`.scr`](scripts/016_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define Stuff %s

Category: `custom block definition` · Root block ID: `wp|pDh1g#NKdfy=tCP{s` · [Open `.scr`](scripts/001_define_Stuff_arg.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 001 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: wp|pDh1g#NKdfy=tCP{s
# Workspace position: (x=996, y=-226)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`) = 0) then:
        set volume to (0) %
        set brightness effect to (-35)
    else:
        set brightness effect to (0)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-002"></a>

### 002. define function

Category: `custom block definition` · Root block ID: `G[TqyLiiyp}!LW%mQ|!`` · [Open `.scr`](scripts/002_define_function.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 002 | custom block definition
# Entry: define function
# Root Scratch block ID: G[TqyLiiyp}!LW%mQ|!`
# Workspace position: (x=58, y=-201)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-003"></a>

### 003. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `lD4Irv]+0R2C#:nu;.Tj` · [Open `.scr`](scripts/003_when_I_receive_Kill_someone.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: lD4Irv]+0R2C#:nu;.Tj
# Workspace position: (x=-442, y=15)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`) then:
    go down
```

---

<a id="script-004"></a>

### 004. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `zcCNBe?F/xErvYB*}OAI` · [Open `.scr`](scripts/004_when_I_receive_Phase_2.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: zcCNBe?F/xErvYB*}OAI
# Workspace position: (x=44, y=44)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-005"></a>

### 005. define Switch Costume %s

Category: `custom block definition` · Root block ID: `az1Siw^v)W^sFp7PF]v5` · [Open `.scr`](scripts/005_define_Switch_Costume_arg.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 005 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: az1Siw^v)W^sFp7PF]v5
# Workspace position: (x=1722, y=54)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`) = 1) then:
        switch costume to (arg(cos))
    else:
        if (`Freeze Muted Polos?` = 1) then:
            if (`phase` = 2) then:
                switch costume to ("idle2")
            else:
                switch costume to ("idle")
```

---

<a id="script-006"></a>

### 006. when green flag clicked

Category: `green-flag hat` · Root block ID: `HU` · [Open `.scr`](scripts/006_when_green_flag_clicked.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 006 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: HU
# Workspace position: (x=48, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-007"></a>

### 007. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `HW` · [Open `.scr`](scripts/007_when_I_receive_Start_Polo.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: HW
# Workspace position: (x=48, y=240)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 13) then:
    set `MuteEnable` to (0)
    set `Polo Im On RN` to (`Polo number`)
    go to (join("Polo ", `Polo number`))
    change y by (-3)
    if (`phase` = 2) then:
        switch costume to ("idle2")
    else:
        switch costume to ("idle")
    go to back layer
    go forward (`Polo number` + 7) layers
    show
    repeat (3) times:
        change y by (2)
    repeat (2) times:
        change y by (-1)
    replace item (13) of @Characters with (1)
```

---

<a id="script-008"></a>

### 008. define play loop %s

Category: `custom block definition` · Root block ID: `oJ` · [Open `.scr`](scripts/008_define_play_loop_arg.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 008 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: oJ
# Workspace position: (x=569, y=327)
# Code blocks in script: 12 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        same
    if (arg(loop) = 2) then:
        same
```

---

<a id="script-009"></a>

### 009. define same

Category: `custom block definition` · Root block ID: `3Ldlp:LgZAgEq[XiyTKr` · [Open `.scr`](scripts/009_define_same.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 009 | custom block definition
# Entry: define same
# Root Scratch block ID: 3Ldlp:LgZAgEq[XiyTKr
# Workspace position: (x=1069, y=673)
# Code blocks in script: 27 | body lines: 26
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same
    repeat (2) times:
        Switch Costume ("anim")
        wait (0) seconds
        repeat (12) times:
            Switch Costume ("anim2")
            wait (0) seconds
            Switch Costume ("anim3")
            wait (0) seconds
        Switch Costume ("anim4")
        wait (0) seconds
        repeat (6) times:
            Switch Costume ("anim5")
            wait (0) seconds
            Switch Costume ("anim6")
            wait (0) seconds
        repeat (3) times:
            Switch Costume ("anim7")
            wait (0) seconds
            Switch Costume ("anim8")
            wait (0) seconds
        repeat (3) times:
            Switch Costume ("anim5")
            wait (0) seconds
            Switch Costume ("anim6")
            wait (0) seconds
```

---

<a id="script-010"></a>

### 010. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `xgJ~T8jrjHs1Q7HkNJwc` · [Open `.scr`](scripts/010_when_I_receive_Start_Polo.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: xgJ~T8jrjHs1Q7HkNJwc
# Workspace position: (x=1576, y=963)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 13) = 1) and (`MuteEnable` = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`) = 0) then:
            set volume to (0) %
            set brightness effect to (-35)
            if (`Freeze Muted Polos?` = 1) then:
                if (`phase` = 2) then:
                    switch costume to ("idle2")
                else:
                    switch costume to ("idle")
        else:
            set brightness effect to (0)
            set volume to (100) %
    else:
        set volume to (0) %
        if (item(@("Enabled List"), `Polo Im On RN`) = 0) then:
            set brightness effect to (-35)
            if (`Freeze Muted Polos?` = 1) then:
                if (`phase` = 2) then:
                    switch costume to ("idle2")
                else:
                    switch costume to ("idle")
        else:
            set brightness effect to (0)
```

---

<a id="script-011"></a>

### 011. define loop stuff %s

Category: `custom block definition` · Root block ID: `qdjRdhOyt0?}SK)?e_Tk` · [Open `.scr`](scripts/011_define_loop_stuff_arg.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 011 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: qdjRdhOyt0?}SK)?e_Tk
# Workspace position: (x=-506, y=1059)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 13) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-012"></a>

### 012. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `H*` · [Open `.scr`](scripts/012_when_I_receive_Loop_1.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: H*
# Workspace position: (x=64, y=1332)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-013"></a>

### 013. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `H-` · [Open `.scr`](scripts/013_when_I_receive_Loop_2.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: H-
# Workspace position: (x=358, y=1340)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-014"></a>

### 014. when this sprite clicked

Category: `click hat` · Root block ID: `H!` · [Open `.scr`](scripts/014_when_this_sprite_clicked.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 014 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: H!
# Workspace position: (x=30, y=1544)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-015"></a>

### 015. when I receive Restart

Category: `broadcast hat` · Root block ID: `H%` · [Open `.scr`](scripts/015_when_I_receive_Restart.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: H%
# Workspace position: (x=48, y=1768)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-016"></a>

### 016. define go down

Category: `custom block definition` · Root block ID: `oS` · [Open `.scr`](scripts/016_define_go_down.scr)

```text
# Target: Mr. Tree (Sprite)
# Script 016 | custom block definition
# Entry: define go down
# Root Scratch block ID: oS
# Workspace position: (x=48, y=2024)
# Code blocks in script: 24 | body lines: 16
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define go down
    function
    if (timer > (`Delay` - 1)) then:
        wait until (timer < 1)
    stop other scripts in sprite
    if (`phase` = 2) then:
        switch costume to ("idle2")
    else:
        switch costume to ("idle")
    set volume to (0) %
    set `Graphics` to (0)
    replace item (13) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```
