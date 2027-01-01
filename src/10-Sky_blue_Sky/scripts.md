# All scripts — Sky blue (Sky)

Target folder: [`10-Sky_blue_Sky/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define function](#script-001) — `custom block definition` — 3 lines · [`.scr`](scripts/001_define_function.scr)
- [002. when I receive Kill someone](#script-002) — `broadcast hat` — 3 lines · [`.scr`](scripts/002_when_I_receive_Kill_someone.scr)
- [003. when I receive Phase 2](#script-003) — `broadcast hat` — 3 lines · [`.scr`](scripts/003_when_I_receive_Phase_2.scr)
- [004. when green flag clicked](#script-004) — `green-flag hat` — 2 lines · [`.scr`](scripts/004_when_green_flag_clicked.scr)
- [005. define Switch Costume %s](#script-005) — `custom block definition` — 9 lines · [`.scr`](scripts/005_define_Switch_Costume_arg.scr)
- [006. when I receive Start Polo](#script-006) — `broadcast hat` — 18 lines · [`.scr`](scripts/006_when_I_receive_Start_Polo.scr)
- [007. define play loop %s](#script-007) — `custom block definition` — 64 lines · [`.scr`](scripts/007_define_play_loop_arg.scr)
- [008. define Stuff %s](#script-008) — `custom block definition` — 8 lines · [`.scr`](scripts/008_define_Stuff_arg.scr)
- [009. when I receive Start Polo](#script-009) — `broadcast hat` — 25 lines · [`.scr`](scripts/009_when_I_receive_Start_Polo.scr)
- [010. define loop stuff %s](#script-010) — `custom block definition` — 7 lines · [`.scr`](scripts/010_define_loop_stuff_arg.scr)
- [011. when I receive Loop 1](#script-011) — `broadcast hat` — 2 lines · [`.scr`](scripts/011_when_I_receive_Loop_1.scr)
- [012. when I receive Loop 2](#script-012) — `broadcast hat` — 2 lines · [`.scr`](scripts/012_when_I_receive_Loop_2.scr)
- [013. define mmmm](#script-013) — `custom block definition` — 18 lines · [`.scr`](scripts/013_define_mmmm.scr)
- [014. when this sprite clicked](#script-014) — `click hat` — 2 lines · [`.scr`](scripts/014_when_this_sprite_clicked.scr)
- [015. when I receive Restart](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Restart.scr)
- [016. define go down](#script-016) — `custom block definition` — 16 lines · [`.scr`](scripts/016_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define function

Category: `custom block definition` · Root block ID: `|V58A0m]AqgyD|/W}|hn` · [Open `.scr`](scripts/001_define_function.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 001 | custom block definition
# Entry: define function
# Root Scratch block ID: |V58A0m]AqgyD|/W}|hn
# Workspace position: (x=411, y=-98)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:UHCiIIvJ])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-002"></a>

### 002. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `VIdBGAa)eMy7qBmpjjci` · [Open `.scr`](scripts/002_when_I_receive_Kill_someone.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: VIdBGAa)eMy7qBmpjjci
# Workspace position: (x=44, y=44)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:UHCiIIvJ]) then:
    go down
```

---

<a id="script-003"></a>

### 003. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `fcvO+^,iD}!rFJe`|oT4` · [Open `.scr`](scripts/003_when_I_receive_Phase_2.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: fcvO+^,iD}!rFJe`|oT4
# Workspace position: (x=44, y=44)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-004"></a>

### 004. when green flag clicked

