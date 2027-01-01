# All scripts — Icons

Target folder: [`22-Icons/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when I receive Put some Character](#script-001) — `broadcast hat` — 2 lines · [`.scr`](scripts/001_when_I_receive_Put_some_Character.scr)
- [002. when I receive Loop 2](#script-002) — `broadcast hat` — 8 lines · [`.scr`](scripts/002_when_I_receive_Loop_2.scr)
- [003. when I start as a clone](#script-003) — `clone hat` — 6 lines · [`.scr`](scripts/003_when_I_start_as_a_clone.scr)
- [004. when green flag clicked](#script-004) — `green-flag hat` — 2 lines · [`.scr`](scripts/004_when_green_flag_clicked.scr)
- [005. when I receive Loop 1](#script-005) — `broadcast hat` — 8 lines · [`.scr`](scripts/005_when_I_receive_Loop_1.scr)
- [006. when I receive start](#script-006) — `broadcast hat` — 2 lines · [`.scr`](scripts/006_when_I_receive_start.scr)
- [007. define Create icons](#script-007) — `custom block definition` — 14 lines · [`.scr`](scripts/007_define_Create_icons.scr)
- [008. define Start Polo %s with Character %s](#script-008) — `custom block definition` — 7 lines · [`.scr`](scripts/008_define_Start_Polo_arg_with_Character_arg.scr)
- [009. when I start as a clone](#script-009) — `clone hat` — 54 lines · [`.scr`](scripts/009_when_I_start_as_a_clone.scr)
- [010. define do functions](#script-010) — `custom block definition` — 21 lines · [`.scr`](scripts/010_define_do_functions.scr)
- [011. when I receive Put some Character](#script-011) — `broadcast hat` — 2 lines · [`.scr`](scripts/011_when_I_receive_Put_some_Character.scr)

---

<a id="script-001"></a>

### 001. when I receive Put some Character

Category: `broadcast hat` · Root block ID: `}[_hRe.}x-:;ZqaR1bO#` · [Open `.scr`](scripts/001_when_I_receive_Put_some_Character.scr)

```text
# Target: Icons (Sprite)
# Script 001 | broadcast hat
# Entry: when I receive Put some Character
# Root Scratch block ID: }[_hRe.}x-:;ZqaR1bO#
# Workspace position: (x=1662, y=-135)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Put some Character"
Start Polo (`Random Polo`) with Character (`Random character`)
```

---

<a id="script-002"></a>

### 002. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `U|AMNMz_.|?p*]4GIdib` · [Open `.scr`](scripts/002_when_I_receive_Loop_2.scr)

```text
# Target: Icons (Sprite)
# Script 002 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: U|AMNMz_.|?p*]4GIdib
# Workspace position: (x=2222, y=-20)
# Code blocks in script: 16 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
if (`Auto mode` = 1) then:
    repeat until (item(@Polos, `Random Polo`) = 0):
        set `Random Polo` to (random(1, 20))
    repeat until (item(@Characters, `Random character`) = 0):
        set `Random character` to (random(1, 20))
    wait (`Delay` - 0.2) seconds
    Start Polo (`Random Polo`) with Character (`Random character`)
```

---

<a id="script-003"></a>

### 003. when I start as a clone

Category: `clone hat` · Root block ID: `NL` · [Open `.scr`](scripts/003_when_I_start_as_a_clone.scr)

```text
# Target: Icons (Sprite)
# Script 003 | clone hat
# Entry: when I start as a clone
# Root Scratch block ID: NL
# Workspace position: (x=48, y=64)
# Code blocks in script: 6 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I start as a clone
forever:
    if (`phase` = 2) then:
        set brightness effect to (-20)
    else:
        set brightness effect to (0)
```

---

<a id="script-004"></a>

### 004. when green flag clicked

Category: `green-flag hat` · Root block ID: `Ms` · [Open `.scr`](scripts/004_when_green_flag_clicked.scr)

