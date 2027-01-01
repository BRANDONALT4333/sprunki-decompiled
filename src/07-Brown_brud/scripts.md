# All scripts — Brown (brud)

Target folder: [`07-Brown_brud/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Switch Costume %s](#script-001) — `custom block definition` — 8 lines · [`.scr`](scripts/001_define_Switch_Costume_arg.scr)
- [002. when green flag clicked](#script-002) — `green-flag hat` — 2 lines · [`.scr`](scripts/002_when_green_flag_clicked.scr)
- [003. when I receive Start Polo](#script-003) — `broadcast hat` — 18 lines · [`.scr`](scripts/003_when_I_receive_Start_Polo.scr)
- [004. when I receive Phase 2](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Phase_2.scr)
- [005. define function](#script-005) — `custom block definition` — 3 lines · [`.scr`](scripts/005_define_function.scr)
- [006. define Stuff %s](#script-006) — `custom block definition` — 8 lines · [`.scr`](scripts/006_define_Stuff_arg.scr)
- [007. when I receive Kill someone](#script-007) — `broadcast hat` — 3 lines · [`.scr`](scripts/007_when_I_receive_Kill_someone.scr)
- [008. define same](#script-008) — `custom block definition` — 23 lines · [`.scr`](scripts/008_define_same.scr)
- [009. define play loop %s](#script-009) — `custom block definition` — 10 lines · [`.scr`](scripts/009_define_play_loop_arg.scr)
- [010. when I receive Start Polo](#script-010) — `broadcast hat` — 25 lines · [`.scr`](scripts/010_when_I_receive_Start_Polo.scr)
- [011. define loop stuff %s](#script-011) — `custom block definition` — 7 lines · [`.scr`](scripts/011_define_loop_stuff_arg.scr)
- [012. define gwah](#script-012) — `custom block definition` — 41 lines · [`.scr`](scripts/012_define_gwah.scr)
- [013. when I receive Loop 1](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_1.scr)
- [014. when I receive Loop 2](#script-014) — `broadcast hat` — 2 lines · [`.scr`](scripts/014_when_I_receive_Loop_2.scr)
- [015. when this sprite clicked](#script-015) — `click hat` — 2 lines · [`.scr`](scripts/015_when_this_sprite_clicked.scr)
- [016. when I receive Restart](#script-016) — `broadcast hat` — 3 lines · [`.scr`](scripts/016_when_I_receive_Restart.scr)
- [017. define go down](#script-017) — `custom block definition` — 16 lines · [`.scr`](scripts/017_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define Switch Costume %s

Category: `custom block definition` · Root block ID: `H(odyZ2Ptv;9@,h-S5a2` · [Open `.scr`](scripts/001_define_Switch_Costume_arg.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 001 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: H(odyZ2Ptv;9@,h-S5a2
# Workspace position: (x=1365, y=-320)
# Code blocks in script: 13 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:9YD7LgA4]) = 1) then:
        switch costume to (arg(cos))
    else:
        if (`phase` = 2) then:
            switch costume to ("idle2")
        else:
            switch costume to ("idle")
```

---

<a id="script-002"></a>

### 002. when green flag clicked

Category: `green-flag hat` · Root block ID: `Fq` · [Open `.scr`](scripts/002_when_green_flag_clicked.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 002 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Fq
# Workspace position: (x=-396, y=-119)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-003"></a>

### 003. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `Fs` · [Open `.scr`](scripts/003_when_I_receive_Start_Polo.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: Fs
# Workspace position: (x=25, y=-4)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 7) then:
    set `MuteEnable`[id:pnoH8keh] to (0)
    set `Polo Im On RN`[id:9YD7LgA4] to (`Polo number`)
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
    replace item (7) of @Characters with (1)
```

---

<a id="script-004"></a>

### 004. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `,t)UQL!p`I/q,A)ZwhX1` · [Open `.scr`](scripts/004_when_I_receive_Phase_2.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: ,t)UQL!p`I/q,A)ZwhX1
# Workspace position: (x=-407, y=51)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-005"></a>

### 005. define function

Category: `custom block definition` · Root block ID: `F-GN!@Nwg+2FPw4J^Eiz` · [Open `.scr`](scripts/005_define_function.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 005 | custom block definition
# Entry: define function
# Root Scratch block ID: F-GN!@Nwg+2FPw4J^Eiz
# Workspace position: (x=568, y=155)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:9YD7LgA4])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-006"></a>

### 006. define Stuff %s

Category: `custom block definition` · Root block ID: `K8P~JU4nApiq#nS!fOI2` · [Open `.scr`](scripts/006_define_Stuff_arg.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 006 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: K8P~JU4nApiq#nS!fOI2
# Workspace position: (x=1571, y=266)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:9YD7LgA4]) = 0) then:
        set volume to (0) %
        set brightness effect to (-35)
    else:
        set brightness effect to (0)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-007"></a>

### 007. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `1*q.b6!rSx_ya}a6pk+9` · [Open `.scr`](scripts/007_when_I_receive_Kill_someone.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: 1*q.b6!rSx_ya}a6pk+9
# Workspace position: (x=-415, y=292)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:9YD7LgA4]) then:
    go down
```

---

<a id="script-008"></a>

### 008. define same

Category: `custom block definition` · Root block ID: `z_R|k|C+TiUulQ+st+3#` · [Open `.scr`](scripts/008_define_same.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 008 | custom block definition
# Entry: define same
# Root Scratch block ID: z_R|k|C+TiUulQ+st+3#
# Workspace position: (x=973, y=375)
# Code blocks in script: 24 | body lines: 23
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same
    repeat (4) times:
        repeat (2) times:
            Switch Costume ("anim")
            wait (0.06) seconds
            Switch Costume ("anim2")
            wait (0.06) seconds
            Switch Costume ("anim4")
            wait (0.06) seconds
            Switch Costume ("anim5")
            wait (0.06) seconds
            Switch Costume ("anim7")
            wait (0.06) seconds
            Switch Costume ("anim8")
            wait (0.06) seconds
        Switch Costume ("anim")
        wait (0.06) seconds
        Switch Costume ("anim2")
        wait (0.06) seconds
        Switch Costume ("anim4")
        wait (0.06) seconds
        Switch Costume ("anim5")
        wait (0.06) seconds
```

---

<a id="script-009"></a>

### 009. define play loop %s

Category: `custom block definition` · Root block ID: `nb` · [Open `.scr`](scripts/009_define_play_loop_arg.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 009 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: nb
# Workspace position: (x=607, y=462)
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
        gwah
    if (arg(loop) = 4) then:
        gwah
```

---

<a id="script-010"></a>

### 010. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `w_5_!THJu0roxnUy6s1B` · [Open `.scr`](scripts/010_when_I_receive_Start_Polo.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: w_5_!THJu0roxnUy6s1B
# Workspace position: (x=1688, y=802)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 7) = 1) and (`MuteEnable`[id:pnoH8keh] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:9YD7LgA4]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:9YD7LgA4]) = 0) then:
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

Category: `custom block definition` · Root block ID: `mm[sy^9Yc!Dr=p-MywqR` · [Open `.scr`](scripts/011_define_loop_stuff_arg.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 011 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: mm[sy^9Yc!Dr=p-MywqR
# Workspace position: (x=-561, y=1080)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 7) = 1) then:
        set `MuteEnable`[id:pnoH8keh] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-012"></a>

### 012. define gwah

Category: `custom block definition` · Root block ID: `/_SL_!yZG]}f7OUU_/S-` · [Open `.scr`](scripts/012_define_gwah.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 012 | custom block definition
# Entry: define gwah
# Root Scratch block ID: /_SL_!yZG]}f7OUU_/S-
# Workspace position: (x=621, y=1200)
# Code blocks in script: 42 | body lines: 41
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define gwah
    repeat (4) times:
        Switch Costume ("anim???")
        wait (0.05) seconds
        Switch Costume ("anim???2")
        wait (0.05) seconds
        Switch Costume ("anim???3")
        wait (0.05) seconds
        Switch Costume ("anim???")
        wait (0.05) seconds
        Switch Costume ("anim???2")
        wait (0.05) seconds
        Switch Costume ("anim???3")
        wait (0.05) seconds
        Switch Costume ("anim???4")
        wait (0.07) seconds
        Switch Costume ("anim???")
        wait (0.05) seconds
        Switch Costume ("anim???2")
        wait (0.05) seconds
        repeat (2) times:
            Switch Costume ("anim???")
            wait (0.04) seconds
            Switch Costume ("anim???2")
            wait (0.04) seconds
            Switch Costume ("anim???5")
            wait (0.04) seconds
            Switch Costume ("anim???6")
            wait (0.04) seconds
            Switch Costume ("anim???7")
            wait (0.04) seconds
            Switch Costume ("anim???8")
            wait (0.04) seconds
        Switch Costume ("anim???")
        wait (0.04) seconds
        Switch Costume ("anim???2")
        wait (0.04) seconds
        Switch Costume ("anim???5")
        wait (0.04) seconds
        Switch Costume ("anim???6")
        wait (0.04) seconds
```

---

<a id="script-013"></a>

### 013. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `FL` · [Open `.scr`](scripts/013_when_I_receive_Loop_1.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: FL
# Workspace position: (x=112, y=1216)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-014"></a>

### 014. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `FO` · [Open `.scr`](scripts/014_when_I_receive_Loop_2.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 014 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: FO
# Workspace position: (x=48, y=1328)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-015"></a>

### 015. when this sprite clicked

Category: `click hat` · Root block ID: `FG` · [Open `.scr`](scripts/015_when_this_sprite_clicked.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 015 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: FG
# Workspace position: (x=48, y=1592)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-016"></a>

### 016. when I receive Restart

Category: `broadcast hat` · Root block ID: `FI` · [Open `.scr`](scripts/016_when_I_receive_Restart.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 016 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: FI
# Workspace position: (x=48, y=1768)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-017"></a>

### 017. define go down

Category: `custom block definition` · Root block ID: `nk` · [Open `.scr`](scripts/017_define_go_down.scr)

```text
# Target: Brown (brud) (Sprite)
# Script 017 | custom block definition
# Entry: define go down
# Root Scratch block ID: nk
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
    set `Graphics`[id:ojkVb8Uz] to (0)
    replace item (7) of @Characters with (0)
    repeat (10) times:
        change `Graphics`[id:ojkVb8Uz] by (-4)
        change y by (`Graphics`[id:ojkVb8Uz])
    hide
```
