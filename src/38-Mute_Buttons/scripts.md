# All scripts — Mute Buttons

Target folder: [`38-Mute_Buttons/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when green flag clicked](#script-001) — `green-flag hat` — 2 lines · [`.scr`](scripts/001_when_green_flag_clicked.scr)
- [002. define DO IT](#script-002) — `custom block definition` — 29 lines · [`.scr`](scripts/002_define_DO_IT.scr)
- [003. stack sensing_mousey](#script-003) — `top-level stack (no event hat)` — 1 lines · [`.scr`](scripts/003_stack_sensing_mousey.scr)
- [004. when I start as a clone](#script-004) — `clone hat` — 23 lines · [`.scr`](scripts/004_when_I_start_as_a_clone.scr)
- [005. when I start as a clone](#script-005) — `clone hat` — 9 lines · [`.scr`](scripts/005_when_I_start_as_a_clone.scr)
- [006. when I start as a clone](#script-006) — `clone hat` — 34 lines · [`.scr`](scripts/006_when_I_start_as_a_clone.scr)
- [007. stack data_replaceitemoflist](#script-007) — `top-level stack (no event hat)` — 1 lines · [`.scr`](scripts/007_stack_data_replaceitemoflist.scr)
- [008. stack data_itemoflist](#script-008) — `top-level stack (no event hat)` — 1 lines · [`.scr`](scripts/008_stack_data_itemoflist.scr)
- [009. stack control_if_else](#script-009) — `top-level stack (no event hat)` — 5 lines · [`.scr`](scripts/009_stack_control_if_else.scr)
- [010. define Solo Function](#script-010) — `custom block definition` — 19 lines · [`.scr`](scripts/010_define_Solo_Function.scr)
- [011. define Solo (Unmute)](#script-011) — `custom block definition` — 4 lines · [`.scr`](scripts/011_define_Solo_Unmute.scr)
- [012. when I receive Remove polo function but not from the button, from just clicking on them like a normal human being](#script-012) — `broadcast hat` — 6 lines · [`.scr`](scripts/012_when_I_receive_Remove_polo_function_but_not_from_c97e8a.scr)
- [013. define Solo (Select)](#script-013) — `custom block definition` — 5 lines · [`.scr`](scripts/013_define_Solo_Select.scr)
- [014. define remove function for non-x button users](#script-014) — `custom block definition` — 14 lines · [`.scr`](scripts/014_define_remove_function_for_non-x_button_users.scr)
- [015. define Remove Function](#script-015) — `custom block definition` — 8 lines · [`.scr`](scripts/015_define_Remove_Function.scr)

---

<a id="script-001"></a>

### 001. when green flag clicked

Category: `green-flag hat` · Root block ID: `O-DGW+le37R5yOg?Qs/]` · [Open `.scr`](scripts/001_when_green_flag_clicked.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 001 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: O-DGW+le37R5yOg?Qs/]
# Workspace position: (x=-96, y=-582)
# Code blocks in script: 2 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
DO IT
```

---

<a id="script-002"></a>

### 002. define DO IT

