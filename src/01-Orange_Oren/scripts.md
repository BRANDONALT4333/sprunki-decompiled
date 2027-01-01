# All scripts — Orange (Oren)

Target folder: [`01-Orange_Oren/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive Start Polo](#script-001) — `broadcast hat` — 26 lines · [`.scr`](scripts/001_when_I_receive_Start_Polo.scr)
- [002. when I receive Start Polo](#script-002) — `broadcast hat` — 18 lines · [`.scr`](scripts/002_when_I_receive_Start_Polo.scr)
- [003. define Stuff %s](#script-003) — `custom block definition` — 9 lines · [`.scr`](scripts/003_define_Stuff_arg.scr)
- [004. when green flag clicked](#script-004) — `green-flag hat` — 2 lines · [`.scr`](scripts/004_when_green_flag_clicked.scr)
- [005. define boom %s](#script-005) — `custom block definition` — 15 lines · [`.scr`](scripts/005_define_boom_arg.scr)
- [006. define play loop %s](#script-006) — `custom block definition` — 12 lines · [`.scr`](scripts/006_define_play_loop_arg.scr)
- [007. stack procedures_call](#script-007) — `top-level stack (no event hat)` — 16 lines · [`.scr`](scripts/007_stack_procedures_call.scr)
- [008. define loop stuff %s](#script-008) — `custom block definition` — 7 lines · [`.scr`](scripts/008_define_loop_stuff_arg.scr)
- [009. when I receive Loop 1](#script-009) — `broadcast hat` — 2 lines · [`.scr`](scripts/009_when_I_receive_Loop_1.scr)
- [010. define same](#script-010) — `custom block definition` — 25 lines · [`.scr`](scripts/010_define_same.scr)
- [011. when I receive Loop 2](#script-011) — `broadcast hat` — 2 lines · [`.scr`](scripts/011_when_I_receive_Loop_2.scr)
- [012. define delay kick](#script-012) — `custom block definition` — 10 lines · [`.scr`](scripts/012_define_delay_kick.scr)
- [013. define same2](#script-013) — `custom block definition` — 6 lines · [`.scr`](scripts/013_define_same2.scr)
- [014. define Switch Costume %s](#script-014) — `custom block definition` — 10 lines · [`.scr`](scripts/014_define_Switch_Costume_arg.scr)
- [015. when I receive Kill someone](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Kill_someone.scr)
- [016. when this sprite clicked](#script-016) — `click hat` — 2 lines · [`.scr`](scripts/016_when_this_sprite_clicked.scr)
- [017. when I receive Phase 2](#script-017) — `broadcast hat` — 3 lines · [`.scr`](scripts/017_when_I_receive_Phase_2.scr)
- [018. when I receive Restart](#script-018) — `broadcast hat` — 3 lines · [`.scr`](scripts/018_when_I_receive_Restart.scr)
- [019. when green flag clicked](#script-019) — `green-flag hat` — 3 lines · [`.scr`](scripts/019_when_green_flag_clicked.scr)
- [020. define go down](#script-020) — `custom block definition` — 16 lines · [`.scr`](scripts/020_define_go_down.scr)
- [021. define function](#script-021) — `custom block definition` — 4 lines · [`.scr`](scripts/021_define_function.scr)

---

<a id="script-001"></a>

### 001. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `:xN%^Qr-=%CRe;)MC?wt` · [Open `.scr`](scripts/001_when_I_receive_Start_Polo.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: :xN%^Qr-=%CRe;)MC?wt
# Workspace position: (x=2196, y=-316)
# Code blocks in script: 36 | body lines: 26
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: Constantly disables the polo if it is muted, or enables it if it is not muted.
when I receive "Start Polo"
forever:
    if ((item(@Characters, 1) = 1) and (`MuteEnable` = 1)) then:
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

<a id="script-002"></a>

### 002. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `C/` · [Open `.scr`](scripts/002_when_I_receive_Start_Polo.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: C/
# Workspace position: (x=171, y=-241)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 1) then:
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
    replace item (1) of @Characters with (1)
```

---

<a id="script-003"></a>

### 003. define Stuff %s

