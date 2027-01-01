# All scripts — Silver (Clukr)

Target folder: [`03-Silver_Clukr/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive Kill someone](#script-001) — `broadcast hat` — 3 lines · [`.scr`](scripts/001_when_I_receive_Kill_someone.scr)
- [002. when I receive Phase 2](#script-002) — `broadcast hat` — 3 lines · [`.scr`](scripts/002_when_I_receive_Phase_2.scr)
- [003. define Stuff %s](#script-003) — `custom block definition` — 8 lines · [`.scr`](scripts/003_define_Stuff_arg.scr)
- [004. when green flag clicked](#script-004) — `green-flag hat` — 2 lines · [`.scr`](scripts/004_when_green_flag_clicked.scr)
- [005. define Switch Costume %s](#script-005) — `custom block definition` — 9 lines · [`.scr`](scripts/005_define_Switch_Costume_arg.scr)
- [006. when I receive Start Polo](#script-006) — `broadcast hat` — 18 lines · [`.scr`](scripts/006_when_I_receive_Start_Polo.scr)
- [007. define play loop %s](#script-007) — `custom block definition` — 10 lines · [`.scr`](scripts/007_define_play_loop_arg.scr)
- [008. define same](#script-008) — `custom block definition` — 18 lines · [`.scr`](scripts/008_define_same.scr)
- [009. when I receive Start Polo](#script-009) — `broadcast hat` — 25 lines · [`.scr`](scripts/009_when_I_receive_Start_Polo.scr)
- [010. define function](#script-010) — `custom block definition` — 3 lines · [`.scr`](scripts/010_define_function.scr)
- [011. define loop stuff %s](#script-011) — `custom block definition` — 7 lines · [`.scr`](scripts/011_define_loop_stuff_arg.scr)
- [012. define knock knock](#script-012) — `custom block definition` — 12 lines · [`.scr`](scripts/012_define_knock_knock.scr)
- [013. when I receive Loop 2](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_2.scr)
- [014. when I receive Loop 1](#script-014) — `broadcast hat` — 2 lines · [`.scr`](scripts/014_when_I_receive_Loop_1.scr)
- [015. when I receive Restart](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Restart.scr)
- [016. when this sprite clicked](#script-016) — `click hat` — 2 lines · [`.scr`](scripts/016_when_this_sprite_clicked.scr)
- [017. define go down](#script-017) — `custom block definition` — 16 lines · [`.scr`](scripts/017_define_go_down.scr)

---

<a id="script-001"></a>

### 001. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `xkCE5?i{w;YrpO~F#m3R` · [Open `.scr`](scripts/001_when_I_receive_Kill_someone.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: xkCE5?i{w;YrpO~F#m3R
# Workspace position: (x=-441, y=-175)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:ygT1HrYK]) then:
    go down
```

---

<a id="script-002"></a>

### 002. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `jsBRa}?2HiG@,6dk(x*P` · [Open `.scr`](scripts/002_when_I_receive_Phase_2.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: jsBRa}?2HiG@,6dk(x*P
# Workspace position: (x=41, y=-144)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-003"></a>

### 003. define Stuff %s

Category: `custom block definition` · Root block ID: `O=KFctmB)`%4_KDQS[?R` · [Open `.scr`](scripts/003_define_Stuff_arg.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 003 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: O=KFctmB)`%4_KDQS[?R
# Workspace position: (x=473, y=-61)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:ygT1HrYK]) = 0) then:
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

Category: `green-flag hat` · Root block ID: `D2` · [Open `.scr`](scripts/004_when_green_flag_clicked.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 004 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: D2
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

Category: `custom block definition` · Root block ID: `DmZSKp[kUC{3gy6,o0Ny` · [Open `.scr`](scripts/005_define_Switch_Costume_arg.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 005 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: DmZSKp[kUC{3gy6,o0Ny
# Workspace position: (x=1933, y=268)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:ygT1HrYK]) = 1) then:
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

Category: `broadcast hat` · Root block ID: `D4` · [Open `.scr`](scripts/006_when_I_receive_Start_Polo.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: D4
# Workspace position: (x=162, y=365)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 3) then:
    set `MuteEnable`[id:kfNIzUbP] to (0)
    set `Polo Im On RN`[id:ygT1HrYK] to (`Polo number`)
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
    replace item (3) of @Characters with (1)
```

---

<a id="script-007"></a>

### 007. define play loop %s

Category: `custom block definition` · Root block ID: `mi` · [Open `.scr`](scripts/007_define_play_loop_arg.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 007 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: mi
# Workspace position: (x=810, y=570)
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
        knock knock
    if (arg(loop) = 4) then:
        knock knock
```

---

<a id="script-008"></a>

### 008. define same

Category: `custom block definition` · Root block ID: `f[v{F4.7j7$yTl{{wa.^` · [Open `.scr`](scripts/008_define_same.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 008 | custom block definition
# Entry: define same
# Root Scratch block ID: f[v{F4.7j7$yTl{{wa.^
# Workspace position: (x=1252, y=573)
# Code blocks in script: 19 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same
    repeat (4) times:
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.2) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.2) seconds
```

---

<a id="script-009"></a>

### 009. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `zdK5}co|_yzIH+/0eV7n` · [Open `.scr`](scripts/009_when_I_receive_Start_Polo.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: zdK5}co|_yzIH+/0eV7n
# Workspace position: (x=1980, y=927)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 3) = 1) and (`MuteEnable`[id:kfNIzUbP] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:ygT1HrYK]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:ygT1HrYK]) = 0) then:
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

### 010. define function

Category: `custom block definition` · Root block ID: `HGY428{c*WuRq0b)B@Xp` · [Open `.scr`](scripts/010_define_function.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 010 | custom block definition
# Entry: define function
# Root Scratch block ID: HGY428{c*WuRq0b)B@Xp
# Workspace position: (x=-366, y=966)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:ygT1HrYK])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-011"></a>

### 011. define loop stuff %s

Category: `custom block definition` · Root block ID: `_Z?|Xzv4DLx+,)ToU}Oi` · [Open `.scr`](scripts/011_define_loop_stuff_arg.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 011 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: _Z?|Xzv4DLx+,)ToU}Oi
# Workspace position: (x=-663, y=1233)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 3) = 1) then:
        set `MuteEnable`[id:kfNIzUbP] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-012"></a>

### 012. define knock knock

Category: `custom block definition` · Root block ID: `ZZCmu|NuNkhOHY:R7tJV` · [Open `.scr`](scripts/012_define_knock_knock.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 012 | custom block definition
# Entry: define knock knock
# Root Scratch block ID: ZZCmu|NuNkhOHY:R7tJV
# Workspace position: (x=874, y=1367)
# Code blocks in script: 13 | body lines: 12
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define knock knock
    repeat (16) times:
        Switch Costume ("anim???")
        wait (0) seconds
        Switch Costume ("anim???")
        wait (0) seconds
        Switch Costume ("anim???3")
        wait (0) seconds
        Switch Costume ("anim???4")
        wait (0.16) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
```

---

<a id="script-013"></a>

### 013. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `D[` · [Open `.scr`](scripts/013_when_I_receive_Loop_2.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: D[
# Workspace position: (x=194, y=1483)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-014"></a>

### 014. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `D=` · [Open `.scr`](scripts/014_when_I_receive_Loop_1.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 014 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: D=
# Workspace position: (x=-56, y=1486)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-015"></a>

### 015. when I receive Restart

Category: `broadcast hat` · Root block ID: `D/` · [Open `.scr`](scripts/015_when_I_receive_Restart.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: D/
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

### 016. when this sprite clicked

Category: `click hat` · Root block ID: `D-` · [Open `.scr`](scripts/016_when_this_sprite_clicked.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 016 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: D-
# Workspace position: (x=453, y=1823)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-017"></a>

### 017. define go down

Category: `custom block definition` · Root block ID: `mr` · [Open `.scr`](scripts/017_define_go_down.scr)

```text
# Target: Silver (Clukr) (Sprite)
# Script 017 | custom block definition
# Entry: define go down
# Root Scratch block ID: mr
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
    set `Graphics`[id:wOF3kiLF] to (0)
    replace item (3) of @Characters with (0)
    repeat (10) times:
        change `Graphics`[id:wOF3kiLF] by (-4)
        change y by (`Graphics`[id:wOF3kiLF])
    hide
```
