# All scripts — Gray (Gray)

Target folder: [`06-Gray_Gray/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Switch Costume %s](#script-001) — `custom block definition` — 8 lines · [`.scr`](scripts/001_define_Switch_Costume_arg.scr)
- [002. define function](#script-002) — `custom block definition` — 3 lines · [`.scr`](scripts/002_define_function.scr)
- [003. define Stuff %s](#script-003) — `custom block definition` — 8 lines · [`.scr`](scripts/003_define_Stuff_arg.scr)
- [004. when I receive Kill someone](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Kill_someone.scr)
- [005. when I receive Phase 2](#script-005) — `broadcast hat` — 3 lines · [`.scr`](scripts/005_when_I_receive_Phase_2.scr)
- [006. when green flag clicked](#script-006) — `green-flag hat` — 2 lines · [`.scr`](scripts/006_when_green_flag_clicked.scr)
- [007. when I receive Start Polo](#script-007) — `broadcast hat` — 18 lines · [`.scr`](scripts/007_when_I_receive_Start_Polo.scr)
- [008. define me when same note](#script-008) — `custom block definition` — 18 lines · [`.scr`](scripts/008_define_me_when_same_note.scr)
- [009. define play loop %s](#script-009) — `custom block definition` — 63 lines · [`.scr`](scripts/009_define_play_loop_arg.scr)
- [010. when I receive Start Polo](#script-010) — `broadcast hat` — 25 lines · [`.scr`](scripts/010_when_I_receive_Start_Polo.scr)
- [011. define loop stuff %s](#script-011) — `custom block definition` — 7 lines · [`.scr`](scripts/011_define_loop_stuff_arg.scr)
- [012. when I receive Loop 2](#script-012) — `broadcast hat` — 2 lines · [`.scr`](scripts/012_when_I_receive_Loop_2.scr)
- [013. when I receive Loop 1](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_1.scr)
- [014. when this sprite clicked](#script-014) — `click hat` — 2 lines · [`.scr`](scripts/014_when_this_sprite_clicked.scr)
- [015. when I receive Restart](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Restart.scr)
- [016. define go down](#script-016) — `custom block definition` — 16 lines · [`.scr`](scripts/016_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define Switch Costume %s

Category: `custom block definition` · Root block ID: `tS0=c7ogA*dQIV[aXR{1` · [Open `.scr`](scripts/001_define_Switch_Costume_arg.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 001 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: tS0=c7ogA*dQIV[aXR{1
# Workspace position: (x=807, y=-317)
# Code blocks in script: 13 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`) = 1) then:
        switch costume to (arg(cos))
    else:
        if (`phase` = 2) then:
            switch costume to ("idle2")
        else:
            switch costume to ("idle")
```

---

<a id="script-002"></a>

### 002. define function

Category: `custom block definition` · Root block ID: `S9/ZlFcKewkDYb;wRBX8` · [Open `.scr`](scripts/002_define_function.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 002 | custom block definition
# Entry: define function
# Root Scratch block ID: S9/ZlFcKewkDYb;wRBX8
# Workspace position: (x=-68, y=-127)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-003"></a>

### 003. define Stuff %s

Category: `custom block definition` · Root block ID: `23A!G4mm{z(O%.-(7(hi` · [Open `.scr`](scripts/003_define_Stuff_arg.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 003 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: 23A!G4mm{z(O%.-(7(hi
# Workspace position: (x=1505, y=-78)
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

<a id="script-004"></a>

### 004. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `{1I5xv~E4]aWV_]J/-wS` · [Open `.scr`](scripts/004_when_I_receive_Kill_someone.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: {1I5xv~E4]aWV_]J/-wS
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

### 005. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `T4p!HG0|[!xrndU:E8)`` · [Open `.scr`](scripts/005_when_I_receive_Phase_2.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 005 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: T4p!HG0|[!xrndU:E8)`
# Workspace position: (x=44, y=44)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-006"></a>

### 006. when green flag clicked

Category: `green-flag hat` · Root block ID: `E,` · [Open `.scr`](scripts/006_when_green_flag_clicked.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 006 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: E,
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

Category: `broadcast hat` · Root block ID: `E.` · [Open `.scr`](scripts/007_when_I_receive_Start_Polo.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: E.
# Workspace position: (x=48, y=240)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 6) then:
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
    replace item (6) of @Characters with (1)
```

---

<a id="script-008"></a>

### 008. define me when same note

Category: `custom block definition` · Root block ID: `.w~O??F1]IEFrFydRmzR` · [Open `.scr`](scripts/008_define_me_when_same_note.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 008 | custom block definition
# Entry: define me when same note
# Root Scratch block ID: .w~O??F1]IEFrFydRmzR
# Workspace position: (x=1082, y=316)
# Code blocks in script: 19 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define me when same note
    repeat (12) times:
        Switch Costume ("anim")
        wait (0) seconds
        Switch Costume ("anim2")
        wait (0) seconds
    Switch Costume ("idle")
    wait (0.5) seconds
    repeat (3) times:
        Switch Costume ("anim6")
        wait (0) seconds
        Switch Costume ("anim7")
        wait (0) seconds
    repeat (3) times:
        Switch Costume ("anim8")
        wait (0) seconds
        Switch Costume ("anim9")
        wait (0) seconds
```

---

<a id="script-009"></a>

### 009. define play loop %s

Category: `custom block definition` · Root block ID: `m+` · [Open `.scr`](scripts/009_define_play_loop_arg.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 009 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: m+
# Workspace position: (x=688, y=338)
# Code blocks in script: 73 | body lines: 63
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        me when same note
        repeat (12) times:
            Switch Costume ("anim")
            wait (0) seconds
            Switch Costume ("anim2")
            wait (0) seconds
        repeat (6) times:
            Switch Costume ("anim8")
            wait (0) seconds
            Switch Costume ("anim9")
            wait (0) seconds
        repeat (3) times:
            Switch Costume ("anim6")
            wait (0) seconds
            Switch Costume ("anim7")
            wait (0) seconds
        repeat (3) times:
            Switch Costume ("anim8")
            wait (0) seconds
            Switch Costume ("anim9")
            wait (0) seconds
    if (arg(loop) = 2) then:
        me when same note
        repeat (12) times:
            Switch Costume ("anim10")
            wait (0) seconds
            Switch Costume ("anim11")
            wait (0) seconds
        repeat (9) times:
            Switch Costume ("anim6")
            wait (0) seconds
            Switch Costume ("anim7")
            wait (0) seconds
        repeat (3) times:
            Switch Costume ("anim8")
            wait (0) seconds
            Switch Costume ("anim9")
            wait (0) seconds
    if (arg(loop) = 3) then:
        repeat (34) times:
            Switch Costume ("anim???")
            wait (0) seconds
            Switch Costume ("anim???2")
            wait (0) seconds
        repeat (34) times:
            Switch Costume ("anim???3")
            wait (0) seconds
            Switch Costume ("anim???4")
            wait (0) seconds
    if (arg(loop) = 4) then:
        repeat (34) times:
            Switch Costume ("anim???5")
            wait (0) seconds
            Switch Costume ("anim???6")
            wait (0) seconds
        repeat (34) times:
            Switch Costume ("anim???7")
            wait (0) seconds
            Switch Costume ("anim???8")
            wait (0) seconds
```

---

<a id="script-010"></a>

### 010. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `;3;Ak{b*R[h;Qx;rzWfF` · [Open `.scr`](scripts/010_when_I_receive_Start_Polo.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: ;3;Ak{b*R[h;Qx;rzWfF
# Workspace position: (x=1609, y=861)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 6) = 1) and (`MuteEnable` = 1)) then:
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

Category: `custom block definition` · Root block ID: `A.XGE8ri`?a/FW!VN^[c` · [Open `.scr`](scripts/011_define_loop_stuff_arg.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 011 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: A.XGE8ri`?a/FW!VN^[c
# Workspace position: (x=-578, y=1121)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 6) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-012"></a>

### 012. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `Fg` · [Open `.scr`](scripts/012_when_I_receive_Loop_2.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: Fg
# Workspace position: (x=182, y=1320)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-013"></a>

### 013. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `Fd` · [Open `.scr`](scripts/013_when_I_receive_Loop_1.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: Fd
# Workspace position: (x=-85, y=1325)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-014"></a>

### 014. when this sprite clicked

Category: `click hat` · Root block ID: `E}` · [Open `.scr`](scripts/014_when_this_sprite_clicked.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 014 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: E}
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

Category: `broadcast hat` · Root block ID: `Fa` · [Open `.scr`](scripts/015_when_I_receive_Restart.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: Fa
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

Category: `custom block definition` · Root block ID: `m@` · [Open `.scr`](scripts/016_define_go_down.scr)

```text
# Target: Gray (Gray) (Sprite)
# Script 016 | custom block definition
# Entry: define go down
# Root Scratch block ID: m@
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
    replace item (6) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```