Category: `custom block definition` · Root block ID: `6whGmjJa*.}2hafqYjA9` · [Open `.scr`](scripts/002_define_DO_IT.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 002 | custom block definition
# Entry: define DO IT
# Root Scratch block ID: 6whGmjJa*.}2hafqYjA9
# Workspace position: (x=73, y=-572)
# Code blocks in script: 37 | body lines: 29
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: Generate Buttons
# Scratch note: This instantly generates all of the buttons and also fills up the 2 lists up to their needed length.
define DO IT  # warp: run without screen refresh
    hide
    delete all of @("Enabled List")
    repeat (7) times:
        add (0) to @("Enabled List")
    delete all of @("Set of Buttons Enable List")
    repeat (7) times:
        add (0) to @("Set of Buttons Enable List")
    go to x=(-192) y=(-40)
    set `Buttons Numba` to (1)
    repeat (7) times:
        switch costume to ("Base")
        create clone of (myself)
        change x by (-16)
        switch costume to ("Mute")
        create clone of (myself)
        change x by (16)
        switch costume to ("Solo")
        create clone of (myself)
        change x by (16)
        switch costume to ("Remove")
        create clone of (myself)
        change x by (-16)
        change x by (64)
        change `Buttons Numba` by (1)
    switch costume to ("OG")
    hide
```

---

<a id="script-003"></a>

### 003. stack sensing_mousey

Category: `top-level stack (no event hat)` · Root block ID: ``{$~udWL)F25_Uw`:K2L` · [Open `.scr`](scripts/003_stack_sensing_mousey.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 003 | top-level stack (no event hat)
# Entry: stack sensing_mousey
# Root Scratch block ID: `{$~udWL)F25_Uw`:K2L
# Workspace position: (x=-640, y=581)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Standalone reporter/shadow expression: mouse y
```

---

<a id="script-004"></a>

### 004. when I start as a clone

Category: `clone hat` · Root block ID: `[IrI/genU{Y;i1H5(Ma%` · [Open `.scr`](scripts/004_when_I_start_as_a_clone.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 004 | clone hat
# Entry: when I start as a clone
# Root Scratch block ID: [IrI/genU{Y;i1H5(Ma%
# Workspace position: (x=-2616, y=618)
# Code blocks in script: 67 | body lines: 23
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: Appearing and Disappearing
# Scratch note: Code for buttons appearing + disappearing.
when I start as a clone
set ghost effect to (100)
show
if (costume number = 1) then:
    forever:
        wait until (((((mouse x > (x position - 32)) and (mouse x < (x position + 32))) and ((mouse y > -58) and (mouse y < 100))) and (item(@Polos, `Buttons Numba`) = 1)) and (`Icon taken?` = 0))
        replace item (`Buttons Numba`) of @("Set of Buttons Enable List") with (1)
        repeat (2) times:
            change ghost effect by (-50)
        wait until (not (((((mouse x > (x position - 32)) and (mouse x < (x position + 32))) and ((mouse y > -58) and (mouse y < 100))) and (item(@Polos, `Buttons Numba`) = 1)) and (`Icon taken?` = 0)))
        replace item (`Buttons Numba`) of @("Set of Buttons Enable List") with (0)
        repeat (2) times:
            change ghost effect by (50)
else:
    forever:
        wait until (item(@("Set of Buttons Enable List"), `Buttons Numba`) = 1)
        repeat (2) times:
            change ghost effect by (-50)
        wait until (item(@("Set of Buttons Enable List"), `Buttons Numba`) = 0)
        repeat (2) times:
            change ghost effect by (50)
```

---

<a id="script-005"></a>

### 005. when I start as a clone

Category: `clone hat` · Root block ID: `lhD#{!kB;3v6[Jo#H?ou` · [Open `.scr`](scripts/005_when_I_start_as_a_clone.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 005 | clone hat
# Entry: when I start as a clone
# Root Scratch block ID: lhD#{!kB;3v6[Jo#H?ou
# Workspace position: (x=361, y=868)
# Code blocks in script: 12 | body lines: 9
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: Button Glow
# Scratch note: Makes buttons glow when hovered over
when I start as a clone
if (not (costume number = 1)) then:
    forever:
        if (distance_to(mouse-pointer) < 8) then:
            set brightness effect to (100)
        else:
            set brightness effect to (0)
```

---

<a id="script-006"></a>

### 006. when I start as a clone

Category: `clone hat` · Root block ID: `Ov+M)Gb$Fd=d3lP^cWcL` · [Open `.scr`](scripts/006_when_I_start_as_a_clone.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 006 | clone hat
# Entry: when I start as a clone
# Root Scratch block ID: Ov+M)Gb$Fd=d3lP^cWcL
# Workspace position: (x=33, y=1478)
# Code blocks in script: 98 | body lines: 34
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: Button Functionality
# Scratch note: Button Functionality
when I start as a clone
# Scratch note: Mute functionality
# Scratch note: Mute button functionality
if (costume number = 2) then:
    forever:
        wait until ((distance_to(mouse-pointer) < 8) and (not mouse down?))
        wait until (mouse down? or (not (distance_to(mouse-pointer) < 8)))
        if (mouse down? and ((`Window` = 0) and (item(@Polos, `Buttons Numba`) = 1))) then:
            if (item(@("Enabled List"), `Buttons Numba`) = 1) then:
                replace item (`Buttons Numba`) of @("Enabled List") with (0)
            else:
                replace item (`Buttons Numba`) of @("Enabled List") with (1)
else:
    # Scratch note: Solo button functionality
    if (costume number = 3) then:
        forever:
            wait until ((distance_to(mouse-pointer) < 8) and (not mouse down?))
            wait until (mouse down? or (not (distance_to(mouse-pointer) < 8)))
            if (mouse down? and ((`Window` = 0) and (item(@Polos, `Buttons Numba`) = 1))) then:
                Solo Function
    else:
        # Scratch note: Remove button functionality
        if (costume number = 4) then:
            forever:
                wait until ((distance_to(mouse-pointer) < 8) and (not mouse down?))
                wait until (mouse down? or (not (distance_to(mouse-pointer) < 8)))
                if (mouse down? and ((`Window` = 0) and (item(@Polos, `Buttons Numba`) = 1))) then:
                    if (timer > (`Delay` - 1)) then:
                        wait until ((timer > (`Delay` - .01)) or ((timer > 0) and (timer < 1)))
                        Remove Function
                    else:
                        Remove Function
```

---

<a id="script-007"></a>

### 007. stack data_replaceitemoflist

Category: `top-level stack (no event hat)` · Root block ID: `GCWUL3~_aiPy0Wy-ikws` · [Open `.scr`](scripts/007_stack_data_replaceitemoflist.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 007 | top-level stack (no event hat)
# Entry: stack data_replaceitemoflist
# Root Scratch block ID: GCWUL3~_aiPy0Wy-ikws
# Workspace position: (x=985, y=1479)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

replace item (`Buttons Numba`) of @("Enabled List") with (0)
```

---

<a id="script-008"></a>

### 008. stack data_itemoflist

Category: `top-level stack (no event hat)` · Root block ID: `u9PRH1{solQ`KixE3%.a` · [Open `.scr`](scripts/008_stack_data_itemoflist.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 008 | top-level stack (no event hat)
# Entry: stack data_itemoflist
# Root Scratch block ID: u9PRH1{solQ`KixE3%.a
# Workspace position: (x=-612, y=1641)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Standalone reporter/shadow expression: item(@("Set of Buttons Enable List"), 1)
```

---

<a id="script-009"></a>

### 009. stack control_if_else

Category: `top-level stack (no event hat)` · Root block ID: `+#[R}89~r14@dww:l!wF` · [Open `.scr`](scripts/009_stack_control_if_else.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 009 | top-level stack (no event hat)
# Entry: stack control_if_else
# Root Scratch block ID: +#[R}89~r14@dww:l!wF
# Workspace position: (x=1937, y=2304)
# Code blocks in script: 13 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

if ("") then:
    wait until ((timer > (`Delay` - -.01)) or ((timer > 0) and (timer < 1)))
    remove function for non-x button users
else:
    remove function for non-x button users
```

---

<a id="script-010"></a>

### 010. define Solo Function

Category: `custom block definition` · Root block ID: `P]WDp7PZ|^+S(,oy{U-k` · [Open `.scr`](scripts/010_define_Solo_Function.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 010 | custom block definition
# Entry: define Solo Function
# Root Scratch block ID: P]WDp7PZ|^+S(,oy{U-k
# Workspace position: (x=-837, y=2321)
# Code blocks in script: 42 | body lines: 19
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

# Scratch note: Activates when solo pressed
define Solo Function
    if (list_contains(@("Enabled List"), 1)) then:
        replace item (`Buttons Numba`) of @("Enabled List") with (0)
        if (not list_contains(@("Enabled List"), 1)) then:
            replace item (`Buttons Numba`) of @("Enabled List") with (1)
            if (timer > (`Delay` - 1)) then:
                wait until ((timer > (`Delay` - .01)) or ((timer > 0) and (timer < 1)))
                Solo (Unmute)
            else:
                Solo (Unmute)
        else:
            Solo (Select)
    else:
        if (timer > (`Delay` - 1)) then:
            wait until ((timer > (`Delay` - .01)) or ((timer > 0) and (timer < 1)))
            Solo (Select)
        else:
            Solo (Select)
```

---

<a id="script-011"></a>

### 011. define Solo (Unmute)

Category: `custom block definition` · Root block ID: `g(b2#iIm_C;S#ac{*Vd]` · [Open `.scr`](scripts/011_define_Solo_Unmute.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 011 | custom block definition
# Entry: define Solo (Unmute)
# Root Scratch block ID: g(b2#iIm_C;S#ac{*Vd]
# Workspace position: (x=-1283, y=2337)
# Code blocks in script: 5 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Solo (Unmute)  # warp: run without screen refresh
    delete all of @("Enabled List")
    repeat (7) times:
        add (1) to @("Enabled List")
```

---

<a id="script-012"></a>

### 012. when I receive Remove polo function but not from the button, from just clicking on them like a normal human being

Category: `broadcast hat` · Root block ID: `%U%I(m+=2JrzOc1Ah{Wc` · [Open `.scr`](scripts/012_when_I_receive_Remove_polo_function_but_not_from_c97e8a.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 012 | broadcast hat
# Entry: when I receive Remove polo function but not from the button, from just clicking on them like a normal human being
# Root Scratch block ID: %U%I(m+=2JrzOc1Ah{Wc
# Workspace position: (x=1338, y=2809)
# Code blocks in script: 17 | body lines: 6
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Remove polo function but not from the button, from just clicking on them like a normal human being"
if (timer > (`Delay` - 1)) then:
    wait until ((timer > (`Delay` - .01)) or ((timer > 0) and (timer < 1)))
    remove function for non-x button users
else:
    remove function for non-x button users
```

---

<a id="script-013"></a>

### 013. define Solo (Select)

Category: `custom block definition` · Root block ID: `i|72#cAdNOk{yh^/Hf)8` · [Open `.scr`](scripts/013_define_Solo_Select.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 013 | custom block definition
# Entry: define Solo (Select)
# Root Scratch block ID: i|72#cAdNOk{yh^/Hf)8
# Workspace position: (x=-1360, y=2993)
# Code blocks in script: 6 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Solo (Select)  # warp: run without screen refresh
    delete all of @("Enabled List")
    repeat (7) times:
        add (0) to @("Enabled List")
    replace item (`Buttons Numba`) of @("Enabled List") with (1)
```

---

<a id="script-014"></a>

### 014. define remove function for non-x button users

Category: `custom block definition` · Root block ID: `O-)U4G5+~y4mDkU}3X)/` · [Open `.scr`](scripts/014_define_remove_function_for_non-x_button_users.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 014 | custom block definition
# Entry: define remove function for non-x button users
# Root Scratch block ID: O-)U4G5+~y4mDkU}3X)/
# Workspace position: (x=1740, y=3104)
# Code blocks in script: 21 | body lines: 14
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define remove function for non-x button users  # warp: run without screen refresh
    if (costume number = 5) then:
        if (item(@("Enabled List"), `Polo ded lol`) = 1) then:
            set `is removed polo active?` to (1)
        else:
            set `is removed polo active?` to (0)
        set `Remove Polo` to (`Polo ded lol`)
        replace item (`Polo ded lol`) of @("Enabled List") with (0)
        if (not list_contains(@("Enabled List"), 1)) then:
            delete all of @("Enabled List")
            repeat (7) times:
                add (1) to @("Enabled List")
        if (`is removed polo active?` = 1) then:
            replace item (`Polo ded lol`) of @("Enabled List") with (1)
```

---

<a id="script-015"></a>

### 015. define Remove Function

Category: `custom block definition` · Root block ID: `5~?%_^xUevVmo(s64i*}` · [Open `.scr`](scripts/015_define_Remove_Function.scr)

```text
# Target: Mute Buttons (Sprite)
# Script 015 | custom block definition
# Entry: define Remove Function
# Root Scratch block ID: 5~?%_^xUevVmo(s64i*}
# Workspace position: (x=983, y=3237)
# Code blocks in script: 11 | body lines: 8
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Remove Function  # warp: run without screen refresh
    set `Remove Polo` to (`Buttons Numba`)
    replace item (`Buttons Numba`) of @("Enabled List") with (0)
    if (not list_contains(@("Enabled List"), 1)) then:
        delete all of @("Enabled List")
        repeat (7) times:
            add (1) to @("Enabled List")
    broadcast ("Kill someone")
```