Category: `custom block definition` · Root block ID: `BgJ(`-mHOc%I,oNdx;N{` · [Open `.scr`](scripts/003_define_Stuff_arg.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 003 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: BgJ(`-mHOc%I,oNdx;N{
# Workspace position: (x=1575, y=-168)
# Code blocks in script: 11 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: Plays the sound for each loop, and disables the polo if it is muted.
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

### 004. when green flag clicked

Category: `green-flag hat` · Root block ID: `C-` · [Open `.scr`](scripts/004_when_green_flag_clicked.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 004 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: C-
# Workspace position: (x=-54, y=46)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-005"></a>

### 005. define boom %s

Category: `custom block definition` · Root block ID: `gp1``*P=7QYxPDIN)j[p` · [Open `.scr`](scripts/005_define_boom_arg.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 005 | custom block definition
# Entry: define boom %s
# Root Scratch block ID: gp1``*P=7QYxPDIN)j[p
# Workspace position: (x=1217, y=138)
# Code blocks in script: 18 | body lines: 15
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define boom (length)
    Switch Costume ("anim")
    wait (0.1) seconds
    Switch Costume ("anim2")
    wait (0.1) seconds
    Switch Costume ("anim3")
    wait (0.1) seconds
    Switch Costume ("anim4")
    wait (0.1) seconds
    Switch Costume ("anim5")
    wait (0.1) seconds
    Switch Costume ("anim6")
    if (arg(length) > 6) then:
        wait (0.1) seconds
        Switch Costume ("idle")
```

---

<a id="script-006"></a>

### 006. define play loop %s

Category: `custom block definition` · Root block ID: `l4` · [Open `.scr`](scripts/006_define_play_loop_arg.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 006 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: l4
# Workspace position: (x=682, y=200)
# Code blocks in script: 20 | body lines: 12
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    # Scratch note: Animation for loop 1
    if (arg(loop) = 1) then:
        same
    # Scratch note: Animation for loop 2
    if (arg(loop) = 2) then:
        same
    if (arg(loop) = 3) then:
        same2
    if (arg(loop) = 4) then:
        same2
```

---

<a id="script-007"></a>

### 007. stack procedures_call

Category: `top-level stack (no event hat)` · Root block ID: `J#ih2w=SNd,,B*T~*A=U` · [Open `.scr`](scripts/007_stack_procedures_call.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 007 | top-level stack (no event hat)
# Entry: stack procedures_call
# Root Scratch block ID: J#ih2w=SNd,,B*T~*A=U
# Workspace position: (x=1602, y=417)
# Code blocks in script: 3 | body lines: 16
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: --READ THIS PLEASE--
#   (you can delete these 2 blocks after)
#
#   - These 2 blocks do the same thing, but the red block will only change the costume if the polo is not muted.
#
#   - Use the red block instead of the purple one when making animations.
#
#   - If you don't use the red block, the polo will try to do it's animation while muted, and that will cause it to stutter
#
#   - The only drawback to using the red block is that you have to type in the name of the costume instead of selecting it from the drop-down menu that the purple block has.
#
#   - If you have any questions, ask me in the comments.
#
#   ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓
Switch Costume (0)
switch costume to ("idle")
```

---

<a id="script-008"></a>

### 008. define loop stuff %s

Category: `custom block definition` · Root block ID: `!?J~EC~=HK78z8{y66hs` · [Open `.scr`](scripts/008_define_loop_stuff_arg.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 008 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: !?J~EC~=HK78z8{y66hs
# Workspace position: (x=-592, y=816)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 1) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-009"></a>

### 009. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `Dh` · [Open `.scr`](scripts/009_when_I_receive_Loop_1.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: Dh
# Workspace position: (x=74, y=830)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-010"></a>

### 010. define same

Category: `custom block definition` · Root block ID: `j+:nJL,+17=2!wde^#{n` · [Open `.scr`](scripts/010_define_same.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 010 | custom block definition
# Entry: define same
# Root Scratch block ID: j+:nJL,+17=2!wde^#{n
# Workspace position: (x=1266, y=1030)
# Code blocks in script: 26 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same
    Switch Costume ("anim3")
    wait (0.1) seconds
    Switch Costume ("anim4")
    wait (0.1) seconds
    Switch Costume ("anim5")
    wait (0.1) seconds
    Switch Costume ("anim6")
    wait (0.1) seconds
    Switch Costume ("idle")
    wait (0.1) seconds
    boom (6)
    boom (7)
    wait (0.1) seconds
    boom (7)
    wait (0.1) seconds
    boom (6)
    boom (7)
    Switch Costume ("anim4")
    wait (0.1) seconds
    Switch Costume ("anim6")
    wait (0.1) seconds
    Switch Costume ("anim")
    wait (0.1) seconds
    Switch Costume ("anim2")
```

---

<a id="script-011"></a>

### 011. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `Dk` · [Open `.scr`](scripts/011_when_I_receive_Loop_2.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: Dk
# Workspace position: (x=52, y=1047)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-012"></a>

### 012. define delay kick

Category: `custom block definition` · Root block ID: `c.`gI|#nN)_Xww0qQ+e$` · [Open `.scr`](scripts/012_define_delay_kick.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 012 | custom block definition
# Entry: define delay kick
# Root Scratch block ID: c.`gI|#nN)_Xww0qQ+e$
# Workspace position: (x=923, y=1065)
# Code blocks in script: 11 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define delay kick
    Switch Costume ("anim???")
    wait (0.1) seconds
    Switch Costume ("anim???2")
    wait (0.1) seconds
    Switch Costume ("anim???3")
    wait (0.1) seconds
    Switch Costume ("anim???4")
    wait (0.1) seconds
    Switch Costume ("idle2")
```

---

<a id="script-013"></a>

### 013. define same2

Category: `custom block definition` · Root block ID: `O[uAv.tV,}s^C0*yxwl6` · [Open `.scr`](scripts/013_define_same2.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 013 | custom block definition
# Entry: define same2
# Root Scratch block ID: O[uAv.tV,}s^C0*yxwl6
# Workspace position: (x=567, y=1072)
# Code blocks in script: 7 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same2
    repeat (4) times:
        delay kick
        wait (0.15) seconds
        delay kick
        delay kick
```

---

<a id="script-014"></a>

### 014. define Switch Costume %s

Category: `custom block definition` · Root block ID: `)H8|67[Z+PoXyu+X$5vP` · [Open `.scr`](scripts/014_define_Switch_Costume_arg.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 014 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: )H8|67[Z+PoXyu+X$5vP
# Workspace position: (x=1733, y=1174)
# Code blocks in script: 15 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: This is the code for the previously mentioned red block. First, it checks if the current polo that this sprite is located on is muted. Then it either sets this sprite to the specified costume, or sets it to the default.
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

<a id="script-015"></a>

### 015. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `PGD}`!-D3D#Zu5(J$=Ad` · [Open `.scr`](scripts/015_when_I_receive_Kill_someone.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: PGD}`!-D3D#Zu5(J$=Ad
# Workspace position: (x=2367, y=1287)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`) then:
    go down
```

---

<a id="script-016"></a>

### 016. when this sprite clicked

Category: `click hat` · Root block ID: `Dc` · [Open `.scr`](scripts/016_when_this_sprite_clicked.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 016 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: Dc
# Workspace position: (x=8, y=1478)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-017"></a>

### 017. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `My(;-9}:IX-NCG2Dk=cN` · [Open `.scr`](scripts/017_when_I_receive_Phase_2.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 017 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: My(;-9}:IX-NCG2Dk=cN
# Workspace position: (x=-308, y=1757)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-018"></a>

### 018. when I receive Restart

Category: `broadcast hat` · Root block ID: `De` · [Open `.scr`](scripts/018_when_I_receive_Restart.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 018 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: De
# Workspace position: (x=96, y=1774)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-019"></a>

### 019. when green flag clicked

Category: `green-flag hat` · Root block ID: `78])d,ieZBa@6oA^Y95_` · [Open `.scr`](scripts/019_when_green_flag_clicked.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 019 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: 78])d,ieZBa@6oA^Y95_
# Workspace position: (x=1746, y=1977)
# Code blocks in script: 2 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
# Scratch note: Update: change this to a  0 if you want to override the system above.
set `Freeze Muted Polos?` to (1)
```

---

<a id="script-020"></a>

### 020. define go down

Category: `custom block definition` · Root block ID: `l%` · [Open `.scr`](scripts/020_define_go_down.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 020 | custom block definition
# Entry: define go down
# Root Scratch block ID: l%
# Workspace position: (x=48, y=2009)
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
    replace item (1) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```

---

<a id="script-021"></a>

### 021. define function

Category: `custom block definition` · Root block ID: `@rWI9p9[|R~T)Nwt/|jX` · [Open `.scr`](scripts/021_define_function.scr)

```text
# Target: Orange (Oren) (Sprite)
# Script 021 | custom block definition
# Entry: define function
# Root Scratch block ID: @rWI9p9[|R~T)Nwt/|jX
# Workspace position: (x=525, y=2386)
# Code blocks in script: 4 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: When you remove a soloed character, the rest get unmuted
define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```