```text
# Target: Icons (Sprite)
# Script 004 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: Ms
# Workspace position: (x=963, y=64)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
hide
```

---

<a id="script-005"></a>

### 005. when I receive Loop 1

Category: `broadcast hat` · Root block ID: `,,j@5fVL1fA7,=QibdIh` · [Open `.scr`](scripts/005_when_I_receive_Loop_1.scr)

```text
# Target: Icons (Sprite)
# Script 005 | broadcast hat
# Entry: when I receive Loop 1
# Root Scratch block ID: ,,j@5fVL1fA7,=QibdIh
# Workspace position: (x=1562, y=104)
# Code blocks in script: 16 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 1"
if (`Auto mode` = 1) then:
    repeat until (item(@Polos, `Random Polo`) = 0):
        set `Random Polo` to (random(1, 20))
    repeat until (item(@Characters, `Random character`) = 0):
        set `Random character` to (random(1, 20))
    wait (`Delay` - 0.2) seconds
    Start Polo (`Random Polo`) with Character (`Random character`)
```

---

<a id="script-006"></a>

### 006. when I receive start

Category: `broadcast hat` · Root block ID: `NQ` · [Open `.scr`](scripts/006_when_I_receive_start.scr)

```text
# Target: Icons (Sprite)
# Script 006 | broadcast hat
# Entry: when I receive start
# Root Scratch block ID: NQ
# Workspace position: (x=963, y=238)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "start"
Create icons
```

---

<a id="script-007"></a>

### 007. define Create icons

Category: `custom block definition` · Root block ID: `rW` · [Open `.scr`](scripts/007_define_Create_icons.scr)

```text
# Target: Icons (Sprite)
# Script 007 | custom block definition
# Entry: define Create icons
# Root Scratch block ID: rW
# Workspace position: (x=963, y=411)
# Code blocks in script: 24 | body lines: 14
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Create icons  # warp: run without screen refresh
    switch costume to ("01-a")
    go to x=(-190) y=(-97)
    repeat (10) times:
        create clone of (myself)
        move (40) steps
        switch costume to (costume number + 3)
    go to x=(-170) y=(-137)
    repeat (9) times:
        create clone of (myself)
        move (40) steps
        switch costume to (costume number + 3)
    switch costume to ("20-a-fake20")
    create clone of (myself)
```

---

<a id="script-008"></a>

### 008. define Start Polo %s with Character %s

Category: `custom block definition` · Root block ID: `rV` · [Open `.scr`](scripts/008_define_Start_Polo_arg_with_Character_arg.scr)

```text
# Target: Icons (Sprite)
# Script 008 | custom block definition
# Entry: define Start Polo %s with Character %s
# Root Scratch block ID: rV
# Workspace position: (x=1481, y=880)
# Code blocks in script: 9 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Start Polo (Polo number) with Character (Character)
    set `Polo number` to (arg(Polo number))
    set `Character` to (arg(Character))
    # Scratch note: This is the only thing I changed here. I think.
    #   It just enables the polo when it's used
    replace item (arg(Polo number)) of @("Enabled List") with (1)
    broadcast ("Start Polo")
```

---

<a id="script-009"></a>

### 009. when I start as a clone

Category: `clone hat` · Root block ID: `Mu` · [Open `.scr`](scripts/009_when_I_start_as_a_clone.scr)

