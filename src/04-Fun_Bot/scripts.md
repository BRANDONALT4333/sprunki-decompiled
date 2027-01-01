# All scripts — Fun Bot

Target folder: [`04-Fun_Bot/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Switch Costume %s](#script-001) — `custom block definition` — 9 lines · [`.scr`](scripts/001_define_Switch_Costume_arg.scr)
- [002. when I receive Start Polo](#script-002) — `broadcast hat` — 18 lines · [`.scr`](scripts/002_when_I_receive_Start_Polo.scr)
- [003. define Stuff %s](#script-003) — `custom block definition` — 8 lines · [`.scr`](scripts/003_define_Stuff_arg.scr)
- [004. when green flag clicked](#script-004) — `green-flag hat` — 2 lines · [`.scr`](scripts/004_when_green_flag_clicked.scr)
- [005. stack control_if](#script-005) — `top-level stack (no event hat)` — 4 lines · [`.scr`](scripts/005_stack_control_if.scr)
- [006. define function](#script-006) — `custom block definition` — 3 lines · [`.scr`](scripts/006_define_function.scr)
- [007. when I receive Phase 2](#script-007) — `broadcast hat` — 3 lines · [`.scr`](scripts/007_when_I_receive_Phase_2.scr)
- [008. when I receive Kill someone](#script-008) — `broadcast hat` — 3 lines · [`.scr`](scripts/008_when_I_receive_Kill_someone.scr)
- [009. define play loop %s](#script-009) — `custom block definition` — 10 lines · [`.scr`](scripts/009_define_play_loop_arg.scr)
- [010. when I receive Start Polo](#script-010) — `broadcast hat` — 25 lines · [`.scr`](scripts/010_when_I_receive_Start_Polo.scr)
- [011. define blabla](#script-011) — `custom block definition` — 58 lines · [`.scr`](scripts/011_define_blabla.scr)
- [012. define amen break ya](#script-012) — `custom block definition` — 74 lines · [`.scr`](scripts/012_define_amen_break_ya.scr)
- [013. define loop stuff %s](#script-013) — `custom block definition` — 7 lines · [`.scr`](scripts/013_define_loop_stuff_arg.scr)
- [014. when I receive Loop 1](#script-014) — `broadcast hat` — 2 lines · [`.scr`](scripts/014_when_I_receive_Loop_1.scr)
- [015. when I receive Loop 2](#script-015) — `broadcast hat` — 2 lines · [`.scr`](scripts/015_when_I_receive_Loop_2.scr)
- [016. when this sprite clicked](#script-016) — `click hat` — 2 lines · [`.scr`](scripts/016_when_this_sprite_clicked.scr)
- [017. when I receive Restart](#script-017) — `broadcast hat` — 3 lines · [`.scr`](scripts/017_when_I_receive_Restart.scr)
- [018. define go down](#script-018) — `custom block definition` — 16 lines · [`.scr`](scripts/018_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define Switch Costume %s

Category: `custom block definition` · Root block ID: ``Nhh[CpAV)tEGCbtF]tu` · [Open `.scr`](scripts/001_define_Switch_Costume_arg.scr)

```text
# Target: Fun Bot (Sprite)
# Script 001 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: `Nhh[CpAV)tEGCbtF]tu
# Workspace position: (x=1469, y=-139)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:X8SBNnMZ]) = 1) then:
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

### 002. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `Ed` · [Open `.scr`](scripts/002_when_I_receive_Start_Polo.scr)

```text
# Target: Fun Bot (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: Ed
# Workspace position: (x=87, y=106)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 4) then:
    set `MuteEnable`[id:2IqwjGte] to (0)
    set `Polo Im On RN`[id:X8SBNnMZ] to (`Polo number`)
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
    replace item (4) of @Characters with (1)
```

---

<a id="script-003"></a>

### 003. define Stuff %s

Category: `custom block definition` · Root block ID: `Nn`%YTgtwHq_^NAF?KMl` · [Open `.scr`](scripts/003_define_Stuff_arg.scr)

```text
# Target: Fun Bot (Sprite)
# Script 003 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: Nn`%YTgtwHq_^NAF?KMl
# Workspace position: (x=504, y=157)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:X8SBNnMZ]) = 0) then:
        set volume to (0) %
        set brightness effect to (-35)
    else:
        set brightness effect to (0)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-004"></a>

### 004. when green flag clicked

Category: `green-flag hat` · Root block ID: `Eb` · [Open `.scr`](scripts/004_when_green_flag_clicked.scr)

