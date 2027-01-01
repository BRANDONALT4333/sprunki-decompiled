# All scripts — Lime (OWAKCX)

Target folder: [`09-Lime_OWAKCX/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define function](#script-001) — `custom block definition` — 3 lines · [`.scr`](scripts/001_define_function.scr)
- [002. when I receive Kill someone](#script-002) — `broadcast hat` — 3 lines · [`.scr`](scripts/002_when_I_receive_Kill_someone.scr)
- [003. when green flag clicked](#script-003) — `green-flag hat` — 2 lines · [`.scr`](scripts/003_when_green_flag_clicked.scr)
- [004. define Switch Costume %s](#script-004) — `custom block definition` — 9 lines · [`.scr`](scripts/004_define_Switch_Costume_arg.scr)
- [005. define Stuff %s](#script-005) — `custom block definition` — 8 lines · [`.scr`](scripts/005_define_Stuff_arg.scr)
- [006. when I receive Start Polo](#script-006) — `broadcast hat` — 18 lines · [`.scr`](scripts/006_when_I_receive_Start_Polo.scr)
- [007. when I receive Phase 2](#script-007) — `broadcast hat` — 3 lines · [`.scr`](scripts/007_when_I_receive_Phase_2.scr)
- [008. define play loop %s](#script-008) — `custom block definition` — 48 lines · [`.scr`](scripts/008_define_play_loop_arg.scr)
- [009. when I receive Start Polo](#script-009) — `broadcast hat` — 25 lines · [`.scr`](scripts/009_when_I_receive_Start_Polo.scr)
- [010. define loop stuff %s](#script-010) — `custom block definition` — 7 lines · [`.scr`](scripts/010_define_loop_stuff_arg.scr)
- [011. when I receive Loop 2](#script-011) — `broadcast hat` — 2 lines · [`.scr`](scripts/011_when_I_receive_Loop_2.scr)
- [012. when I receive Loop 1](#script-012) — `broadcast hat` — 2 lines · [`.scr`](scripts/012_when_I_receive_Loop_1.scr)
- [013. define twitchin %s](#script-013) — `custom block definition` — 6 lines · [`.scr`](scripts/013_define_twitchin_arg.scr)
- [014. when this sprite clicked](#script-014) — `click hat` — 2 lines · [`.scr`](scripts/014_when_this_sprite_clicked.scr)
- [015. when I receive Restart](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Restart.scr)
- [016. define go down](#script-016) — `custom block definition` — 16 lines · [`.scr`](scripts/016_define_go_down.scr)
- [017. stack procedures_call](#script-017) — `top-level stack (no event hat)` — 2 lines · [`.scr`](scripts/017_stack_procedures_call.scr)

---

<a id="script-001"></a>

### 001. define function

Category: `custom block definition` · Root block ID: `rHfui;(6e/wE{@RqA2v]` · [Open `.scr`](scripts/001_define_function.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 001 | custom block definition
# Entry: define function
# Root Scratch block ID: rHfui;(6e/wE{@RqA2v]
# Workspace position: (x=596, y=-46)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-002"></a>

### 002. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `Ry4vSJghaG;+6-ZJauWd` · [Open `.scr`](scripts/002_when_I_receive_Kill_someone.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: Ry4vSJghaG;+6-ZJauWd
# Workspace position: (x=192, y=9)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`) then:
    go down
```

---

<a id="script-003"></a>

### 003. when green flag clicked

Category: `green-flag hat` · Root block ID: `F|` · [Open `.scr`](scripts/003_when_green_flag_clicked.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 003 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: F|
# Workspace position: (x=48, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-004"></a>

### 004. define Switch Costume %s

Category: `custom block definition` · Root block ID: `Bb%YELy-2+`xzkQ]b:8@` · [Open `.scr`](scripts/004_define_Switch_Costume_arg.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 004 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: Bb%YELy-2+`xzkQ]b:8@
# Workspace position: (x=1933, y=94)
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

<a id="script-005"></a>

### 005. define Stuff %s

Category: `custom block definition` · Root block ID: `?kKv(:bPTp7/.Igl0d/{` · [Open `.scr`](scripts/005_define_Stuff_arg.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 005 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: ?kKv(:bPTp7/.Igl0d/{
# Workspace position: (x=1290, y=159)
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

<a id="script-006"></a>

### 006. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `F~` · [Open `.scr`](scripts/006_when_I_receive_Start_Polo.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: F~
# Workspace position: (x=48, y=240)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 9) then:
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
    replace item (9) of @Characters with (1)
```

---

<a id="script-007"></a>

### 007. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `yYSsCYotp9ak8_(z:@C9` · [Open `.scr`](scripts/007_when_I_receive_Phase_2.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: yYSsCYotp9ak8_(z:@C9
# Workspace position: (x=-296, y=242)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-008"></a>

### 008. define play loop %s

Category: `custom block definition` · Root block ID: `nP` · [Open `.scr`](scripts/008_define_play_loop_arg.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 008 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: nP
# Workspace position: (x=563, y=255)
# Code blocks in script: 58 | body lines: 48
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (2) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("idle")
        wait (0.1) seconds
    if (arg(loop) = 2) then:
        Switch Costume ("idle")
        wait (3.6) seconds
        Switch Costume ("anim6")
        wait (0.2) seconds
        Switch Costume ("anim7")
        wait (0.2) seconds
        Switch Costume ("anim8")
        wait (0.2) seconds
        Switch Costume ("anim9")
        wait (0.2) seconds
        Switch Costume ("anim10")
    if (arg(loop) = 3) then:
        twitchin (1)
        twitchin (2)
        twitchin (3)
        twitchin (4)
        twitchin (5)
        twitchin (6)
        twitchin (7)
        twitchin (8)
        repeat (4) times:
            Switch Costume ("anim???9")
            wait (0) seconds
            Switch Costume ("idle2")
            wait (0) seconds
        repeat (4) times:
            Switch Costume ("anim???10")
            wait (0) seconds
            Switch Costume ("idle2")
            wait (0) seconds
    if (arg(loop) = 4) then:
        Switch Costume ("idle2")
```

---

<a id="script-009"></a>

### 009. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `Y[f)e5VN^:^:I{F]=ZG_` · [Open `.scr`](scripts/009_when_I_receive_Start_Polo.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: Y[f)e5VN^:^:I{F]=ZG_
# Workspace position: (x=1482, y=757)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 9) = 1) and (`MuteEnable` = 1)) then:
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

Category: `custom block definition` · Root block ID: `EnL(R^rmh?:^W5Lg:vF@` · [Open `.scr`](scripts/010_define_loop_stuff_arg.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 010 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: EnL(R^rmh?:^W5Lg:vF@
# Workspace position: (x=-548, y=1046)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 9) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-011"></a>

### 011. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `Gv` · [Open `.scr`](scripts/011_when_I_receive_Loop_2.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: Gv
# Workspace position: (x=192, y=1340)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-012"></a>

### 012. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `Gs` · [Open `.scr`](scripts/012_when_I_receive_Loop_1.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: Gs
# Workspace position: (x=-38, y=1341)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-013"></a>

### 013. define twitchin %s

Category: `custom block definition` · Root block ID: `khWx+rasw5oDnzWN~~87` · [Open `.scr`](scripts/013_define_twitchin_arg.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 013 | custom block definition
# Entry: define twitchin %s
# Root Scratch block ID: khWx+rasw5oDnzWN~~87
# Workspace position: (x=932, y=1591)
# Code blocks in script: 12 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define twitchin (costume)
    repeat (4) times:
        Switch Costume (join("anim???", arg(costume)))
        wait (0) seconds
        Switch Costume (join("anim???", (arg(costume) + 2)))
        wait (0) seconds
```

---

<a id="script-014"></a>

### 014. when this sprite clicked

Category: `click hat` · Root block ID: `Gn` · [Open `.scr`](scripts/014_when_this_sprite_clicked.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 014 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: Gn
# Workspace position: (x=48, y=1592)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-015"></a>

### 015. when I receive Restart

Category: `broadcast hat` · Root block ID: `Gp` · [Open `.scr`](scripts/015_when_I_receive_Restart.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: Gp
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

Category: `custom block definition` · Root block ID: `nY` · [Open `.scr`](scripts/016_define_go_down.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 016 | custom block definition
# Entry: define go down
# Root Scratch block ID: nY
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
    replace item (9) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```

---

<a id="script-017"></a>

### 017. stack procedures_call

Category: `top-level stack (no event hat)` · Root block ID: `6VyekmUk-pS_Lm)2L6$q` · [Open `.scr`](scripts/017_stack_procedures_call.scr)

```text
# Target: Lime (OWAKCX) (Sprite)
# Script 017 | top-level stack (no event hat)
# Entry: stack procedures_call
# Root Scratch block ID: 6VyekmUk-pS_Lm)2L6$q
# Workspace position: (x=975, y=2033)
# Code blocks in script: 4 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

Switch Costume (join("anim???", arg(costume)))
wait (0) seconds
```
