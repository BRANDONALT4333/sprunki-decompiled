# All scripts — Yellow (Simon)

Target folder: [`14-Yellow_Simon/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive Kill someone](#script-001) — `broadcast hat` — 3 lines · [`.scr`](scripts/001_when_I_receive_Kill_someone.scr)
- [002. when I receive Phase 2](#script-002) — `broadcast hat` — 3 lines · [`.scr`](scripts/002_when_I_receive_Phase_2.scr)
- [003. define function](#script-003) — `custom block definition` — 3 lines · [`.scr`](scripts/003_define_function.scr)
- [004. when green flag clicked](#script-004) — `green-flag hat` — 2 lines · [`.scr`](scripts/004_when_green_flag_clicked.scr)
- [005. when I receive Start Polo](#script-005) — `broadcast hat` — 18 lines · [`.scr`](scripts/005_when_I_receive_Start_Polo.scr)
- [006. define Switch Costume %s](#script-006) — `custom block definition` — 9 lines · [`.scr`](scripts/006_define_Switch_Costume_arg.scr)
- [007. define Stuff %s](#script-007) — `custom block definition` — 8 lines · [`.scr`](scripts/007_define_Stuff_arg.scr)
- [008. when I receive Start Polo](#script-008) — `broadcast hat` — 25 lines · [`.scr`](scripts/008_when_I_receive_Start_Polo.scr)
- [009. define play loop %s](#script-009) — `custom block definition` — 65 lines · [`.scr`](scripts/009_define_play_loop_arg.scr)
- [010. define loop stuff %s](#script-010) — `custom block definition` — 7 lines · [`.scr`](scripts/010_define_loop_stuff_arg.scr)
- [011. when I receive Loop 1](#script-011) — `broadcast hat` — 2 lines · [`.scr`](scripts/011_when_I_receive_Loop_1.scr)
- [012. when I receive Loop 2](#script-012) — `broadcast hat` — 2 lines · [`.scr`](scripts/012_when_I_receive_Loop_2.scr)
- [013. define erherityioreotofwe %s](#script-013) — `custom block definition` — 20 lines · [`.scr`](scripts/013_define_erherityioreotofwe_arg.scr)
- [014. when this sprite clicked](#script-014) — `click hat` — 2 lines · [`.scr`](scripts/014_when_this_sprite_clicked.scr)
- [015. when I receive Restart](#script-015) — `broadcast hat` — 3 lines · [`.scr`](scripts/015_when_I_receive_Restart.scr)
- [016. define go down](#script-016) — `custom block definition` — 16 lines · [`.scr`](scripts/016_define_go_down.scr)

---

<a id="script-001"></a>

### 001. when I receive Kill someone

Category: `broadcast hat` · Root block ID: `Y9y!l(V,I#%mCB/LgG]G` · [Open `.scr`](scripts/001_when_I_receive_Kill_someone.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive Kill someone
# Root Scratch block ID: Y9y!l(V,I#%mCB/LgG]G
# Workspace position: (x=295, y=35)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Kill someone"
if (`Remove Polo` = `Polo Im On RN`) then:
    go down
```

---

<a id="script-002"></a>

### 002. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `Z3C98W53R7U^%#L~13aV` · [Open `.scr`](scripts/002_when_I_receive_Phase_2.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: Z3C98W53R7U^%#L~13aV
# Workspace position: (x=44, y=44)
# Code blocks in script: 5 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
if (touching?("Bars")) then:
    go down
```

---

<a id="script-003"></a>

### 003. define function

Category: `custom block definition` · Root block ID: `3Sa)t[%VqZL2q,A^MXVA` · [Open `.scr`](scripts/003_define_function.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 003 | custom block definition
# Entry: define function
# Root Scratch block ID: 3Sa)t[%VqZL2q,A^MXVA
# Workspace position: (x=613, y=62)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define function  # warp: run without screen refresh
    set `Polo ded lol` to (`Polo Im On RN`)
    broadcast ("Remove polo function but not from the button, from just clicking on them like a normal human being")
```

---

<a id="script-004"></a>

### 004. when green flag clicked

Category: `green-flag hat` · Root block ID: `H^` · [Open `.scr`](scripts/004_when_green_flag_clicked.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 004 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: H^
# Workspace position: (x=48, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-005"></a>

### 005. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `H`` · [Open `.scr`](scripts/005_when_I_receive_Start_Polo.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 005 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: H`
# Workspace position: (x=48, y=240)
# Code blocks in script: 23 | body lines: 18
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
if (`Character` = 14) then:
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
    replace item (14) of @Characters with (1)
```

---

<a id="script-006"></a>

### 006. define Switch Costume %s

Category: `custom block definition` · Root block ID: `7]D[Hep5#a:6Kv3qrasO` · [Open `.scr`](scripts/006_define_Switch_Costume_arg.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 006 | custom block definition
# Entry: define Switch Costume %s
# Root Scratch block ID: 7]D[Hep5#a:6Kv3qrasO
# Workspace position: (x=1740, y=249)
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

<a id="script-007"></a>

### 007. define Stuff %s

Category: `custom block definition` · Root block ID: `~1te0]D!jRP^e^O)y9D_` · [Open `.scr`](scripts/007_define_Stuff_arg.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 007 | custom block definition
# Entry: define Stuff %s
# Root Scratch block ID: ~1te0]D!jRP^e^O)y9D_
# Workspace position: (x=1074, y=376)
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

<a id="script-008"></a>

### 008. when I receive Start Polo

Category: `broadcast hat` · Root block ID: `5eQ^i`cV4ArgX-bhV!zq` · [Open `.scr`](scripts/008_when_I_receive_Start_Polo.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 008 | broadcast hat
# Entry: when I receive Start Polo
# Root Scratch block ID: 5eQ^i`cV4ArgX-bhV!zq
# Workspace position: (x=1378, y=1001)
# Code blocks in script: 36 | body lines: 25
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Start Polo"
forever:
    if ((item(@Characters, 14) = 1) and (`MuteEnable` = 1)) then:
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

<a id="script-009"></a>

### 009. define play loop %s

Category: `custom block definition` · Root block ID: `o3` · [Open `.scr`](scripts/009_define_play_loop_arg.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 009 | custom block definition
# Entry: define play loop %s
# Root Scratch block ID: o3
# Workspace position: (x=567, y=1014)
# Code blocks in script: 75 | body lines: 65
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define play loop (loop)
    Stuff (arg(loop))
    if (arg(loop) = 1) then:
        Switch Costume ("anim")
        wait (0.3) seconds
        Switch Costume ("anim2")
        wait (0.3) seconds
        Switch Costume ("idle")
        wait (0.3) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.3) seconds
        Switch Costume ("anim")
        wait (0.3) seconds
        Switch Costume ("anim2")
        wait (0.3) seconds
        Switch Costume ("anim4")
        wait (0.3) seconds
        Switch Costume ("anim")
        wait (0.3) seconds
        Switch Costume ("anim2")
        wait (0.3) seconds
        Switch Costume ("idle")
        wait (0.3) seconds
        Switch Costume ("anim3")
        wait (0.1) seconds
        Switch Costume ("anim5")
        wait (0.5) seconds
        Switch Costume ("anim")
        wait (0.3) seconds
        Switch Costume ("anim5")
        wait (0.2) seconds
        Switch Costume ("anim2")
        wait (0.3) seconds
    if (arg(loop) = 2) then:
        Switch Costume ("anim")
        wait (0.3) seconds
        Switch Costume ("anim2")
        wait (0.3) seconds
        Switch Costume ("idle")
        wait (0.3) seconds
        Switch Costume ("anim")
        wait (0.1) seconds
        Switch Costume ("anim3")
        wait (0.3) seconds
        Switch Costume ("anim")
        wait (0.3) seconds
        Switch Costume ("anim2")
        wait (0.3) seconds
        Switch Costume ("anim3")
        wait (0.3) seconds
        Switch Costume ("anim4")
        wait (0.5) seconds
        Switch Costume ("anim3")
        wait (0.3) seconds
        Switch Costume ("anim2")
        wait (0.3) seconds
        Switch Costume ("anim")
        wait (0.5) seconds
        Switch Costume ("anim5")
    if (arg(loop) = 3) then:
        erherityioreotofwe (0.095)
    if (arg(loop) = 4) then:
        erherityioreotofwe (0.095)
```

---

<a id="script-010"></a>

### 010. define loop stuff %s

Category: `custom block definition` · Root block ID: `GICQ].4XOoKw[*@#sI~2` · [Open `.scr`](scripts/010_define_loop_stuff_arg.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 010 | custom block definition
# Entry: define loop stuff %s
# Root Scratch block ID: GICQ].4XOoKw[*@#sI~2
# Workspace position: (x=-563, y=1098)
# Code blocks in script: 13 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define loop stuff (loop)
    if (item(@Characters, 14) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

---

<a id="script-011"></a>

### 011. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `Io` · [Open `.scr`](scripts/011_when_I_receive_Loop_1.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: Io
# Workspace position: (x=-34, y=1334)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
loop stuff (1)
```

---

<a id="script-012"></a>

### 012. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `Ir` · [Open `.scr`](scripts/012_when_I_receive_Loop_2.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: Ir
# Workspace position: (x=202, y=1335)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
loop stuff (2)
```

---

<a id="script-013"></a>

### 013. define erherityioreotofwe %s

Category: `custom block definition` · Root block ID: `])[6mgf#~[QDK*|!b2B$` · [Open `.scr`](scripts/013_define_erherityioreotofwe_arg.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 013 | custom block definition
# Entry: define erherityioreotofwe %s
# Root Scratch block ID: ])[6mgf#~[QDK*|!b2B$
# Workspace position: (x=1003, y=1549)
# Code blocks in script: 29 | body lines: 20
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define erherityioreotofwe (delay)
    repeat (2) times:
        repeat (4) times:
            Switch Costume ("anim???")
            wait (arg(delay)) seconds
            Switch Costume ("idle2")
            wait (arg(delay)) seconds
            Switch Costume ("anim???2")
            wait (arg(delay)) seconds
            Switch Costume ("idle2")
            wait (arg(delay)) seconds
            Switch Costume ("anim???3")
            wait (arg(delay)) seconds
            Switch Costume ("idle2")
            wait (arg(delay)) seconds
            Switch Costume ("anim???4")
            wait (arg(delay)) seconds
            Switch Costume ("idle2")
            wait (arg(delay)) seconds
        wait (0) seconds
```

---

<a id="script-014"></a>

### 014. when this sprite clicked

Category: `click hat` · Root block ID: `Ij` · [Open `.scr`](scripts/014_when_this_sprite_clicked.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 014 | click hat
# Entry: when this sprite clicked
# Root Scratch block ID: Ij
# Workspace position: (x=41, y=1559)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when this sprite clicked
go down
```

---

<a id="script-015"></a>

### 015. when I receive Restart

Category: `broadcast hat` · Root block ID: `Il` · [Open `.scr`](scripts/015_when_I_receive_Restart.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 015 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: Il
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

### 016. define go down

Category: `custom block definition` · Root block ID: `o%` · [Open `.scr`](scripts/016_define_go_down.scr)

```text
# Target: Yellow (Simon) (Sprite)
# Script 016 | custom block definition
# Entry: define go down
# Root Scratch block ID: o%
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
    replace item (14) of @Characters with (0)
    repeat (10) times:
        change `Graphics` by (-4)
        change y by (`Graphics`)
    hide
```