```text
# Target: Fun Bot (Sprite)
# Script 004 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Eb
# Workspace position: (x=-355, y=194)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-005"></a>

### 005. stack control_if

Category: `top-level stack (no event hat)` · Root block ID: `v5;9?7AV~Ra*Iw+Q`{aH` · [Open `.scr`](scripts/005_stack_control_if.scr)

```text
# Target: Fun Bot (Sprite)
# Script 005 | top-level stack (no event hat)
# Entry: stack control_if
# Root Scratch block ID: v5;9?7AV~Ra*Iw+Q`{aH
# Workspace position: (x=2134, y=229)
# Code blocks in script: 8 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

if (`Freeze Muted Polos?` = 1) then:
    switch costume to ("idle")
if (`Freeze Muted Polos?` = 1) then:
    switch costume to ("idle")
```

---

<a id="script-006"></a>

### 006. define function

Category: `custom block definition` · Root block ID: `_VC(!4Rvi,5EkGtxS[B)` · [Open `.scr`](scripts/006_define_function.scr)

```text
# Target: Fun Bot (Sprite)
# Script 006 | custom block definition
# Entry: define function
# Root Scratch block ID: _VC(!4Rvi,5EkGtxS[B)
# Workspace position: (x=1091, y=342)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:X8SBNnMZ])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-007"></a>

### 007. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `F:!M_zf!6WGh_NNL0H2e` · [Open `.scr`](scripts/007_when_I_receive_Phase_2.scr)

```text
# Target: Fun Bot (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: F:!M_zf!6WGh_NNL0H2e
# Workspace position: (x=-352, y=354)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-008"></a>

### 008. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `EUCh,P@rQ!#4Hi.Nzl@8` · [Open `.scr`](scripts/008_when_I_receive_Kill_someone.scr)

```text
# Target: Fun Bot (Sprite)
# Script 008 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: EUCh,P@rQ!#4Hi.Nzl@8
# Workspace position: (x=1675, y=469)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:X8SBNnMZ]) then:
    go down
```

---

<a id="script-009"></a>

### 009. define play loop %s

Category: `custom block definition` · Root block ID: `mC` · [Open `.scr`](scripts/009_define_play_loop_arg.scr)

```text
# Target: Fun Bot (Sprite)
# Script 009 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: mC
# Workspace position: (x=668, y=697)
# Code blocks in script: 20 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        amen break ya
    if (arg(loop) = 2) then:
        amen break ya
    if (arg(loop) = 3) then:
        blabla
    if (arg(loop) = 4) then:
        blabla
```

---

<a id="script-010"></a>

### 010. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `o6+GOCs_,AU-i#V,tFX`` · [Open `.scr`](scripts/010_when_I_receive_Start_Polo.scr)

```text
# Target: Fun Bot (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: o6+GOCs_,AU-i#V,tFX`
# Workspace position: (x=1801, y=792)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 4) = 1) and (`MuteEnable`[id:2IqwjGte] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:X8SBNnMZ]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:X8SBNnMZ]) = 0) then:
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

### 011. define blabla

Category: `custom block definition` · Root block ID: `0n!y2oXoes~Fgd8RDfGA` · [Open `.scr`](scripts/011_define_blabla.scr)

```text
# Target: Fun Bot (Sprite)
# Script 011 | custom block definition
# Entry: define blabla
# Root Scratch block ID: 0n!y2oXoes~Fgd8RDfGA
# Workspace position: (x=1384, y=928)
# Code blocks in script: 59 | body lines: 58
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define blabla
    repeat (2) times:
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???5")
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???7")
        wait (0.1) seconds
        Switch Costume ("anim???8")
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???5")
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???7")
        wait (0.1) seconds
        Switch Costume ("anim???8")
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???5")
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???7")
        wait (0.1) seconds
        Switch Costume ("anim???8")
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???5")
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???7")
        wait (0.1) seconds
        Switch Costume ("anim???8")
        wait (0.1) seconds
        Switch Costume ("anim???7")
        wait (0) seconds
```

---

<a id="script-012"></a>

### 012. define amen break ya

Category: `custom block definition` · Root block ID: `w?J2]:O9buzvIxxV,XCI` · [Open `.scr`](scripts/012_define_amen_break_ya.scr)

```text
# Target: Fun Bot (Sprite)
# Script 012 | custom block definition
# Entry: define amen break ya
# Root Scratch block ID: w?J2]:O9buzvIxxV,XCI
# Workspace position: (x=1001, y=953)
# Code blocks in script: 75 | body lines: 74
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define amen break ya
    Switch Costume ("anim")
    wait (0.08) seconds
    Switch Costume ("anim2")
    wait (0.08) seconds
    Switch Costume ("anim3")
    wait (0.08) seconds
    Switch Costume ("anim4")
    wait (0.08) seconds
    Switch Costume ("anim")
    wait (0.08) seconds
    Switch Costume ("anim2")
    wait (0.08) seconds
    Switch Costume ("anim7")
    wait (0.1) seconds
    Switch Costume ("anim8")
    wait (0.1) seconds
    Switch Costume ("anim")
    wait (0.1) seconds
    Switch Costume ("anim2")
    wait (0.1) seconds
    repeat (2) times:
        Switch Costume ("anim3")
        wait (0.06) seconds
        Switch Costume ("anim4")
        wait (0.06) seconds
        Switch Costume ("anim5")
        wait (0.06) seconds
        Switch Costume ("anim6")
        wait (0.06) seconds
    Switch Costume ("anim7")
    wait (0.1) seconds
    Switch Costume ("anim8")
    wait (0.1) seconds
    Switch Costume ("anim3")
    wait (0.08) seconds
    Switch Costume ("anim4")
    wait (0.08) seconds
    Switch Costume ("anim5")
    wait (0.08) seconds
    Switch Costume ("anim6")
    wait (0.08) seconds
    Switch Costume ("anim")
    wait (0.08) seconds
    Switch Costume ("anim2")
    wait (0.08) seconds
    Switch Costume ("anim3")
    wait (0.08) seconds
    Switch Costume ("anim4")
    wait (0.08) seconds
    Switch Costume ("anim")
    wait (0.08) seconds
    Switch Costume ("anim2")
    wait (0.08) seconds
    Switch Costume ("anim7")
    wait (0.1) seconds
    Switch Costume ("anim8")
    wait (0.1) seconds
    Switch Costume ("anim")
    wait (0.1) seconds
    Switch Costume ("anim2")
    wait (0.1) seconds
    repeat (2) times:
        Switch Costume ("anim3")
        wait (0.06) seconds
        Switch Costume ("anim4")
        wait (0.06) seconds
        Switch Costume ("anim5")
        wait (0.06) seconds
        Switch Costume ("anim6")
        wait (0.06) seconds
    Switch Costume ("anim7")
    wait (0.1) seconds
    Switch Costume ("anim8")
```

---

<a id="script-013"></a>

### 013. define loop stuff %s

Category: `custom block definition` · Root block ID: `YD.4{K9Cnu#=/60crCSI` · [Open `.scr`](scripts/013_define_loop_stuff_arg.scr)

```text
# Target: Fun Bot (Sprite)
# Script 013 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: YD.4{K9Cnu#=/60crCSI
# Workspace position: (x=-493, y=1007)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 4) = 1) then:
        set `MuteEnable`[id:2IqwjGte] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-014"></a>

### 014. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `Ew` · [Open `.scr`](scripts/014_when_I_receive_Loop_1.scr)

```text
# Target: Fun Bot (Sprite)
# Script 014 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: Ew
# Workspace position: (x=103, y=1334)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-015"></a>

### 015. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `Ez` · [Open `.scr`](scripts/015_when_I_receive_Loop_2.scr)

```text
# Target: Fun Bot (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: Ez
# Workspace position: (x=372, y=1337)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-016"></a>

### 016. when this sprite clicked

Category: `click hat` · Root block ID: `Er` · [Open `.scr`](scripts/016_when_this_sprite_clicked.scr)

```text
# Target: Fun Bot (Sprite)
# Script 016 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: Er
# Workspace position: (x=48, y=1592)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-017"></a>

### 017. when I receive Restart

Category: `broadcast hat` · Root block ID: `Et` · [Open `.scr`](scripts/017_when_I_receive_Restart.scr)

```text
# Target: Fun Bot (Sprite)
# Script 017 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: Et
# Workspace position: (x=48, y=1768)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-018"></a>

### 018. define go down

Category: `custom block definition` · Root block ID: `mL` · [Open `.scr`](scripts/018_define_go_down.scr)

```text
# Target: Fun Bot (Sprite)
# Script 018 | custom block definition
# Entry: define go down
# Root Scratch block ID: mL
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
    set `Graphics`[id:KuoF00XU] to (0)
    replace item (4) of @Characters with (0)
    repeat (10) times:
        change `Graphics`[id:KuoF00XU] by (-4)
        change y by (`Graphics`[id:KuoF00XU])
    hide
```
