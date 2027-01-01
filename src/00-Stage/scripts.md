# All scripts — Stage

Target folder: [`00-Stage/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)

Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).

## Index

- [001. when green flag clicked](#script-001) — `green-flag hat` — 4 lines · [`.scr`](scripts/001_when_green_flag_clicked.scr)
- [002. when I receive Phase 2](#script-002) — `broadcast hat` — 3 lines · [`.scr`](scripts/002_when_I_receive_Phase_2.scr)
- [003. when green flag clicked](#script-003) — `green-flag hat` — 5 lines · [`.scr`](scripts/003_when_green_flag_clicked.scr)
- [004. define Set Delay %s](#script-004) — `custom block definition` — 2 lines · [`.scr`](scripts/004_define_Set_Delay_arg.scr)
- [005. when I receive start](#script-005) — `broadcast hat` — 3 lines · [`.scr`](scripts/005_when_I_receive_start.scr)
- [006. when I receive Loop 2](#script-006) — `broadcast hat` — 1 lines · [`.scr`](scripts/006_when_I_receive_Loop_2.scr)
- [007. stack data_deletealloflist](#script-007) — `top-level stack (no event hat)` — 1 lines · [`.scr`](scripts/007_stack_data_deletealloflist.scr)
- [008. stack data_deletealloflist](#script-008) — `top-level stack (no event hat)` — 3 lines · [`.scr`](scripts/008_stack_data_deletealloflist.scr)
- [009. stack control_wait](#script-009) — `top-level stack (no event hat)` — 1 lines · [`.scr`](scripts/009_stack_control_wait.scr)
- [010. stack data_addtolist](#script-010) — `top-level stack (no event hat)` — 1 lines · [`.scr`](scripts/010_stack_data_addtolist.scr)
- [011. stack data_deleteoflist](#script-011) — `top-level stack (no event hat)` — 1 lines · [`.scr`](scripts/011_stack_data_deleteoflist.scr)
- [012. define reset characters](#script-012) — `custom block definition` — 7 lines · [`.scr`](scripts/012_define_reset_characters.scr)
- [013. stack data_deletealloflist](#script-013) — `top-level stack (no event hat)` — 3 lines · [`.scr`](scripts/013_stack_data_deletealloflist.scr)
- [014. stack data_deletealloflist](#script-014) — `top-level stack (no event hat)` — 3 lines · [`.scr`](scripts/014_stack_data_deletealloflist.scr)
- [015. stack data_deletealloflist](#script-015) — `top-level stack (no event hat)` — 3 lines · [`.scr`](scripts/015_stack_data_deletealloflist.scr)
- [016. when I receive Restart](#script-016) — `broadcast hat` — 4 lines · [`.scr`](scripts/016_when_I_receive_Restart.scr)
- [017. when green flag clicked](#script-017) — `green-flag hat` — 4 lines · [`.scr`](scripts/017_when_green_flag_clicked.scr)

---

<a id="script-001"></a>

### 001. when green flag clicked

Category: `green-flag hat` · Root block ID: `K}XiqkE-S4L9aOa6}gS2` · [Open `.scr`](scripts/001_when_green_flag_clicked.scr)

```text
# Target: Stage (Stage)
# Script 001 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: K}XiqkE-S4L9aOa6}gS2
# Workspace position: (x=326, y=10)
# Code blocks in script: 2 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
# Scratch note: The default BPM is 120.
#   Just type your BPM in this space to change it.
Set Delay (200)
```

---

<a id="script-002"></a>

### 002. when I receive Phase 2

Category: `broadcast hat` · Root block ID: `.r[OZ59CK{ayf26rzfr(` · [Open `.scr`](scripts/002_when_I_receive_Phase_2.scr)

```text
# Target: Stage (Stage)
# Script 002 | broadcast hat
# Entry: when I receive Phase 2
# Root Scratch block ID: .r[OZ59CK{ayf26rzfr(
# Workspace position: (x=-403, y=54)
# Code blocks in script: 4 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Phase 2"
switch backdrop to ("backdropevil")
Set Delay (140)
```

---

<a id="script-003"></a>

### 003. when green flag clicked

Category: `green-flag hat` · Root block ID: `C#` · [Open `.scr`](scripts/003_when_green_flag_clicked.scr)

```text
# Target: Stage (Stage)
# Script 003 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: C#
# Workspace position: (x=-30, y=58)
# Code blocks in script: 6 | body lines: 5
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
switch backdrop to ("backdropcute")
set `phase` to (1)
broadcast ("start")
reset characters
```

---

<a id="script-004"></a>

### 004. define Set Delay %s

Category: `custom block definition` · Root block ID: `YuDN-.2;09a5*wD[:21j` · [Open `.scr`](scripts/004_define_Set_Delay_arg.scr)

```text
# Target: Stage (Stage)
# Script 004 | custom block definition
# Entry: define Set Delay %s
# Root Scratch block ID: YuDN-.2;09a5*wD[:21j
# Workspace position: (x=316, y=148)
# Code blocks in script: 9 | body lines: 2
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define Set Delay (DELAY)  # warp: run without screen refresh
    set `Delay` to (floor((((60 / arg(DELAY)) * 16) * 20)) / 20)
```

---

<a id="script-005"></a>

### 005. when I receive start

Category: `broadcast hat` · Root block ID: `C9` · [Open `.scr`](scripts/005_when_I_receive_start.scr)

```text
# Target: Stage (Stage)
# Script 005 | broadcast hat
# Entry: when I receive start
# Root Scratch block ID: C9
# Workspace position: (x=48, y=464)
# Code blocks in script: 3 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "start"
broadcast ("Restart")
reset characters
```

---

<a id="script-006"></a>

### 006. when I receive Loop 2

Category: `broadcast hat` · Root block ID: `3NwKhKzQ}kD.hHDHe%h|` · [Open `.scr`](scripts/006_when_I_receive_Loop_2.scr)

```text
# Target: Stage (Stage)
# Script 006 | broadcast hat
# Entry: when I receive Loop 2
# Root Scratch block ID: 3NwKhKzQ}kD.hHDHe%h|
# Workspace position: (x=1336, y=472)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Loop 2"
```

---

<a id="script-007"></a>

### 007. stack data_deletealloflist

Category: `top-level stack (no event hat)` · Root block ID: `-(=5nwLXz}i/rkZi67^u` · [Open `.scr`](scripts/007_stack_data_deletealloflist.scr)

```text
# Target: Stage (Stage)
# Script 007 | top-level stack (no event hat)
# Entry: stack data_deletealloflist
# Root Scratch block ID: -(=5nwLXz}i/rkZi67^u
# Workspace position: (x=1016, y=481)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

delete all of @Characters
```

---

<a id="script-008"></a>

### 008. stack data_deletealloflist

Category: `top-level stack (no event hat)` · Root block ID: `i4Y)*0q8,{-Z};~X-Z_2` · [Open `.scr`](scripts/008_stack_data_deletealloflist.scr)

```text
# Target: Stage (Stage)
# Script 008 | top-level stack (no event hat)
# Entry: stack data_deletealloflist
# Root Scratch block ID: i4Y)*0q8,{-Z};~X-Z_2
# Workspace position: (x=628, y=544)
# Code blocks in script: 3 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

delete all of @Characters
repeat (20) times:
    add (0) to @Characters
```

---

<a id="script-009"></a>

### 009. stack control_wait

Category: `top-level stack (no event hat)` · Root block ID: `|w;X]+9~,FG#ZNrL7fPk` · [Open `.scr`](scripts/009_stack_control_wait.scr)

```text
# Target: Stage (Stage)
# Script 009 | top-level stack (no event hat)
# Entry: stack control_wait
# Root Scratch block ID: |w;X]+9~,FG#ZNrL7fPk
# Workspace position: (x=1422, y=581)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

wait (1) seconds
```

---

<a id="script-010"></a>

### 010. stack data_addtolist

Category: `top-level stack (no event hat)` · Root block ID: `lNUiw%0c,8zbyu1wspFH` · [Open `.scr`](scripts/010_stack_data_addtolist.scr)

```text
# Target: Stage (Stage)
# Script 010 | top-level stack (no event hat)
# Entry: stack data_addtolist
# Root Scratch block ID: lNUiw%0c,8zbyu1wspFH
# Workspace position: (x=1006, y=606)
# Code blocks in script: 1 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

add (1) to @Characters
```

---

<a id="script-011"></a>

### 011. stack data_deleteoflist

Category: `top-level stack (no event hat)` · Root block ID: `=^?vUp.V=DuyKys:hd$P` · [Open `.scr`](scripts/011_stack_data_deleteoflist.scr)

```text
# Target: Stage (Stage)
# Script 011 | top-level stack (no event hat)
# Entry: stack data_deleteoflist
# Root Scratch block ID: =^?vUp.V=DuyKys:hd$P
# Workspace position: (x=1521, y=673)
# Code blocks in script: 2 | body lines: 1
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

delete item (length(@Characters)) of @Characters
```

---

<a id="script-012"></a>

### 012. define reset characters

Category: `custom block definition` · Root block ID: `lF` · [Open `.scr`](scripts/012_define_reset_characters.scr)

```text
# Target: Stage (Stage)
# Script 012 | custom block definition
# Entry: define reset characters
# Root Scratch block ID: lF
# Workspace position: (x=48, y=688)
# Code blocks in script: 8 | body lines: 7
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

define reset characters  # warp: run without screen refresh
    delete all of @Characters
    delete all of @Polos
    repeat (20) times:
        add (0) to @Characters
    repeat (7) times:
        add (0) to @Polos
```

---

<a id="script-013"></a>

### 013. stack data_deletealloflist

Category: `top-level stack (no event hat)` · Root block ID: `Fc1nb8z:g%og}[lFs87y` · [Open `.scr`](scripts/013_stack_data_deletealloflist.scr)

```text
# Target: Stage (Stage)
# Script 013 | top-level stack (no event hat)
# Entry: stack data_deletealloflist
# Root Scratch block ID: Fc1nb8z:g%og}[lFs87y
# Workspace position: (x=1265, y=756)
# Code blocks in script: 3 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

delete all of @("Enabled List")
repeat (7) times:
    add (1) to @("Enabled List")
```

---

<a id="script-014"></a>

### 014. stack data_deletealloflist

Category: `top-level stack (no event hat)` · Root block ID: `X4KA5$)L}*#o?os%Tu:y` · [Open `.scr`](scripts/014_stack_data_deletealloflist.scr)

```text
# Target: Stage (Stage)
# Script 014 | top-level stack (no event hat)
# Entry: stack data_deletealloflist
# Root Scratch block ID: X4KA5$)L}*#o?os%Tu:y
# Workspace position: (x=904, y=830)
# Code blocks in script: 3 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

delete all of @Characters
repeat (20) times:
    add (1) to @Characters
```

---

<a id="script-015"></a>

### 015. stack data_deletealloflist

Category: `top-level stack (no event hat)` · Root block ID: `n_YwaV[,,6tiS@~kzM)}` · [Open `.scr`](scripts/015_stack_data_deletealloflist.scr)

```text
# Target: Stage (Stage)
# Script 015 | top-level stack (no event hat)
# Entry: stack data_deletealloflist
# Root Scratch block ID: n_YwaV[,,6tiS@~kzM)}
# Workspace position: (x=557, y=846)
# Code blocks in script: 3 | body lines: 3
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

delete all of @Characters
repeat (19) times:
    add (1) to @Characters
```

---

<a id="script-016"></a>

### 016. when I receive Restart

Category: `broadcast hat` · Root block ID: `Cy` · [Open `.scr`](scripts/016_when_I_receive_Restart.scr)

```text
# Target: Stage (Stage)
# Script 016 | broadcast hat
# Entry: when I receive Restart
# Root Scratch block ID: Cy
# Workspace position: (x=48, y=2504)
# Code blocks in script: 4 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when I receive "Restart"
set `Auto mode` to (0)
set `Icon taken?` to (0)
reset characters
```

---

<a id="script-017"></a>

### 017. when green flag clicked

Category: `green-flag hat` · Root block ID: `C6` · [Open `.scr`](scripts/017_when_green_flag_clicked.scr)

```text
# Target: Stage (Stage)
# Script 017 | green-flag hat
# Entry: when green flag clicked
# Root Scratch block ID: C6
# Workspace position: (x=48, y=2776)
# Code blocks in script: 5 | body lines: 4
# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)
# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.

when green flag clicked
forever:
    if (`Putted characters` = 0) then:
        reset timer
```
