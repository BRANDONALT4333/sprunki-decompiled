# All scripts — Red (Raddy)

Target folder: [`02-Red_Raddy/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Switch Costume %s](#script-001) — `custom block definition` — 9 lines · [`.scr`](scripts/001_define_Switch_Costume_arg.scr)
- [002. define Stuff %s](#script-002) — `custom block definition` — 8 lines · [`.scr`](scripts/002_define_Stuff_arg.scr)
- [003. when I receive Kill someone](#script-003) — `broadcast hat` — 3 lines · [`.scr`](scripts/003_when_I_receive_Kill_someone.scr)
- [004. when I receive Phase 2](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Phase_2.scr)
- [005. when green flag clicked](#script-005) — `green-flag hat` — 2 lines · [`.scr`](scripts/005_when_green_flag_clicked.scr)
- [006. when I receive Start Polo](#script-006) — `broadcast hat` — 18 lines · [`.scr`](scripts/006_when_I_receive_Start_Polo.scr)
- [007. define same](#script-007) — `custom block definition` — 12 lines · [`.scr`](scripts/007_define_same.scr)
- [008. define play loop %s](#script-008) — `custom block definition` — 10 lines · [`.scr`](scripts/008_define_play_loop_arg.scr)
- [009. define pssh](#script-009) — `custom block definition` — 10 lines · [`.scr`](scripts/009_define_pssh.scr)
- [010. when I receive Start Polo](#script-010) — `broadcast hat` — 25 lines · [`.scr`](scripts/010_when_I_receive_Start_Polo.scr)
- [011. define loop stuff %s](#script-011) — `custom block definition` — 7 lines · [`.scr`](scripts/011_define_loop_stuff_arg.scr)
- [012. define same again](#script-012) — `custom block definition` — 16 lines · [`.scr`](scripts/012_define_same_again.scr)
- [013. when I receive Loop 1](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_1.scr)
- [014. when I receive Loop 2](#script-014) — `broadcast hat` — 2 lines · [`.scr`](scripts/014_when_I_receive_Loop_2.scr)
- [015. when this sprite clicked](#script-015) — `click hat` — 2 lines · [`.scr`](scripts/015_when_this_sprite_clicked.scr)
- [016. when I receive Restart](#script-016) — `broadcast hat` — 3 lines · [`.scr`](scripts/016_when_I_receive_Restart.scr)
- [017. define go down](#script-017) — `custom block definition` — 19 lines · [`.scr`](scripts/017_define_go_down.scr)
- [018. define function](#script-018) — `custom block definition` — 3 lines · [`.scr`](scripts/018_define_function.scr)

---

<a id="script-001"></a>

### 001. define Switch Costume %s

Category: `custom block definition` · Root block ID: `(e4~zjaCSxi(8|k`zYBP` · [Open `.scr`](scripts/001_define_Switch_Costume_arg.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 001 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: (e4~zjaCSxi(8|k`zYBP
# Workspace position: (x=340, y=-490)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:XsmRz6zE]) = 1) then:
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

### 002. define Stuff %s

Category: `custom block definition` · Root block ID: `T6qFFaNa-5}|i@PV5+!(` · [Open `.scr`](scripts/002_define_Stuff_arg.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 002 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: T6qFFaNa-5}|i@PV5+!(
# Workspace position: (x=1044, y=-443)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:XsmRz6zE]) = 0) then:
        set volume to (0) %
        set brightness effect to (-35)
    else:
        set brightness effect to (0)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-003"></a>

### 003. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `.?)hEg24wVBPB:;KDb#K` · [Open `.scr`](scripts/003_when_I_receive_Kill_someone.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: .?)hEg24wVBPB:;KDb#K
# Workspace position: (x=-331, y=-370)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:XsmRz6zE]) then:
    go down
```

---

<a id="script-004"></a>

### 004. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `SyheG|#^/a{*O`SW6Bp1` · [Open `.scr`](scripts/004_when_I_receive_Phase_2.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: SyheG|#^/a{*O`SW6Bp1
# Workspace position: (x=-328, y=-127)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-005"></a>

### 005. when green flag clicked

Category: `green-flag hat` · Root block ID: `Du` · [Open `.scr`](scripts/005_when_green_flag_clicked.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 005 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Du
# Workspace position: (x=-248, y=103)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-006"></a>

### 006. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `Dw` · [Open `.scr`](scripts/006_when_I_receive_Start_Polo.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: Dw
# Workspace position: (x=133, y=179)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 2) then:
    set `MuteEnable`[id:85kIRnHZ] to (0)
    set `Polo Im On RN`[id:XsmRz6zE] to (`Polo number`)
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
    replace item (2) of @Characters with (1)
```

---

<a id="script-007"></a>

### 007. define same

Category: `custom block definition` · Root block ID: `Vv`Oa1HednO9}@@oB|e|` · [Open `.scr`](scripts/007_define_same.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 007 | custom block definition
# Entry: define same
# Root Scratch block ID: Vv`Oa1HednO9}@@oB|e|
# Workspace position: (x=1090, y=373)
# Code blocks in script: 13 | body lines: 12
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same
    repeat (3) times:
        wait (0.5) seconds
        pssh
        wait (0.1) seconds
    wait (0.5) seconds
    pssh
    Switch Costume ("anim2")
    wait (0.1) seconds
    Switch Costume ("anim4")
    wait (0.1) seconds
    Switch Costume ("idle")
```

---

<a id="script-008"></a>

### 008. define play loop %s

Category: `custom block definition` · Root block ID: `l=` · [Open `.scr`](scripts/008_define_play_loop_arg.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 008 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: l=
# Workspace position: (x=626, y=385)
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
        same again
    if (arg(loop) = 4) then:
        same again
```

---

<a id="script-009"></a>

### 009. define pssh

Category: `custom block definition` · Root block ID: `Lzguhg^k)8*Oa;pj1T2n` · [Open `.scr`](scripts/009_define_pssh.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 009 | custom block definition
# Entry: define pssh
# Root Scratch block ID: Lzguhg^k)8*Oa;pj1T2n
# Workspace position: (x=1403, y=389)
# Code blocks in script: 11 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define pssh
    Switch Costume ("anim")
    wait (0.1) seconds
    Switch Costume ("anim2")
    wait (0.1) seconds
    Switch Costume ("anim3")
    wait (0.1) seconds
    Switch Costume ("anim4")
    wait (0.1) seconds
    Switch Costume ("idle")
```

---

<a id="script-010"></a>

### 010. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `MWA%{7.+CP(#Hm*aP7R5` · [Open `.scr`](scripts/010_when_I_receive_Start_Polo.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: MWA%{7.+CP(#Hm*aP7R5
# Workspace position: (x=1953, y=576)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 2) = 1) and (`MuteEnable`[id:85kIRnHZ] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:XsmRz6zE]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:XsmRz6zE]) = 0) then:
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

Category: `custom block definition` · Root block ID: `|K*G#dYesI1b/PHLF=k,` · [Open `.scr`](scripts/011_define_loop_stuff_arg.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 011 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: |K*G#dYesI1b/PHLF=k,
# Workspace position: (x=-529, y=1075)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 2) = 1) then:
        set `MuteEnable`[id:85kIRnHZ] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-012"></a>

### 012. define same again

Category: `custom block definition` · Root block ID: `(DiC#yMb93a%vLawY0y8` · [Open `.scr`](scripts/012_define_same_again.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 012 | custom block definition
# Entry: define same again
# Root Scratch block ID: (DiC#yMb93a%vLawY0y8
# Workspace position: (x=1197, y=1091)
# Code blocks in script: 17 | body lines: 16
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same again
    wait (0.1) seconds
    repeat (8) times:
        wait (0.1) seconds
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???2")
        wait (0.1) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???4")
        wait (0.1) seconds
        Switch Costume ("anim???5")
        wait (0.1) seconds
        Switch Costume ("idle2")
        wait (0.075) seconds
```

---

<a id="script-013"></a>

### 013. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `DP` · [Open `.scr`](scripts/013_when_I_receive_Loop_1.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: DP
# Workspace position: (x=-44, y=1304)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-014"></a>

### 014. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `DS` · [Open `.scr`](scripts/014_when_I_receive_Loop_2.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 014 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: DS
# Workspace position: (x=227, y=1310)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-015"></a>

### 015. when this sprite clicked

Category: `click hat` · Root block ID: `DK` · [Open `.scr`](scripts/015_when_this_sprite_clicked.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 015 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: DK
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

Category: `broadcast hat` · Root block ID: `DM` · [Open `.scr`](scripts/016_when_I_receive_Restart.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 016 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: DM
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

Category: `custom block definition` · Root block ID: `l|` · [Open `.scr`](scripts/017_define_go_down.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 017 | custom block definition
# Entry: define go down
# Root Scratch block ID: l|
# Workspace position: (x=48, y=2024)
# Code blocks in script: 27 | body lines: 19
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
    set `Graphics`[id:db3Kn12G] to (0)
    replace item (2) of @Characters with (0)
    repeat (10) times:
        if (`phase` = 2) then:
            change `Graphics`[id:db3Kn12G] by (4)
        else:
            change `Graphics`[id:db3Kn12G] by (-4)
        change y by (`Graphics`[id:db3Kn12G])
    hide
```

---

<a id="script-018"></a>

### 018. define function

Category: `custom block definition` · Root block ID: `,P2co4PSK}M]46L{Mp?`` · [Open `.scr`](scripts/018_define_function.scr)

```text
# Target: Red (Raddy) (Sprite)
# Script 018 | custom block definition
# Entry: define function
# Root Scratch block ID: ,P2co4PSK}M]46L{Mp?`
# Workspace position: (x=624, y=2250)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:XsmRz6zE])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```
