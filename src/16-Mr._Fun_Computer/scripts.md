# All scripts — Mr. Fun Computer

Target folder: [`16-Mr._Fun_Computer/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Switch Costume %s](#script-001) — `custom block definition` — 9 lines · [`.scr`](scripts/001_define_Switch_Costume_arg.scr)
- [002. define function](#script-002) — `custom block definition` — 3 lines · [`.scr`](scripts/002_define_function.scr)
- [003. when I receive Phase 2](#script-003) — `broadcast hat` — 3 lines · [`.scr`](scripts/003_when_I_receive_Phase_2.scr)
- [004. when I receive Kill someone](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Kill_someone.scr)
- [005. when green flag clicked](#script-005) — `green-flag hat` — 2 lines · [`.scr`](scripts/005_when_green_flag_clicked.scr)
- [006. define play loop %s](#script-006) — `custom block definition` — 93 lines · [`.scr`](scripts/006_define_play_loop_arg.scr)
- [007. when I receive Start Polo](#script-007) — `broadcast hat` — 18 lines · [`.scr`](scripts/007_when_I_receive_Start_Polo.scr)
- [008. define Stuff %s](#script-008) — `custom block definition` — 9 lines · [`.scr`](scripts/008_define_Stuff_arg.scr)
- [009. when I receive Start Polo](#script-009) — `broadcast hat` — 25 lines · [`.scr`](scripts/009_when_I_receive_Start_Polo.scr)
- [010. define loop stuff %s](#script-010) — `custom block definition` — 7 lines · [`.scr`](scripts/010_define_loop_stuff_arg.scr)
- [011. when I receive Loop 2](#script-011) — `broadcast hat` — 2 lines · [`.scr`](scripts/011_when_I_receive_Loop_2.scr)
- [012. when I receive Loop 1](#script-012) — `broadcast hat` — 2 lines · [`.scr`](scripts/012_when_I_receive_Loop_1.scr)
- [013. when this sprite clicked](#script-013) — `click hat` — 2 lines · [`.scr`](scripts/013_when_this_sprite_clicked.scr)
- [014. when I receive Restart](#script-014) — `broadcast hat` — 3 lines · [`.scr`](scripts/014_when_I_receive_Restart.scr)
- [015. define go down](#script-015) — `custom block definition` — 16 lines · [`.scr`](scripts/015_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define Switch Costume %s

Category: `custom block definition` · Root block ID: `GuRrOaUMR.r!)Wy{.2q/` · [Open `.scr`](scripts/001_define_Switch_Costume_arg.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 001 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: GuRrOaUMR.r!)Wy{.2q/
# Workspace position: (x=1540, y=-372)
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

<a id="script-002"></a>

### 002. define function

Category: `custom block definition` · Root block ID: `{y`A8qjK*|e@WiG%uRpD` · [Open `.scr`](scripts/002_define_function.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 002 | custom block definition
# Entry: define function
# Root Scratch block ID: {y`A8qjK*|e@WiG%uRpD
# Workspace position: (x=44, y=-147)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-003"></a>

### 003. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `!/u%g=UanIwv8@kQJP?T` · [Open `.scr`](scripts/003_when_I_receive_Phase_2.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: !/u%g=UanIwv8@kQJP?T
# Workspace position: (x=-341, y=32)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-004"></a>

### 004. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `||/1AyDTxm=R-b!@3q9h` · [Open `.scr`](scripts/004_when_I_receive_Kill_someone.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: ||/1AyDTxm=R-b!@3q9h
# Workspace position: (x=44, y=44)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`) then:
    go down
```

---

<a id="script-005"></a>

### 005. when green flag clicked

Category: `green-flag hat` · Root block ID: `I9` · [Open `.scr`](scripts/005_when_green_flag_clicked.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 005 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: I9
# Workspace position: (x=48, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-006"></a>

### 006. define play loop %s

Category: `custom block definition` · Root block ID: `pi` · [Open `.scr`](scripts/006_define_play_loop_arg.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 006 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: pi
# Workspace position: (x=632, y=64)
# Code blocks in script: 103 | body lines: 93
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.8) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.3) seconds
        Switch Costume ("anim5")
        wait (0.3) seconds
        Switch Costume ("anim6")
        wait (0.3) seconds
        Switch Costume ("anim7")
        wait (0.3) seconds
        Switch Costume ("anim8")
        wait (0.3) seconds
        Switch Costume ("anim9")
        wait (0.1) seconds
        Switch Costume ("anim10")
        wait (0.5) seconds
        repeat (2) times:
            Switch Costume ("anim11")
            wait (0.25) seconds
            Switch Costume ("anim12")
            wait (0.25) seconds
        Switch Costume ("anim11")
    if (arg(loop) = 2) then:
        Switch Costume ("anim13")
        wait (0.3) seconds
        Switch Costume ("anim14")
        wait (0.6) seconds
        repeat (2) times:
            Switch Costume ("anim15")
            wait (0.25) seconds
            Switch Costume ("anim16")
            wait (0.25) seconds
        repeat (2) times:
            Switch Costume ("anim11")
            wait (0.25) seconds
            Switch Costume ("anim12")
            wait (0.25) seconds
        Switch Costume ("anim11")
        wait (0.25) seconds
        Switch Costume ("anim17")
        wait (0.55) seconds
        Switch Costume ("anim18")
        wait (0.5) seconds
    if (arg(loop) = 3) then:
        Switch Costume ("anim???")
        wait (1.6) seconds
        Switch Costume ("anim???2")
        wait (1.2) seconds
        Switch Costume ("anim???3")
        wait (0.4) seconds
        Switch Costume ("anim???4")
        wait (1) seconds
        Switch Costume ("anim???5")
        wait (0.3) seconds
        Switch Costume ("anim???6")
        wait (0.4) seconds
        repeat (2) times:
            Switch Costume ("anim???7")
            wait (0.2) seconds
            Switch Costume ("anim???8")
            wait (0.2) seconds
            Switch Costume ("anim???9")
            wait (0.2) seconds
            Switch Costume ("anim???8")
            wait (0.2) seconds
    if (arg(loop) = 4) then:
        Switch Costume ("anim???10")
        wait (0.8) seconds
        Switch Costume ("anim???11")
        wait (0.8) seconds
        Switch Costume ("anim???12")
        wait (0.8) seconds
        Switch Costume ("anim???13")
        wait (0.8) seconds
        repeat (2) times:
            Switch Costume ("anim???14")
            wait (0.4) seconds
            Switch Costume ("anim???15")
            wait (0.2) seconds
            Switch Costume ("anim???16")
            wait (0.2) seconds
        repeat (4) times:
            Switch Costume ("anim???14")
            wait (0.18) seconds
            Switch Costume ("anim???16")
            wait (0.18) seconds
```

---

<a id="script-007"></a>

### 007. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `I#` · [Open `.scr`](scripts/007_when_I_receive_Start_Polo.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: I#
# Workspace position: (x=48, y=240)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 16) then:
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
    replace item (16) of @Characters with (1)
```

---

<a id="script-008"></a>

### 008. define Stuff %s

Category: `custom block definition` · Root block ID: `,9ci7amK;ZJZ*_JSd6LF` · [Open `.scr`](scripts/008_define_Stuff_arg.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 008 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: ,9ci7amK;ZJZ*_JSd6LF
# Workspace position: (x=1536, y=256)
# Code blocks in script: 13 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`) = 0) then:
        switch costume to ("idle")
        set volume to (0) %
        set brightness effect to (-35)
    else:
        set brightness effect to (0)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-009"></a>

### 009. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `^G|1)(~W)_CbO)wwnH0p` · [Open `.scr`](scripts/009_when_I_receive_Start_Polo.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: ^G|1)(~W)_CbO)wwnH0p
# Workspace position: (x=1816, y=1063)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 16) = 1) and (`MuteEnable` = 1)) then:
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

<a id="script-010"></a>

### 010. define loop stuff %s

Category: `custom block definition` · Root block ID: `N.jZ6/G0YBstC=rzI,|~` · [Open `.scr`](scripts/010_define_loop_stuff_arg.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 010 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: N.jZ6/G0YBstC=rzI,|~
# Workspace position: (x=-504, y=1234)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 16) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-011"></a>

### 011. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `I}` · [Open `.scr`](scripts/011_when_I_receive_Loop_2.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: I}
# Workspace position: (x=252, y=1292)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-012"></a>

### 012. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `I`` · [Open `.scr`](scripts/012_when_I_receive_Loop_1.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: I`
# Workspace position: (x=9, y=1298)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-013"></a>

### 013. when this sprite clicked

Category: `click hat` · Root block ID: `I@` · [Open `.scr`](scripts/013_when_this_sprite_clicked.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 013 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: I@
# Workspace position: (x=48, y=1592)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-014"></a>

### 014. when I receive Restart

Category: `broadcast hat` · Root block ID: `I]` · [Open `.scr`](scripts/014_when_I_receive_Restart.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 014 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: I]
# Workspace position: (x=48, y=1768)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-015"></a>

### 015. define go down

Category: `custom block definition` · Root block ID: `pr` · [Open `.scr`](scripts/015_define_go_down.scr)

```text
# Target: Mr. Fun Computer (Sprite)
# Script 015 | custom block definition
# Entry: define go down
# Root Scratch block ID: pr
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
    replace item (16) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```