Category: `green-flag hat` · Root block ID: `GF` · [Open `.scr`](scripts/004_when_green_flag_clicked.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 004 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: GF
# Workspace position: (x=48, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-005"></a>

### 005. define Switch Costume %s

Category: `custom block definition` · Root block ID: `nVEuIL8q/Flzl)XycBh?` · [Open `.scr`](scripts/005_define_Switch_Costume_arg.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 005 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: nVEuIL8q/Flzl)XycBh?
# Workspace position: (x=2189, y=113)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:UHCiIIvJ]) = 1) then:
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

### 006. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `GH` · [Open `.scr`](scripts/006_when_I_receive_Start_Polo.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: GH
# Workspace position: (x=48, y=240)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 10) then:
    set `MuteEnable`[id:6omj0nwP] to (0)
    set `Polo Im On RN`[id:UHCiIIvJ] to (`Polo number`)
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
    replace item (10) of @Characters with (1)
```

---

<a id="script-007"></a>

### 007. define play loop %s

Category: `custom block definition` · Root block ID: `n9` · [Open `.scr`](scripts/007_define_play_loop_arg.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 007 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: n9
# Workspace position: (x=592, y=290)
# Code blocks in script: 74 | body lines: 64
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (1.7) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (1.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.45) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
    if (arg(loop) = 2) then:
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (1.7) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (1.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.45) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
    if (arg(loop) = 3) then:
        mmmm
    if (arg(loop) = 4) then:
        mmmm
```

---

<a id="script-008"></a>

### 008. define Stuff %s

Category: `custom block definition` · Root block ID: `x``YPlViVLaHqY3}8btg` · [Open `.scr`](scripts/008_define_Stuff_arg.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 008 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: x``YPlViVLaHqY3}8btg
# Workspace position: (x=1533, y=290)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:UHCiIIvJ]) = 0) then:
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

Category: `broadcast hat` · Root block ID: `68pN:TISeH%^?9/?RhZ,` · [Open `.scr`](scripts/009_when_I_receive_Start_Polo.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: 68pN:TISeH%^?9/?RhZ,
# Workspace position: (x=1531, y=784)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 10) = 1) and (`MuteEnable`[id:6omj0nwP] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:UHCiIIvJ]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:UHCiIIvJ]) = 0) then:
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

Category: `custom block definition` · Root block ID: `{F+G;8Gy-e}nN-6zc)v/` · [Open `.scr`](scripts/010_define_loop_stuff_arg.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 010 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: {F+G;8Gy-e}nN-6zc)v/
# Workspace position: (x=-530, y=1030)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 10) = 1) then:
        set `MuteEnable`[id:6omj0nwP] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-011"></a>

### 011. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `G0` · [Open `.scr`](scripts/011_when_I_receive_Loop_1.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: G0
# Workspace position: (x=-38, y=1339)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-012"></a>

### 012. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `G3` · [Open `.scr`](scripts/012_when_I_receive_Loop_2.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: G3
# Workspace position: (x=199, y=1341)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-013"></a>

### 013. define mmmm

Category: `custom block definition` · Root block ID: `b+_CaDsK1V@%EE$msl{~` · [Open `.scr`](scripts/013_define_mmmm.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 013 | custom block definition
# Entry: define mmmm
# Root Scratch block ID: b+_CaDsK1V@%EE$msl{~
# Workspace position: (x=1121, y=1507)
# Code blocks in script: 19 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define mmmm
    repeat (2) times:
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???2")
        wait (0.7) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???4")
        wait (0.7) seconds
        Switch Costume ("anim???5")
        wait (0.1) seconds
        Switch Costume ("anim???6")
        wait (0.7) seconds
        Switch Costume ("anim???7")
        wait (0.1) seconds
        Switch Costume ("anim???8")
        wait (0.7) seconds
```

---

<a id="script-014"></a>

### 014. when this sprite clicked

Category: `click hat` · Root block ID: `GV` · [Open `.scr`](scripts/014_when_this_sprite_clicked.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 014 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: GV
# Workspace position: (x=55, y=1539)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-015"></a>

### 015. when I receive Restart

Category: `broadcast hat` · Root block ID: `GX` · [Open `.scr`](scripts/015_when_I_receive_Restart.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: GX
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

Category: `custom block definition` · Root block ID: `n-` · [Open `.scr`](scripts/016_define_go_down.scr)

```text
# Target: Sky blue (Sky) (Sprite)
# Script 016 | custom block definition
# Entry: define go down
# Root Scratch block ID: n-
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
    set `Graphics`[id:QBBJS6kK] to (0)
    replace item (10) of @Characters with (0)
    repeat (10) times:
        change `Graphics`[id:QBBJS6kK] by (-4)
        change y by (`Graphics`[id:QBBJS6kK])
    hide
```
