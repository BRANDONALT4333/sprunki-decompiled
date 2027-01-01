# All scripts — Pink (Pinki)

Target folder: [`18-Pink_Pinki/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive Kill someone](#script-001) — `broadcast hat` — 3 lines · [`.scr`](scripts/001_when_I_receive_Kill_someone.scr)
- [002. define ahhh](#script-002) — `custom block definition` — 9 lines · [`.scr`](scripts/002_define_ahhh.scr)
- [003. define Switch Costume %s](#script-003) — `custom block definition` — 9 lines · [`.scr`](scripts/003_define_Switch_Costume_arg.scr)
- [004. when I receive Phase 2](#script-004) — `broadcast hat` — 3 lines · [`.scr`](scripts/004_when_I_receive_Phase_2.scr)
- [005. when I receive Start Polo](#script-005) — `broadcast hat` — 18 lines · [`.scr`](scripts/005_when_I_receive_Start_Polo.scr)
- [006. define play loop %s](#script-006) — `custom block definition` — 37 lines · [`.scr`](scripts/006_define_play_loop_arg.scr)
- [007. when green flag clicked](#script-007) — `green-flag hat` — 2 lines · [`.scr`](scripts/007_when_green_flag_clicked.scr)
- [008. define function](#script-008) — `custom block definition` — 3 lines · [`.scr`](scripts/008_define_function.scr)
- [009. define Stuff %s](#script-009) — `custom block definition` — 8 lines · [`.scr`](scripts/009_define_Stuff_arg.scr)
- [010. define left](#script-010) — `custom block definition` — 13 lines · [`.scr`](scripts/010_define_left.scr)
- [011. define right](#script-011) — `custom block definition` — 13 lines · [`.scr`](scripts/011_define_right.scr)
- [012. define loop stuff %s](#script-012) — `custom block definition` — 7 lines · [`.scr`](scripts/012_define_loop_stuff_arg.scr)
- [013. when I receive Start Polo](#script-013) — `broadcast hat` — 25 lines · [`.scr`](scripts/013_when_I_receive_Start_Polo.scr)
- [014. when I receive Loop 1](#script-014) — `broadcast hat` — 2 lines · [`.scr`](scripts/014_when_I_receive_Loop_1.scr)
- [015. when I receive Loop 2](#script-015) — `broadcast hat` — 2 lines · [`.scr`](scripts/015_when_I_receive_Loop_2.scr)
- [016. when this sprite clicked](#script-016) — `click hat` — 2 lines · [`.scr`](scripts/016_when_this_sprite_clicked.scr)
- [017. when I receive Restart](#script-017) — `broadcast hat` — 3 lines · [`.scr`](scripts/017_when_I_receive_Restart.scr)
- [018. define go down](#script-018) — `custom block definition` — 16 lines · [`.scr`](scripts/018_define_go_down.scr)

---

<a id="script-001"></a>

### 001. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `KQZ+ZM2X0rrn#ewi({)S` · [Open `.scr`](scripts/001_when_I_receive_Kill_someone.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: KQZ+ZM2X0rrn#ewi({)S
# Workspace position: (x=301, y=-193)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`) then:
    go down
```

---

<a id="script-002"></a>

### 002. define ahhh

Category: `custom block definition` · Root block ID: `7v@Qw4O4--[7Ps+ae%wb` · [Open `.scr`](scripts/002_define_ahhh.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 002 | custom block definition
# Entry: define ahhh
# Root Scratch block ID: 7v@Qw4O4--[7Ps+ae%wb
# Workspace position: (x=981, y=-130)
# Code blocks in script: 10 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define ahhh
    Switch Costume ("anim")
    wait (0.1) seconds
    Switch Costume ("anim2")
    wait (1.4) seconds
    Switch Costume ("anim7")
    wait (0) seconds
    Switch Costume ("idle")
    wait (0.8) seconds
```

---

<a id="script-003"></a>

### 003. define Switch Costume %s

Category: `custom block definition` · Root block ID: `2wbnL4bZO%B^h2O(i-;|` · [Open `.scr`](scripts/003_define_Switch_Costume_arg.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 003 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: 2wbnL4bZO%B^h2O(i-;|
# Workspace position: (x=1714, y=-74)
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

### 004. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `dE#!,H-QOb#NsW52}JPy` · [Open `.scr`](scripts/004_when_I_receive_Phase_2.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 004 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: dE#!,H-QOb#NsW52}JPy
# Workspace position: (x=-339, y=-35)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-005"></a>

### 005. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `JS` · [Open `.scr`](scripts/005_when_I_receive_Start_Polo.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 005 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: JS
# Workspace position: (x=57, y=61)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 18) then:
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
    replace item (18) of @Characters with (1)
```

---

<a id="script-006"></a>

### 006. define play loop %s

Category: `custom block definition` · Root block ID: `pW` · [Open `.scr`](scripts/006_define_play_loop_arg.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 006 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: pW
# Workspace position: (x=729, y=208)
# Code blocks in script: 47 | body lines: 37
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        ahhh
        ahhh
    if (arg(loop) = 2) then:
        ahhh
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim4")
        wait (1.1) seconds
        Switch Costume ("anim5")
        wait (0.1) seconds
        Switch Costume ("anim6")
    if (arg(loop) = 3) then:
        right
        left
        right
        left
    if (arg(loop) = 4) then:
        right
        left
        right
        Switch Costume ("anim???7")
        wait (0.1) seconds
        Switch Costume ("anim???8")
        wait (0.1) seconds
        repeat (13) times:
            Switch Costume ("anim???9")
            wait (0) seconds
            Switch Costume ("anim???10")
            wait (0) seconds
        Switch Costume ("anim???8")
        wait (0.1) seconds
        Switch Costume ("anim???7")
        wait (0.1) seconds
        Switch Costume ("idle2")
```

---

<a id="script-007"></a>

### 007. when green flag clicked

Category: `green-flag hat` · Root block ID: `JQ` · [Open `.scr`](scripts/007_when_green_flag_clicked.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 007 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: JQ
# Workspace position: (x=-339, y=226)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-008"></a>

### 008. define function

Category: `custom block definition` · Root block ID: `B[r{%mJj~-!R]*|D4zc?` · [Open `.scr`](scripts/008_define_function.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 008 | custom block definition
# Entry: define function
# Root Scratch block ID: B[r{%mJj~-!R]*|D4zc?
# Workspace position: (x=1259, y=408)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-009"></a>

### 009. define Stuff %s

Category: `custom block definition` · Root block ID: `QFcNzF4WbxFJsKeCzP/+` · [Open `.scr`](scripts/009_define_Stuff_arg.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 009 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: QFcNzF4WbxFJsKeCzP/+
# Workspace position: (x=1866, y=680)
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

<a id="script-010"></a>

### 010. define left

Category: `custom block definition` · Root block ID: `zL-RCQ.b,Hq!_.yi^@LV` · [Open `.scr`](scripts/010_define_left.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 010 | custom block definition
# Entry: define left
# Root Scratch block ID: zL-RCQ.b,Hq!_.yi^@LV
# Workspace position: (x=1136, y=687)
# Code blocks in script: 14 | body lines: 13
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define left
    Switch Costume ("anim???4")
    wait (0.1) seconds
    Switch Costume ("anim???5")
    wait (0.1) seconds
    Switch Costume ("anim???6")
    wait (1) seconds
    Switch Costume ("anim???5")
    wait (0.1) seconds
    Switch Costume ("anim???4")
    wait (0.1) seconds
    Switch Costume ("idle2")
    wait (0.1) seconds
```

---

<a id="script-011"></a>

### 011. define right

Category: `custom block definition` · Root block ID: `15qXXwE%6MjWC:AB0p@o` · [Open `.scr`](scripts/011_define_right.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 011 | custom block definition
# Entry: define right
# Root Scratch block ID: 15qXXwE%6MjWC:AB0p@o
# Workspace position: (x=1446, y=694)
# Code blocks in script: 14 | body lines: 13
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define right
    Switch Costume ("anim???")
    wait (0.1) seconds
    Switch Costume ("anim???2")
    wait (0.1) seconds
    Switch Costume ("anim???3")
    wait (1) seconds
    Switch Costume ("anim???2")
    wait (0.1) seconds
    Switch Costume ("anim???")
    wait (0.1) seconds
    Switch Costume ("idle2")
    wait (0.1) seconds
```

---

<a id="script-012"></a>

### 012. define loop stuff %s

Category: `custom block definition` · Root block ID: `e(Jh:-]}=(yC#7Q9UyJy` · [Open `.scr`](scripts/012_define_loop_stuff_arg.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 012 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: e(Jh:-]}=(yC#7Q9UyJy
# Workspace position: (x=-523, y=1064)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 18) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-013"></a>

### 013. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `edz:;A!Ki^*[w=6xo-3=` · [Open `.scr`](scripts/013_when_I_receive_Start_Polo.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: edz:;A!Ki^*[w=6xo-3=
# Workspace position: (x=1862, y=1208)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 18) = 1) and (`MuteEnable` = 1)) then:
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

<a id="script-014"></a>

### 014. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `J#` · [Open `.scr`](scripts/014_when_I_receive_Loop_1.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 014 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: J#
# Workspace position: (x=-10, y=1268)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-015"></a>

### 015. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `J)` · [Open `.scr`](scripts/015_when_I_receive_Loop_2.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: J)
# Workspace position: (x=247, y=1281)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-016"></a>

### 016. when this sprite clicked

Category: `click hat` · Root block ID: `J6` · [Open `.scr`](scripts/016_when_this_sprite_clicked.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 016 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: J6
# Workspace position: (x=96, y=1608)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-017"></a>

### 017. when I receive Restart

Category: `broadcast hat` · Root block ID: `J8` · [Open `.scr`](scripts/017_when_I_receive_Restart.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 017 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: J8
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

Category: `custom block definition` · Root block ID: `p5` · [Open `.scr`](scripts/018_define_go_down.scr)

```text
# Target: Pink (Pinki) (Sprite)
# Script 018 | custom block definition
# Entry: define go down
# Root Scratch block ID: p5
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
    replace item (18) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```
