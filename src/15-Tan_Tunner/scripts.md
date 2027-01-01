# All scripts — Tan (Tunner)

Target folder: [`15-Tan_Tunner/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define function](#script-001) — `custom block definition` — 3 lines · [`.scr`](scripts/001_define_function.scr)
- [002. define Stuff %s](#script-002) — `custom block definition` — 8 lines · [`.scr`](scripts/002_define_Stuff_arg.scr)
- [003. define Switch Costume %s](#script-003) — `custom block definition` — 9 lines · [`.scr`](scripts/003_define_Switch_Costume_arg.scr)
- [004. when I receive Kill someone](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Kill_someone.scr)
- [005. when I receive Phase 2](#script-005) — `broadcast hat` — 3 lines · [`.scr`](scripts/005_when_I_receive_Phase_2.scr)
- [006. when green flag clicked](#script-006) — `green-flag hat` — 2 lines · [`.scr`](scripts/006_when_green_flag_clicked.scr)
- [007. when I receive Start Polo](#script-007) — `broadcast hat` — 18 lines · [`.scr`](scripts/007_when_I_receive_Start_Polo.scr)
- [008. when I receive Start Polo](#script-008) — `broadcast hat` — 25 lines · [`.scr`](scripts/008_when_I_receive_Start_Polo.scr)
- [009. define uhhh](#script-009) — `custom block definition` — 14 lines · [`.scr`](scripts/009_define_uhhh.scr)
- [010. define play loop %s](#script-010) — `custom block definition` — 69 lines · [`.scr`](scripts/010_define_play_loop_arg.scr)
- [011. define loop stuff %s](#script-011) — `custom block definition` — 7 lines · [`.scr`](scripts/011_define_loop_stuff_arg.scr)
- [012. when I receive Loop 2](#script-012) — `broadcast hat` — 2 lines · [`.scr`](scripts/012_when_I_receive_Loop_2.scr)
- [013. when I receive Loop 1](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_1.scr)
- [014. when this sprite clicked](#script-014) — `click hat` — 2 lines · [`.scr`](scripts/014_when_this_sprite_clicked.scr)
- [015. when I receive Restart](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Restart.scr)
- [016. define go down](#script-016) — `custom block definition` — 16 lines · [`.scr`](scripts/016_define_go_down.scr)
- [017. define anim whistle %s %s](#script-017) — `custom block definition` — 8 lines · [`.scr`](scripts/017_define_anim_whistle_arg_arg.scr)

---

<a id="script-001"></a>

### 001. define function

Category: `custom block definition` · Root block ID: `FtUFZlHL+6*95JqsDipE` · [Open `.scr`](scripts/001_define_function.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 001 | custom block definition
# Entry: define function
# Root Scratch block ID: FtUFZlHL+6*95JqsDipE
# Workspace position: (x=-457, y=-131)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-002"></a>

### 002. define Stuff %s

Category: `custom block definition` · Root block ID: `zN34oWe]J?xafFJ(cF7z` · [Open `.scr`](scripts/002_define_Stuff_arg.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 002 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: zN34oWe]J?xafFJ(cF7z
# Workspace position: (x=1060, y=-31)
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

<a id="script-003"></a>

### 003. define Switch Costume %s

Category: `custom block definition` · Root block ID: `/4XYrBux2qgRc[j4:+8*` · [Open `.scr`](scripts/003_define_Switch_Costume_arg.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 003 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: /4XYrBux2qgRc[j4:+8*
# Workspace position: (x=455, y=-16)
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

<a id="script-004"></a>

### 004. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `%3aIxPSg@B.n/#1z/[-y` · [Open `.scr`](scripts/004_when_I_receive_Kill_someone.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: %3aIxPSg@B.n/#1z/[-y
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

Category: `broadcast hat` · Root block ID: `v)9yM87MMs#]aF%o71~Y` · [Open `.scr`](scripts/005_when_I_receive_Phase_2.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 005 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: v)9yM87MMs#]aF%o71~Y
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

Category: `green-flag hat` · Root block ID: `IB` · [Open `.scr`](scripts/006_when_green_flag_clicked.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 006 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: IB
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

Category: `broadcast hat` · Root block ID: `ID` · [Open `.scr`](scripts/007_when_I_receive_Start_Polo.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: ID
# Workspace position: (x=-374, y=65)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 15) then:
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
    replace item (15) of @Characters with (1)
```

---

<a id="script-008"></a>

### 008. when I receive Start Polo

Category: `broadcast hat` · Root block ID: ``SJ@KrL5+1Wi@V]Cp3%b` · [Open `.scr`](scripts/008_when_I_receive_Start_Polo.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 008 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: `SJ@KrL5+1Wi@V]Cp3%b
# Workspace position: (x=1438, y=638)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 15) = 1) and (`MuteEnable` = 1)) then:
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

<a id="script-009"></a>

### 009. define uhhh

Category: `custom block definition` · Root block ID: `mEh2]j`1Nfi0?N4Ncrx4` · [Open `.scr`](scripts/009_define_uhhh.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 009 | custom block definition
# Entry: define uhhh
# Root Scratch block ID: mEh2]j`1Nfi0?N4Ncrx4
# Workspace position: (x=1076, y=720)
# Code blocks in script: 15 | body lines: 14
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define uhhh
    Switch Costume ("anim")
    wait (0.1) seconds
    Switch Costume ("anim2")
    wait (0.2) seconds
    Switch Costume ("anim3")
    wait (0.1) seconds
    Switch Costume ("anim4")
    wait (0.5) seconds
    Switch Costume ("anim5")
    wait (0.1) seconds
    Switch Costume ("anim6")
    wait (0.1) seconds
    Switch Costume ("idle")
```

---

<a id="script-010"></a>

### 010. define play loop %s

Category: `custom block definition` · Root block ID: `o=` · [Open `.scr`](scripts/010_define_play_loop_arg.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 010 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: o=
# Workspace position: (x=568, y=839)
# Code blocks in script: 79 | body lines: 69
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        uhhh
        wait (0.8) seconds
        Switch Costume ("anim7")
        wait (0.1) seconds
        Switch Costume ("anim8")
        wait (0.2) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.2) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.5) seconds
        Switch Costume ("anim9")
        wait (0.1) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.4) seconds
        Switch Costume ("anim10")
        wait (0.1) seconds
        Switch Costume ("anim11")
        wait (0.2) seconds
        Switch Costume ("anim8")
        wait (0.2) seconds
        Switch Costume ("anim11")
    if (arg(loop) = 2) then:
        uhhh
        wait (0.8) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.2) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.4) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.2) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.2) seconds
        Switch Costume ("anim7")
        wait (0.1) seconds
        Switch Costume ("anim8")
        wait (0.4) seconds
        Switch Costume ("anim11")
        wait (0.1) seconds
        Switch Costume ("anim12")
    if (arg(loop) = 3) then:
        anim whistle (1) (28)
        anim whistle (4) (3)
        anim whistle (7) (13)
        anim whistle (1) (1)
        anim whistle (7) (1)
        anim whistle (10) (13)
        anim whistle (7) (3)
    if (arg(loop) = 4) then:
        anim whistle (1) (28)
        anim whistle (7) (3)
        anim whistle (1) (15)
        anim whistle (4) (18)
```

---

<a id="script-011"></a>

### 011. define loop stuff %s

Category: `custom block definition` · Root block ID: `5#9owRO3VJQU/Ed|*cVE` · [Open `.scr`](scripts/011_define_loop_stuff_arg.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 011 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: 5#9owRO3VJQU/Ed|*cVE
# Workspace position: (x=-519, y=1196)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 15) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-012"></a>

### 012. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `IZ` · [Open `.scr`](scripts/012_when_I_receive_Loop_2.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: IZ
# Workspace position: (x=243, y=1239)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-013"></a>

### 013. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `IW` · [Open `.scr`](scripts/013_when_I_receive_Loop_1.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: IW
# Workspace position: (x=-3, y=1242)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-014"></a>

### 014. when this sprite clicked

Category: `click hat` · Root block ID: `IR` · [Open `.scr`](scripts/014_when_this_sprite_clicked.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 014 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: IR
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

Category: `broadcast hat` · Root block ID: `IT` · [Open `.scr`](scripts/015_when_I_receive_Restart.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: IT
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

Category: `custom block definition` · Root block ID: `o|` · [Open `.scr`](scripts/016_define_go_down.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 016 | custom block definition
# Entry: define go down
# Root Scratch block ID: o|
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
    replace item (15) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```

---

<a id="script-017"></a>

### 017. define anim whistle %s %s

Category: `custom block definition` · Root block ID: `5,~_#{C/AYA0r7^2;dV}` · [Open `.scr`](scripts/017_define_anim_whistle_arg_arg.scr)

```text
# Target: Tan (Tunner) (Sprite)
# Script 017 | custom block definition
# Entry: define anim whistle %s %s
# Root Scratch block ID: 5,~_#{C/AYA0r7^2;dV}
# Workspace position: (x=995, y=2165)
# Code blocks in script: 18 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define anim whistle (costume) (loop)
    Switch Costume (join("anim???", arg(costume)))
    wait (0.1) seconds
    repeat (arg(loop)) times:
        Switch Costume (join("anim???", (arg(costume) + 1)))
        wait (0) seconds
        Switch Costume (join("anim???", (arg(costume) + 2)))
        wait (0) seconds
```
