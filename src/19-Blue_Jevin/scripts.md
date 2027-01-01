# All scripts — Blue (Jevin)

Target folder: [`19-Blue_Jevin/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Switch Costume %s](#script-001) — `custom block definition` — 9 lines · [`.scr`](scripts/001_define_Switch_Costume_arg.scr)
- [002. when I receive Kill someone](#script-002) — `broadcast hat` — 3 lines · [`.scr`](scripts/002_when_I_receive_Kill_someone.scr)
- [003. when I receive Phase 2](#script-003) — `broadcast hat` — 3 lines · [`.scr`](scripts/003_when_I_receive_Phase_2.scr)
- [004. define function](#script-004) — `custom block definition` — 3 lines · [`.scr`](scripts/004_define_function.scr)
- [005. when green flag clicked](#script-005) — `green-flag hat` — 2 lines · [`.scr`](scripts/005_when_green_flag_clicked.scr)
- [006. when I receive Start Polo](#script-006) — `broadcast hat` — 18 lines · [`.scr`](scripts/006_when_I_receive_Start_Polo.scr)
- [007. define play loop %s](#script-007) — `custom block definition` — 38 lines · [`.scr`](scripts/007_define_play_loop_arg.scr)
- [008. define Stuff %s](#script-008) — `custom block definition` — 8 lines · [`.scr`](scripts/008_define_Stuff_arg.scr)
- [009. stack procedures_call](#script-009) — `top-level stack (no event hat)` — 1 lines · [`.scr`](scripts/009_stack_procedures_call.scr)
- [010. when I receive Start Polo](#script-010) — `broadcast hat` — 25 lines · [`.scr`](scripts/010_when_I_receive_Start_Polo.scr)
- [011. define loop stuff %s](#script-011) — `custom block definition` — 7 lines · [`.scr`](scripts/011_define_loop_stuff_arg.scr)
- [012. define same again](#script-012) — `custom block definition` — 12 lines · [`.scr`](scripts/012_define_same_again.scr)
- [013. when I receive Loop 2](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_2.scr)
- [014. when I receive Loop 1](#script-014) — `broadcast hat` — 2 lines · [`.scr`](scripts/014_when_I_receive_Loop_1.scr)
- [015. when this sprite clicked](#script-015) — `click hat` — 2 lines · [`.scr`](scripts/015_when_this_sprite_clicked.scr)
- [016. when I receive Restart](#script-016) — `broadcast hat` — 3 lines · [`.scr`](scripts/016_when_I_receive_Restart.scr)
- [017. define go down](#script-017) — `custom block definition` — 16 lines · [`.scr`](scripts/017_define_go_down.scr)
- [018. define same](#script-018) — `custom block definition` — 15 lines · [`.scr`](scripts/018_define_same.scr)

---

<a id="script-001"></a>

### 001. define Switch Costume %s

Category: `custom block definition` · Root block ID: `s=1.QOvl4GDF8wyvm=XO` · [Open `.scr`](scripts/001_define_Switch_Costume_arg.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 001 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: s=1.QOvl4GDF8wyvm=XO
# Workspace position: (x=1843, y=-39)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:HVkhUnUC]) = 1) then:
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

### 002. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `Kl,MtBi5y}(88u[nbv3u` · [Open `.scr`](scripts/002_when_I_receive_Kill_someone.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: Kl,MtBi5y}(88u[nbv3u
# Workspace position: (x=215, y=8)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:HVkhUnUC]) then:
    go down
```

---

<a id="script-003"></a>

### 003. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `gtEMzd~%GeVI~m6q8dR5` · [Open `.scr`](scripts/003_when_I_receive_Phase_2.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 003 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: gtEMzd~%GeVI~m6q8dR5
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

### 004. define function

Category: `custom block definition` · Root block ID: `Ml3(#6550AfQ0^0CZ.Pn` · [Open `.scr`](scripts/004_define_function.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 004 | custom block definition
# Entry: define function
# Root Scratch block ID: Ml3(#6550AfQ0^0CZ.Pn
# Workspace position: (x=963, y=52)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:HVkhUnUC])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-005"></a>

### 005. when green flag clicked

Category: `green-flag hat` · Root block ID: `J?` · [Open `.scr`](scripts/005_when_green_flag_clicked.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 005 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: J?
# Workspace position: (x=48, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-006"></a>

### 006. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `J[` · [Open `.scr`](scripts/006_when_I_receive_Start_Polo.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: J[
# Workspace position: (x=106, y=263)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 19) then:
    set `MuteEnable`[id:KAc6v3EN] to (0)
    set `Polo Im On RN`[id:HVkhUnUC] to (`Polo number`)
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
    replace item (19) of @Characters with (1)
```

---

<a id="script-007"></a>

### 007. define play loop %s

Category: `custom block definition` · Root block ID: `p+` · [Open `.scr`](scripts/007_define_play_loop_arg.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 007 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: p+
# Workspace position: (x=624, y=268)
# Code blocks in script: 48 | body lines: 38
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (1.6) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim8")
        wait (0.4) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim9")
        wait (2) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim8")
    if (arg(loop) = 2) then:
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim7")
        wait (1.6) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim9")
        wait (0.4) seconds
        Switch Costume ("anim4")
        wait (0.1) seconds
        Switch Costume ("anim8")
        wait (1.2) seconds
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim7")
    if (arg(loop) = 3) then:
        same again
    if (arg(loop) = 4) then:
        same again
```

---

<a id="script-008"></a>

### 008. define Stuff %s

Category: `custom block definition` · Root block ID: `7LO*Jr{}!,vdEP;3GQv;` · [Open `.scr`](scripts/008_define_Stuff_arg.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 008 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: 7LO*Jr{}!,vdEP;3GQv;
# Workspace position: (x=1244, y=370)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:HVkhUnUC]) = 0) then:
        set volume to (0) %
        set brightness effect to (-35)
    else:
        set brightness effect to (0)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-009"></a>

### 009. stack procedures_call

Category: `top-level stack (no event hat)` · Root block ID: `Kmb!ZFY_U7M=5~}g6kiw` · [Open `.scr`](scripts/009_stack_procedures_call.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 009 | top-level stack (no event hat)
# Entry: stack procedures_call
# Root Scratch block ID: Kmb!ZFY_U7M=5~}g6kiw
# Workspace position: (x=964, y=406)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

same
```

---

<a id="script-010"></a>

### 010. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `K)/KLZI0]]NN=a!RkY(s` · [Open `.scr`](scripts/010_when_I_receive_Start_Polo.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: K)/KLZI0]]NN=a!RkY(s
# Workspace position: (x=1534, y=676)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 19) = 1) and (`MuteEnable`[id:KAc6v3EN] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:HVkhUnUC]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:HVkhUnUC]) = 0) then:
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

Category: `custom block definition` · Root block ID: `6VRtt^[}BAhD*!up{FT-` · [Open `.scr`](scripts/011_define_loop_stuff_arg.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 011 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: 6VRtt^[}BAhD*!up{FT-
# Workspace position: (x=-586, y=1027)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 19) = 1) then:
        set `MuteEnable`[id:KAc6v3EN] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-012"></a>

### 012. define same again

Category: `custom block definition` · Root block ID: `{A$~k3b5(}.7|k]_l.+h` · [Open `.scr`](scripts/012_define_same_again.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 012 | custom block definition
# Entry: define same again
# Root Scratch block ID: {A$~k3b5(}.7|k]_l.+h
# Workspace position: (x=1122, y=1120)
# Code blocks in script: 13 | body lines: 12
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same again
    repeat (4) times:
        Switch Costume ("anim???")
        wait (0.32) seconds
        Switch Costume ("anim???2")
        wait (0.32) seconds
        Switch Costume ("anim???3")
        wait (0.32) seconds
        Switch Costume ("anim???4")
        wait (0.32) seconds
        Switch Costume ("anim???5")
        wait (0.32) seconds
```

---

<a id="script-013"></a>

### 013. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `Kn` · [Open `.scr`](scripts/013_when_I_receive_Loop_2.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: Kn
# Workspace position: (x=248, y=1373)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-014"></a>

### 014. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `Kk` · [Open `.scr`](scripts/014_when_I_receive_Loop_1.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 014 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: Kk
# Workspace position: (x=-3, y=1374)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-015"></a>

### 015. when this sprite clicked

Category: `click hat` · Root block ID: `Kf` · [Open `.scr`](scripts/015_when_this_sprite_clicked.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 015 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: Kf
# Workspace position: (x=96, y=1608)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-016"></a>

### 016. when I receive Restart

Category: `broadcast hat` · Root block ID: `Kh` · [Open `.scr`](scripts/016_when_I_receive_Restart.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 016 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: Kh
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

Category: `custom block definition` · Root block ID: `p@` · [Open `.scr`](scripts/017_define_go_down.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 017 | custom block definition
# Entry: define go down
# Root Scratch block ID: p@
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
    set `Graphics`[id:ZYqZqV7y] to (0)
    replace item (19) of @Characters with (0)
    repeat (10) times:
        change `Graphics`[id:ZYqZqV7y] by (-4)
        change y by (`Graphics`[id:ZYqZqV7y])
    hide
```

---

<a id="script-018"></a>

### 018. define same

Category: `custom block definition` · Root block ID: `UG:mbD~FOF_40X~iml8d` · [Open `.scr`](scripts/018_define_same.scr)

```text
# Target: Blue (Jevin) (Sprite)
# Script 018 | custom block definition
# Entry: define same
# Root Scratch block ID: UG:mbD~FOF_40X~iml8d
# Workspace position: (x=1172, y=2151)
# Code blocks in script: 15 | body lines: 15
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define same
    # Scratch note: old sound animation
    repeat (4) times:
        Switch Costume ("anim2")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (0.2) seconds
        Switch Costume ("anim5")
        wait (0.2) seconds
        Switch Costume ("anim6")
        wait (0.2) seconds
        Switch Costume ("anim")
        wait (0.2) seconds
```
