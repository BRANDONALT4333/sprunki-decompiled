# All scripts — White (Wenda)

Target folder: [`17-White_Wenda/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define function](#script-001) — `custom block definition` — 3 lines · [`.scr`](scripts/001_define_function.scr)
- [002. when green flag clicked](#script-002) — `green-flag hat` — 2 lines · [`.scr`](scripts/002_when_green_flag_clicked.scr)
- [003. when I receive Kill someone](#script-003) — `broadcast hat` — 3 lines · [`.scr`](scripts/003_when_I_receive_Kill_someone.scr)
- [004. define Switch Costume %s](#script-004) — `custom block definition` — 9 lines · [`.scr`](scripts/004_define_Switch_Costume_arg.scr)
- [005. define Stuff %s](#script-005) — `custom block definition` — 8 lines · [`.scr`](scripts/005_define_Stuff_arg.scr)
- [006. when I receive Start Polo](#script-006) — `broadcast hat` — 18 lines · [`.scr`](scripts/006_when_I_receive_Start_Polo.scr)
- [007. when I receive Phase 2](#script-007) — `broadcast hat` — 3 lines · [`.scr`](scripts/007_when_I_receive_Phase_2.scr)
- [008. define same](#script-008) — `custom block definition` — 26 lines · [`.scr`](scripts/008_define_same.scr)
- [009. define play loop %s](#script-009) — `custom block definition` — 10 lines · [`.scr`](scripts/009_define_play_loop_arg.scr)
- [010. define prepare](#script-010) — `custom block definition` — 7 lines · [`.scr`](scripts/010_define_prepare.scr)
- [011. when I receive Start Polo](#script-011) — `broadcast hat` — 25 lines · [`.scr`](scripts/011_when_I_receive_Start_Polo.scr)
- [012. define loop stuff %s](#script-012) — `custom block definition` — 7 lines · [`.scr`](scripts/012_define_loop_stuff_arg.scr)
- [013. when I receive Loop 1](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_1.scr)
- [014. when I receive Loop 2](#script-014) — `broadcast hat` — 2 lines · [`.scr`](scripts/014_when_I_receive_Loop_2.scr)
- [015. define crazy %s](#script-015) — `custom block definition` — 78 lines · [`.scr`](scripts/015_define_crazy_arg.scr)
- [016. when this sprite clicked](#script-016) — `click hat` — 2 lines · [`.scr`](scripts/016_when_this_sprite_clicked.scr)
- [017. when I receive Restart](#script-017) — `broadcast hat` — 3 lines · [`.scr`](scripts/017_when_I_receive_Restart.scr)
- [018. define go down](#script-018) — `custom block definition` — 16 lines · [`.scr`](scripts/018_define_go_down.scr)
- [019. define yadayadayada %s %s](#script-019) — `custom block definition` — 18 lines · [`.scr`](scripts/019_define_yadayadayada_arg_arg.scr)

---

<a id="script-001"></a>

### 001. define function

Category: `custom block definition` · Root block ID: `m/}xrnmHux5}kXTx;*Yf` · [Open `.scr`](scripts/001_define_function.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 001 | custom block definition
# Entry: define function
# Root Scratch block ID: m/}xrnmHux5}kXTx;*Yf
# Workspace position: (x=12, y=-354)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:weDzuZch])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-002"></a>

### 002. when green flag clicked

Category: `green-flag hat` · Root block ID: `Ji` · [Open `.scr`](scripts/002_when_green_flag_clicked.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 002 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Ji
# Workspace position: (x=419, y=-116)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-003"></a>

### 003. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `rQq6-+txPpK^gP8@RyKi` · [Open `.scr`](scripts/003_when_I_receive_Kill_someone.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: rQq6-+txPpK^gP8@RyKi
# Workspace position: (x=-398, y=-82)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:weDzuZch]) then:
    go down
```

---

<a id="script-004"></a>

### 004. define Switch Costume %s

