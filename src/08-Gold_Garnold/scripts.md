# All scripts — Gold (Garnold)

Target folder: [`08-Gold_Garnold/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. define Switch Costume %s](#script-001) — `custom block definition` — 9 lines · [`.scr`](scripts/001_define_Switch_Costume_arg.scr)
- [002. define function](#script-002) — `custom block definition` — 3 lines · [`.scr`](scripts/002_define_function.scr)
- [003. when green flag clicked](#script-003) — `green-flag hat` — 2 lines · [`.scr`](scripts/003_when_green_flag_clicked.scr)
- [004. define Stuff %s](#script-004) — `custom block definition` — 8 lines · [`.scr`](scripts/004_define_Stuff_arg.scr)
- [005. when I receive Start Polo](#script-005) — `broadcast hat` — 18 lines · [`.scr`](scripts/005_when_I_receive_Start_Polo.scr)
- [006. when I receive Phase 2](#script-006) — `broadcast hat` — 3 lines · [`.scr`](scripts/006_when_I_receive_Phase_2.scr)
- [007. when I receive Kill someone](#script-007) — `broadcast hat` — 3 lines · [`.scr`](scripts/007_when_I_receive_Kill_someone.scr)
- [008. define boringgggg](#script-008) — `custom block definition` — 18 lines · [`.scr`](scripts/008_define_boringgggg.scr)
- [009. define play loop %s](#script-009) — `custom block definition` — 10 lines · [`.scr`](scripts/009_define_play_loop_arg.scr)
- [010. when I receive Start Polo](#script-010) — `broadcast hat` — 25 lines · [`.scr`](scripts/010_when_I_receive_Start_Polo.scr)
- [011. define loop stuff %s](#script-011) — `custom block definition` — 7 lines · [`.scr`](scripts/011_define_loop_stuff_arg.scr)
- [012. when I receive Loop 1](#script-012) — `broadcast hat` — 2 lines · [`.scr`](scripts/012_when_I_receive_Loop_1.scr)
- [013. when I receive Loop 2](#script-013) — `broadcast hat` — 2 lines · [`.scr`](scripts/013_when_I_receive_Loop_2.scr)
- [014. define idk](#script-014) — `custom block definition` — 18 lines · [`.scr`](scripts/014_define_idk.scr)
- [015. when this sprite clicked](#script-015) — `click hat` — 2 lines · [`.scr`](scripts/015_when_this_sprite_clicked.scr)
- [016. when I receive Restart](#script-016) — `broadcast hat` — 3 lines · [`.scr`](scripts/016_when_I_receive_Restart.scr)
- [017. define go down](#script-017) — `custom block definition` — 16 lines · [`.scr`](scripts/017_define_go_down.scr)

---

<a id="script-001"></a>

### 001. define Switch Costume %s

Category: `custom block definition` · Root block ID: `}z7d:YQ)w-|M6has9Ld.` · [Open `.scr`](scripts/001_define_Switch_Costume_arg.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 001 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: }z7d:YQ)w-|M6has9Ld.
# Workspace position: (x=1759, y=-214)
# Code blocks in script: 15 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Switch Costume (cos)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:OCOFFrF7]) = 1) then:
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

### 002. define function

Category: `custom block definition` · Root block ID: `I6/qT2}i5TQhw(7gaR`R` · [Open `.scr`](scripts/002_define_function.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 002 | custom block definition
# Entry: define function
# Root Scratch block ID: I6/qT2}i5TQhw(7gaR`R
# Workspace position: (x=54, y=-199)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`[id:OCOFFrF7])
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-003"></a>

### 003. when green flag clicked

Category: `green-flag hat` · Root block ID: `FY` · [Open `.scr`](scripts/003_when_green_flag_clicked.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 003 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: FY
# Workspace position: (x=-410, y=-156)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-004"></a>

### 004. define Stuff %s

Category: `custom block definition` · Root block ID: `:(mcacP%3hNQgWKaBcP:` · [Open `.scr`](scripts/004_define_Stuff_arg.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 004 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: :(mcacP%3hNQgWKaBcP:
# Workspace position: (x=1128, y=-104)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Stuff (loop)  # warp: run without screen refresh
    if (item(@("Enabled List"), `Polo Im On RN`[id:OCOFFrF7]) = 0) then:
        set volume to (0) %
        set brightness effect to (-35)
    else:
        set brightness effect to (0)
        set volume to (100) %
    start sound (arg(loop))
```

---

<a id="script-005"></a>

### 005. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `F0` · [Open `.scr`](scripts/005_when_I_receive_Start_Polo.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 005 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: F0
# Workspace position: (x=48, y=55)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 8) then:
    set `MuteEnable`[id:D6wZBCNY] to (0)
    set `Polo Im On RN`[id:OCOFFrF7] to (`Polo number`)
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
    replace item (8) of @Characters with (1)
```

---

<a id="script-006"></a>

### 006. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `0[J{IvoOI1mgd#1}lkq@` · [Open `.scr`](scripts/006_when_I_receive_Phase_2.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: 0[J{IvoOI1mgd#1}lkq@
# Workspace position: (x=-414, y=61)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-007"></a>

### 007. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `T=xxF0%YA#~_E1{r5(z^` · [Open `.scr`](scripts/007_when_I_receive_Kill_someone.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 007 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: T=xxF0%YA#~_E1{r5(z^
# Workspace position: (x=1376, y=374)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`[id:OCOFFrF7]) then:
    go down
```

---

<a id="script-008"></a>

### 008. define boringgggg

Category: `custom block definition` · Root block ID: `KXNc#~$eGoafG./BeO(V` · [Open `.scr`](scripts/008_define_boringgggg.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 008 | custom block definition
# Entry: define boringgggg
# Root Scratch block ID: KXNc#~$eGoafG./BeO(V
# Workspace position: (x=954, y=416)
# Code blocks in script: 19 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define boringgggg
    repeat (4) times:
        Switch Costume ("anim")
        wait (0.13) seconds
        Switch Costume ("anim2")
        wait (0.13) seconds
        Switch Costume ("anim3")
        wait (0.13) seconds
        Switch Costume ("anim4")
        wait (0.13) seconds
        Switch Costume ("anim5")
        wait (0.18) seconds
        Switch Costume ("anim4")
        wait (0.13) seconds
        Switch Costume ("anim3")
        wait (0.13) seconds
        Switch Costume ("anim2")
        wait (0.13) seconds
```

---

<a id="script-009"></a>

### 009. define play loop %s

Category: `custom block definition` · Root block ID: `nv` · [Open `.scr`](scripts/009_define_play_loop_arg.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 009 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: nv
# Workspace position: (x=648, y=499)
# Code blocks in script: 20 | body lines: 10
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        boringgggg
    if (arg(loop) = 2) then:
        boringgggg
    if (arg(loop) = 3) then:
        idk
    if (arg(loop) = 4) then:
        idk
```

---

<a id="script-010"></a>

### 010. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `}~wr]mRceU}yMZgqTaku` · [Open `.scr`](scripts/010_when_I_receive_Start_Polo.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 010 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: }~wr]mRceU}yMZgqTaku
# Workspace position: (x=1378, y=650)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 8) = 1) and (`MuteEnable`[id:D6wZBCNY] = 1)) then:
        if (item(@("Enabled List"), `Polo Im On RN`[id:OCOFFrF7]) = 0) then:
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
        if (item(@("Enabled List"), `Polo Im On RN`[id:OCOFFrF7]) = 0) then:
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

Category: `custom block definition` · Root block ID: `OTI8Bh,yLHyzz+pvlg`2` · [Open `.scr`](scripts/011_define_loop_stuff_arg.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 011 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: OTI8Bh,yLHyzz+pvlg`2
# Workspace position: (x=-550, y=1113)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 8) = 1) then:
        set `MuteEnable`[id:D6wZBCNY] to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-012"></a>

### 012. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `F.` · [Open `.scr`](scripts/012_when_I_receive_Loop_1.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: F.
# Workspace position: (x=112, y=1216)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-013"></a>

### 013. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `F;` · [Open `.scr`](scripts/013_when_I_receive_Loop_2.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 013 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: F;
# Workspace position: (x=48, y=1328)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-014"></a>

### 014. define idk

Category: `custom block definition` · Root block ID: `Q2Zk9VP5@Ymg^I{%hne/` · [Open `.scr`](scripts/014_define_idk.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 014 | custom block definition
# Entry: define idk
# Root Scratch block ID: Q2Zk9VP5@Ymg^I{%hne/
# Workspace position: (x=974, y=1397)
# Code blocks in script: 19 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define idk
    repeat (4) times:
        Switch Costume ("anim???")
        wait (0.1) seconds
        Switch Costume ("anim???2")
        wait (0.28) seconds
        Switch Costume ("anim???3")
        wait (0.1) seconds
        Switch Costume ("anim???4")
        wait (0.28) seconds
        Switch Costume ("anim???5")
        wait (0.1) seconds
        Switch Costume ("anim???6")
        wait (0.28) seconds
        Switch Costume ("anim???7")
        wait (0.1) seconds
        Switch Costume ("anim???8")
        wait (0.28) seconds
```

---

<a id="script-015"></a>

### 015. when this sprite clicked

Category: `click hat` · Root block ID: `F)` · [Open `.scr`](scripts/015_when_this_sprite_clicked.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 015 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: F)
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

Category: `broadcast hat` · Root block ID: `F+` · [Open `.scr`](scripts/016_when_I_receive_Restart.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 016 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: F+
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

Category: `custom block definition` · Root block ID: `nE` · [Open `.scr`](scripts/017_define_go_down.scr)

```text
# Target: Gold (Garnold) (Sprite)
# Script 017 | custom block definition
# Entry: define go down
# Root Scratch block ID: nE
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
    set `Graphics`[id:gXXPeS5V] to (0)
    replace item (8) of @Characters with (0)
    repeat (10) times:
        change `Graphics`[id:gXXPeS5V] by (-4)
        change y by (`Graphics`[id:gXXPeS5V])
    hide
```
