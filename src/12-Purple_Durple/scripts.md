# All scripts — Purple (Durple)

Target folder: [`12-Purple_Durple/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Stuff %s](#script-001) — `custom block definition` — 8 lines · [`.scr`](scripts/001_define_Stuff_arg.scr)
- [002. define function](#script-002) — `custom block definition` — 3 lines · [`.scr`](scripts/002_define_function.scr)
- [003. when green flag clicked](#script-003) — `green-flag hat` — 2 lines · [`.scr`](scripts/003_when_green_flag_clicked.scr)
- [004. when I receive Kill someone](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Kill_someone.scr)
- [005. when I receive Start Polo](#script-005) — `broadcast hat` — 18 lines · [`.scr`](scripts/005_when_I_receive_Start_Polo.scr)
- [006. define play loop %s](#script-006) — `custom block definition` — 110 lines · [`.scr`](scripts/006_define_play_loop_arg.scr)
- [007. define Switch Costume %s](#script-007) — `custom block definition` — 9 lines · [`.scr`](scripts/007_define_Switch_Costume_arg.scr)
- [008. when I receive Phase 2](#script-008) — `broadcast hat` — 3 lines · [`.scr`](scripts/008_when_I_receive_Phase_2.scr)
- [009. when I receive Start Polo](#script-009) — `broadcast hat` — 25 lines · [`.scr`](scripts/009_when_I_receive_Start_Polo.scr)
- [010. define loop stuff %s](#script-010) — `custom block definition` — 7 lines · [`.scr`](scripts/010_define_loop_stuff_arg.scr)
- [011. when I receive Loop 1](#script-011) — `broadcast hat` — 2 lines · [`.scr`](scripts/011_when_I_receive_Loop_1.scr)
- [012. define waah](#script-012) — `custom block definition` — 12 lines · [`.scr`](scripts/012_define_waah.scr)
- [013. when I receive Loop 2](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_2.scr)
- [014. when this sprite clicked](#script-014) — `click hat` — 2 lines · [`.scr`](scripts/014_when_this_sprite_clicked.scr)
- [015. when I receive Restart](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Restart.scr)
- [016. stack procedures_call](#script-016) — `top-level stack (no event hat)` — 25 lines · [`.scr`](scripts/016_stack_procedures_call.scr)
- [017. define go down](#script-017) — `custom block definition` — 16 lines · [`.scr`](scripts/017_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define Stuff %s

Category: `custom block definition` · Root block ID: `D/U3eH%XRH(xiX+0W!CQ` · [Open `.scr`](scripts/001_define_Stuff_arg.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 001 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: D/U3eH%XRH(xiX+0W!CQ
# Workspace position: (x=1353, y=-355)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:wQIwIwX0]) = 0) then:
        set volume to (0) %
        set brightness effect to (-35)
    else:
        set brightness effect to (0)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-002"></a>

### 002. define function

Category: `custom block definition` · Root block ID: `nR%tihR4L~m7HZI/z6Z=` · [Open `.scr`](scripts/002_define_function.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 002 | custom block definition
# Entry: define function
# Root Scratch block ID: nR%tihR4L~m7HZI/z6Z=
# Workspace position: (x=498, y=-176)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:wQIwIwX0])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-003"></a>

### 003. when green flag clicked

Category: `green-flag hat` · Root block ID: `Hm` · [Open `.scr`](scripts/003_when_green_flag_clicked.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 003 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Hm
# Workspace position: (x=66, y=-132)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-004"></a>

### 004. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `rwlf{0L.-x9{fIph/uW:` · [Open `.scr`](scripts/004_when_I_receive_Kill_someone.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: rwlf{0L.-x9{fIph/uW:
# Workspace position: (x=-395, y=-78)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:wQIwIwX0]) then:
    go down
```

---

<a id="script-005"></a>

### 005. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `Ho` · [Open `.scr`](scripts/005_when_I_receive_Start_Polo.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 005 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: Ho
# Workspace position: (x=48, y=34)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 12) then:
    set `MuteEnable`[id:CrrKy2k4] to (0)
    set `Polo Im On RN`[id:wQIwIwX0] to (`Polo number`)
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
    replace item (12) of @Characters with (1)
```

---

<a id="script-006"></a>

### 006. define play loop %s

Category: `custom block definition` · Root block ID: `op` · [Open `.scr`](scripts/006_define_play_loop_arg.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 006 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: op
# Workspace position: (x=554, y=134)
# Code blocks in script: 120 | body lines: 110
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        wait (1) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("idle")
        wait (0.6) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("idle")
        wait (0.1) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("idle")
        wait (0.3) seconds
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (0) seconds
        Switch Costume ("anim8")
        wait (0.1) seconds
        Switch Costume ("anim9")
        wait (0) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (0) seconds
        Switch Costume ("anim10")
        wait (0.1) seconds
        Switch Costume ("anim11")
        wait (0.3) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (0.1) seconds
        Switch Costume ("anim8")
        wait (0.1) seconds
        Switch Costume ("anim9")
        wait (0.1) seconds
        Switch Costume ("anim12")
        wait (0.1) seconds
        Switch Costume ("anim13")
        wait (0.3) seconds
        Switch Costume ("anim14")
        wait (0.1) seconds
        Switch Costume ("idle")
    if (arg(loop) = 2) then:
        wait (1) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim15")
        wait (0.6) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("idle")
        wait (0.5) seconds
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (0) seconds
        Switch Costume ("anim8")
        wait (0.1) seconds
        Switch Costume ("anim9")
        wait (0) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (0) seconds
        Switch Costume ("anim10")
        wait (0.1) seconds
        Switch Costume ("anim11")
        wait (0.3) seconds
        Switch Costume ("anim6")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (0.1) seconds
        Switch Costume ("anim8")
        wait (0.1) seconds
        Switch Costume ("anim9")
        wait (0.1) seconds
        Switch Costume ("anim12")
        wait (0.1) seconds
        Switch Costume ("anim13")
        wait (0.3) seconds
        Switch Costume ("anim14")
        wait (0.1) seconds
        Switch Costume ("idle")
    if (arg(loop) = 3) then:
        waah
        waah
    if (arg(loop) = 4) then:
        waah
        waah
```

---

<a id="script-007"></a>

### 007. define Switch Costume %s

Category: `custom block definition` · Root block ID: `Z-JOTvkN5woFvK!L!+ff` · [Open `.scr`](scripts/007_define_Switch_Costume_arg.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 007 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: Z-JOTvkN5woFvK!L!+ff
# Workspace position: (x=1771, y=135)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:wQIwIwX0]) = 1) then:
        switch costume to (arg(cos))
    else:
        if (`Freeze Muted Polos?` = 1) then:
            if (`phase` = 2) then:
                switch costume to ("idle2")
            else:
                switch costume to ("idle")
```

---

<a id="script-008"></a>

### 008. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `5P}L`e`KLUp,oOTjR(=%` · [Open `.scr`](scripts/008_when_I_receive_Phase_2.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 008 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: 5P}L`e`KLUp,oOTjR(=%
# Workspace position: (x=-339, y=160)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-009"></a>

### 009. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `bIxMbL`yMXE^~zx*XA,J` · [Open `.scr`](scripts/009_when_I_receive_Start_Polo.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 009 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: bIxMbL`yMXE^~zx*XA,J
# Workspace position: (x=1506, y=719)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 12) = 1) and (`MuteEnable`[id:CrrKy2k4] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:wQIwIwX0]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:wQIwIwX0]) = 0) then:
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

Category: `custom block definition` · Root block ID: `xxBLlbKjI`VroH0ww/CT` · [Open `.scr`](scripts/010_define_loop_stuff_arg.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 010 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: xxBLlbKjI`VroH0ww/CT
# Workspace position: (x=-529, y=1057)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 12) = 1) then:
        set `MuteEnable`[id:CrrKy2k4] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-011"></a>

### 011. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `HH` · [Open `.scr`](scripts/011_when_I_receive_Loop_1.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: HH
# Workspace position: (x=43, y=1121)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-012"></a>

### 012. define waah

Category: `custom block definition` · Root block ID: `9|!{++xE1_CE9V?+QG/)` · [Open `.scr`](scripts/012_define_waah.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 012 | custom block definition
# Entry: define waah
# Root Scratch block ID: 9|!{++xE1_CE9V?+QG/)
# Workspace position: (x=1009, y=1128)
# Code blocks in script: 13 | body lines: 12
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define waah
    Switch Costume ("anim???")
    wait (0.1) seconds
    Switch Costume ("anim???2")
    wait (0.1) seconds
    Switch Costume ("anim???3")
    wait (0.1) seconds
    repeat (30) times:
        Switch Costume ("anim???4")
        wait (0) seconds
        Switch Costume ("anim???5")
        wait (0) seconds
```

---

<a id="script-013"></a>

### 013. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `HK` · [Open `.scr`](scripts/013_when_I_receive_Loop_2.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: HK
# Workspace position: (x=55, y=1288)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-014"></a>

### 014. when this sprite clicked

Category: `click hat` · Root block ID: `HC` · [Open `.scr`](scripts/014_when_this_sprite_clicked.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 014 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: HC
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

Category: `broadcast hat` · Root block ID: `HE` · [Open `.scr`](scripts/015_when_I_receive_Restart.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: HE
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

### 016. stack procedures_call

Category: `top-level stack (no event hat)` · Root block ID: `YaiziRDUS=[yQ3Vpp@67` · [Open `.scr`](scripts/016_stack_procedures_call.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 016 | top-level stack (no event hat)
# Entry: stack procedures_call
# Root Scratch block ID: YaiziRDUS=[yQ3Vpp@67
# Workspace position: (x=986, y=2005)
# Code blocks in script: 24 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: unused new animation
Switch Costume ("anim???")
wait (0.1) seconds
Switch Costume ("anim???2")
wait (0.1) seconds
Switch Costume ("anim???6")
wait (0.1) seconds
repeat (15) times:
    Switch Costume ("anim???7")
    wait (0) seconds
    Switch Costume ("anim???8")
    wait (0) seconds
Switch Costume ("anim???9")
wait (0) seconds
Switch Costume ("anim???11")
wait (0) seconds
Switch Costume ("anim???10")
wait (0) seconds
Switch Costume ("anim???12")
wait (0) seconds
repeat (14) times:
    Switch Costume ("anim???4")
    wait (0) seconds
    Switch Costume ("anim???5")
    wait (0) seconds
```

---

<a id="script-017"></a>

### 017. define go down

Category: `custom block definition` · Root block ID: `oy` · [Open `.scr`](scripts/017_define_go_down.scr)

```text
# Target: Purple (Durple) (Sprite)
# Script 017 | custom block definition
# Entry: define go down
# Root Scratch block ID: oy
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
    set `Graphics`[id:5oOPFqSV] to (0)
    replace item (12) of @Characters with (0)
    repeat (10) times:
        change `Graphics`[id:5oOPFqSV] by (-4)
        change y by (`Graphics`[id:5oOPFqSV])
    hide
```