Category: `custom block definition` · Root block ID: `T#./!emZ7n(lWT]5iayu` · [Open `.scr`](scripts/004_define_Switch_Costume_arg.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 004 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: T#./!emZ7n(lWT]5iayu
# Workspace position: (x=1697, y=29)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:weDzuZch]) = 1) then:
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

Category: `custom block definition` · Root block ID: `gQ?-qY=ufv70,LIC)ohl` · [Open `.scr`](scripts/005_define_Stuff_arg.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 005 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: gQ?-qY=ufv70,LIC)ohl
# Workspace position: (x=984, y=67)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:weDzuZch]) = 0) then:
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

Category: `broadcast hat` · Root block ID: `Jk` · [Open `.scr`](scripts/006_when_I_receive_Start_Polo.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: Jk
# Workspace position: (x=30, y=124)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 17) then:
    set `MuteEnable`[id:SNtezWau] to (0)
    set `Polo Im On RN`[id:weDzuZch] to (`Polo number`)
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
    replace item (17) of @Characters with (1)
```

---

<a id="script-007"></a>

### 007. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `77+EKT.d/Y7nftHjFiaN` · [Open `.scr`](scripts/007_when_I_receive_Phase_2.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: 77+EKT.d/Y7nftHjFiaN
# Workspace position: (x=-386, y=159)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-008"></a>

### 008. define same

Category: `custom block definition` · Root block ID: `?N2z4F3vxw3Iry`:E@Hs` · [Open `.scr`](scripts/008_define_same.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 008 | custom block definition
# Entry: define same
# Root Scratch block ID: ?N2z4F3vxw3Iry`:E@Hs
# Workspace position: (x=1174, y=562)
# Code blocks in script: 27 | body lines: 26
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same
    repeat (2) times:
        wait (0.15) seconds
        prepare
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (0.1) seconds
        Switch Costume ("idle")
        wait (0.1) seconds
        wait (0.15) seconds
        prepare
        Switch Costume ("anim8")
        wait (0.1) seconds
        Switch Costume ("anim9")
        wait (0.1) seconds
        Switch Costume ("anim10")
        wait (0.1) seconds
        Switch Costume ("anim11")
        wait (0.1) seconds
        Switch Costume ("idle")
        wait (0.1) seconds
```

---

<a id="script-009"></a>

### 009. define play loop %s

Category: `custom block definition` · Root block ID: `pC` · [Open `.scr`](scripts/009_define_play_loop_arg.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 009 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: pC
# Workspace position: (x=637, y=574)
# Code blocks in script: 20 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        same
    if (arg(loop) = 2) then:
        same
    if (arg(loop) = 3) then:
        crazy (0.07)
    if (arg(loop) = 4) then:
        crazy (0.07)
```

---

<a id="script-010"></a>

### 010. define prepare

Category: `custom block definition` · Root block ID: `|Rff=D[JNbtKv2!cndFQ` · [Open `.scr`](scripts/010_define_prepare.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 010 | custom block definition
# Entry: define prepare
# Root Scratch block ID: |Rff=D[JNbtKv2!cndFQ
# Workspace position: (x=1458, y=640)
# Code blocks in script: 8 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define prepare
    Switch Costume ("anim")
    wait (0.1) seconds
    Switch Costume ("anim2")
    wait (0.1) seconds
    Switch Costume ("anim3")
    wait (0.1) seconds
```

---

<a id="script-011"></a>

### 011. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `2!tK~3s#R#G}6o1iyPe3` · [Open `.scr`](scripts/011_when_I_receive_Start_Polo.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: 2!tK~3s#R#G}6o1iyPe3
# Workspace position: (x=1701, y=642)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 17) = 1) and (`MuteEnable`[id:SNtezWau] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:weDzuZch]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:weDzuZch]) = 0) then:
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

<a id="script-012"></a>

### 012. define loop stuff %s

Category: `custom block definition` · Root block ID: `#AO:-uyCxTXZcf%Q.4j2` · [Open `.scr`](scripts/012_define_loop_stuff_arg.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 012 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: #AO:-uyCxTXZcf%Q.4j2
# Workspace position: (x=-455, y=1135)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 17) = 1) then:
        set `MuteEnable`[id:SNtezWau] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-013"></a>

### 013. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `JD` · [Open `.scr`](scripts/013_when_I_receive_Loop_1.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: JD
# Workspace position: (x=39, y=1266)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-014"></a>

### 014. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `JG` · [Open `.scr`](scripts/014_when_I_receive_Loop_2.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 014 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: JG
# Workspace position: (x=292, y=1267)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-015"></a>

### 015. define crazy %s

Category: `custom block definition` · Root block ID: `HQVB53I9{^u.XXg%ZFKX` · [Open `.scr`](scripts/015_define_crazy_arg.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 015 | custom block definition
# Entry: define crazy %s
# Root Scratch block ID: HQVB53I9{^u.XXg%ZFKX
# Workspace position: (x=832, y=1373)
# Code blocks in script: 113 | body lines: 78
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define crazy (delay)
    Switch Costume ("anim???")
    wait (arg(delay)) seconds
    Switch Costume ("anim???2")
    wait (arg(delay)) seconds
    Switch Costume ("anim???3")
    wait (arg(delay)) seconds
    Switch Costume ("anim???4")
    wait (arg(delay)) seconds
    Switch Costume ("anim???5")
    wait (arg(delay)) seconds
    Switch Costume ("anim???6")
    wait (arg(delay)) seconds
    Switch Costume ("anim???3")
    wait (arg(delay)) seconds
    Switch Costume ("anim???4")
    wait (arg(delay)) seconds
    yadayadayada (arg(delay) + -0.005) (2)
    Switch Costume ("anim???5")
    wait (arg(delay)) seconds
    Switch Costume ("anim???6")
    wait (arg(delay)) seconds
    Switch Costume ("anim???3")
    wait (arg(delay)) seconds
    Switch Costume ("anim???4")
    wait (arg(delay)) seconds
    Switch Costume ("anim???")
    wait (arg(delay)) seconds
    Switch Costume ("anim???2")
    wait (arg(delay)) seconds
    Switch Costume ("anim???3")
    wait (arg(delay)) seconds
    Switch Costume ("anim???4")
    wait (arg(delay)) seconds
    yadayadayada (arg(delay) + 0) (2)
    Switch Costume ("anim???")
    wait (arg(delay)) seconds
    Switch Costume ("anim???2")
    wait (arg(delay)) seconds
    Switch Costume ("anim???")
    wait (arg(delay)) seconds
    Switch Costume ("anim???2")
    wait (arg(delay)) seconds
    Switch Costume ("anim???3")
    wait (arg(delay)) seconds
    Switch Costume ("anim???4")
    wait (arg(delay)) seconds
    Switch Costume ("anim???5")
    wait (arg(delay)) seconds
    Switch Costume ("anim???6")
    wait (arg(delay)) seconds
    repeat (2) times:
        Switch Costume ("anim???")
        wait (arg(delay)) seconds
        Switch Costume ("anim???2")
        wait (arg(delay)) seconds
        Switch Costume ("anim???5")
        wait (arg(delay)) seconds
        Switch Costume ("anim???6")
        wait (arg(delay)) seconds
    yadayadayada (arg(delay) + -0.005) (3)
    repeat (2) times:
        Switch Costume ("anim???")
        wait (0) seconds
        Switch Costume ("anim???8")
        wait (0) seconds
        Switch Costume ("anim???5")
        wait (0) seconds
        Switch Costume ("anim???8")
        wait (0) seconds
        Switch Costume ("anim???9")
        wait (0) seconds
        Switch Costume ("anim???8")
        wait (0) seconds
        Switch Costume ("anim???11")
        wait (0) seconds
        Switch Costume ("anim???8")
        wait (0) seconds
```

---

<a id="script-016"></a>

### 016. when this sprite clicked

Category: `click hat` · Root block ID: `Jy` · [Open `.scr`](scripts/016_when_this_sprite_clicked.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 016 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: Jy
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

Category: `broadcast hat` · Root block ID: `JA` · [Open `.scr`](scripts/017_when_I_receive_Restart.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 017 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: JA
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

Category: `custom block definition` · Root block ID: `pL` · [Open `.scr`](scripts/018_define_go_down.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 018 | custom block definition
# Entry: define go down
# Root Scratch block ID: pL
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
    set `Graphics`[id:eaoEkJ3F] to (0)
    replace item (17) of @Characters with (0)
    repeat (10) times:
        change `Graphics`[id:eaoEkJ3F] by (-4)
        change y by (`Graphics`[id:eaoEkJ3F])
    hide
```

---

<a id="script-019"></a>

### 019. define yadayadayada %s %s

Category: `custom block definition` · Root block ID: `},48e~nED9nO_:GnKN4c` · [Open `.scr`](scripts/019_define_yadayadayada_arg_arg.scr)

```text
# Target: White (Wenda) (Sprite)
# Script 019 | custom block definition
# Entry: define yadayadayada %s %s
# Root Scratch block ID: },48e~nED9nO_:GnKN4c
# Workspace position: (x=1529, y=2220)
# Code blocks in script: 36 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define yadayadayada (ya delay) (repeat)
    repeat (arg(repeat)) times:
        Switch Costume ("anim???9")
        wait (arg(ya delay) / 2) seconds
        Switch Costume ("anim???10")
        wait (arg(ya delay) / 2) seconds
        Switch Costume ("anim???7")
        wait (arg(ya delay) / 2) seconds
        Switch Costume ("anim???8")
        wait (arg(ya delay) / 2) seconds
        Switch Costume ("anim???11")
        wait (arg(ya delay) / 2) seconds
        Switch Costume ("anim???12")
        wait (arg(ya delay) / 2) seconds
        Switch Costume ("anim???7")
        wait (arg(ya delay) / 2) seconds
        Switch Costume ("anim???8")
        wait (arg(ya delay) / 2) seconds
```