```text
# Target: Icons (Sprite)
# Script 009 | clone hat
# Entry: when I start as a clone
# Root Scratch block ID: Mu
# Workspace position: (x=963, y=1446)
# Code blocks in script: 174 | body lines: 54
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I start as a clone
show
go to front layer
forever:
    if (((touching?(mouse-pointer) and mouse down?) and (not (letter_of(4, costume name) = "c"))) and ((`Window` = 0) and (`Icon taken?` = 0))) then:
        set `X` to (x position)
        set `Y` to (y position)
        set `Icon taken?` to (1)
        next costume
        go to front layer
        repeat until (not mouse down?):
            go to (mouse-pointer)
            change y by (10)
        set `Icon taken?` to (0)
        set `temp` to (costume name)
        switch costume to ("hitbox")
        if ((touching?("Polo 1") and (item(@Polos, 1) = 0)) and ((y position > -45) and (`Place taken` = 0))) then:
            switch costume to (`temp`)
            Start Polo (1) with Character (join(letter_of(1, costume name), letter_of(2, costume name)))
            do functions
        else:
            if ((touching?("Polo 2") and (item(@Polos, 2) = 0)) and ((y position > -45) and (`Place taken` = 0))) then:
                switch costume to (`temp`)
                Start Polo (2) with Character (join(letter_of(1, costume name), letter_of(2, costume name)))
                do functions
            else:
                if ((touching?("Polo 3") and (item(@Polos, 3) = 0)) and ((y position > -45) and (`Place taken` = 0))) then:
                    switch costume to (`temp`)
                    Start Polo (3) with Character (join(letter_of(1, costume name), letter_of(2, costume name)))
                    do functions
                else:
                    if ((touching?("Polo 4") and (item(@Polos, 4) = 0)) and ((y position > -45) and (`Place taken` = 0))) then:
                        switch costume to (`temp`)
                        Start Polo (4) with Character (join(letter_of(1, costume name), letter_of(2, costume name)))
                        do functions
                    else:
                        if ((touching?("Polo 5") and (item(@Polos, 5) = 0)) and ((y position > -45) and (`Place taken` = 0))) then:
                            switch costume to (`temp`)
                            Start Polo (5) with Character (join(letter_of(1, costume name), letter_of(2, costume name)))
                            do functions
                        else:
                            if ((touching?("Polo 6") and (item(@Polos, 6) = 0)) and ((y position > -45) and (`Place taken` = 0))) then:
                                switch costume to (`temp`)
                                Start Polo (6) with Character (join(letter_of(1, costume name), letter_of(2, costume name)))
                                do functions
                            else:
                                if ((touching?("Polo 7") and (item(@Polos, 7) = 0)) and ((y position > -45) and (`Place taken` = 0))) then:
                                    switch costume to (`temp`)
                                    Start Polo (7) with Character (join(letter_of(1, costume name), letter_of(2, costume name)))
                                    do functions
                                else:
                                    switch costume to (`temp`)
                                    switch costume to (costume number - 1)
                                    glide (0.3) secs to x=(`X`) y=(`Y`)
```

---

<a id="script-010"></a>

### 010. define do functions

Category: `custom block definition` · Root block ID: `r4` · [Open `.scr`](scripts/010_define_do_functions.scr)

```text
# Target: Icons (Sprite)
# Script 010 | custom block definition
# Entry: define do functions
# Root Scratch block ID: r4
# Workspace position: (x=942, y=4710)
# Code blocks in script: 34 | body lines: 21
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define do functions
    go to x=(`X`) y=(`Y`)
    if (contains(costume name, "fake20")) then:
        switch costume to ("20-c")
        wait (2) seconds
    else:
        next costume
    set ghost effect to (100)
    repeat (5) times:
        change ghost effect by (-20)
    wait (0.3) seconds
    wait until (letter_of(round(join(letter_of(1, costume name), letter_of(2, costume name))), @Characters) = 0)
    hide
    switch costume to (costume number - 2)
    set size to (180) %
    set ghost effect to (100)
    show
    repeat (8) times:
        change size by (-10) %
        change ghost effect by (-12)
    set ghost effect to (0)
```

---

<a id="script-011"></a>

### 011. when I receive Put some Character

Category: `broadcast hat` · Root block ID: `NF` · [Open `.scr`](scripts/011_when_I_receive_Put_some_Character.scr)

```text
# Target: Icons (Sprite)
# Script 011 | broadcast hat
# Entry: when I receive Put some Character
# Root Scratch block ID: NF
# Workspace position: (x=963, y=6407)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Put some Character"
Start Polo (`Random Polo`) with Character (`Random character`)
```
