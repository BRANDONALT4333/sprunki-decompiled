# Architecture and code map

This document summarizes what is directly visible in the decompiled project. Group names below are **navigation labels derived from target names and custom block signatures**, not extra metadata in Scratch.

## 1. Format and origin of the file

- Source file: `Incredibox - Sprunki.sb3` (50,303,613 bytes, SHA-256 `58d973bd7ecc38ae6bd13aad08da57ce3ec096da623179a39112156d244af840`).
- Scratch format `semver`: `3.0.0`; Scratch VM version recorded in metadata: `4.5.456`.
- Editor user-agent string recorded in metadata: `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15`.
- Custom extensions: `[]` — **vanilla Scratch 3 blocks only** (no extension opcodes).
- Targets: **46** (**1** Stage + **45** sprites).
- ZIP member timestamps in the supplied archive: `2024-09-07 01:20` (reported by ZIP headers; see `project/manifest.json`).
- The archive contains 54 original Scratch comments, including modder-facing instructions about animation loops, mute handling, and tempo (`Delay`/BPM). Those notes are preserved verbatim in the `.scr` files and quoted below.

## 2. Big picture: how the project runs

Sprunki is built as a **Scratch state-and-broadcast project**, not as a single linear `main()` function:

1. **Concurrent green-flag and broadcast scripts.** Scratch runs every matching hat script concurrently. This project has **61** green-flag hats, **201** `when I receive` hats across 15 received broadcast names, **27** sprite-click hats, **6** clone-start hats, and **3** key-press hats.
2. **Broadcasts are the message bus.** UI buttons and the Stage broadcast messages such as `start`, `Restart`, `Start Polo`, `Put some Character`, `Loop 1`, `Loop 2`, `Phase 2`, `settings`, `close`, `home`, and `gallery`. See [BROADCASTS.md](BROADCASTS.md) for exact senders and receivers with line links.
3. **Global state lives on the Stage; per-sprite state lives locally.** Stage variables include `Delay`, `Auto mode`, `Polo number`, `Character`, `phase`, `Dark mode`, `Accent color`, `Window`, and `gallery page` (full table in [VARIABLES_AND_LISTS.md](VARIABLES_AND_LISTS.md)).
4. **Global lists track slot/enabled state.** Stage lists and their initial values:

| List | Initial value |
|---|---|
| `Characters` | `["1", "1", "1", "0", "0", "1", "1", "1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"]` |
| `Polos` | `["1", "1", "1", "1", "1", "1", "1"]` |
| `Enabled List` | `["1", "1", "1", "1", "1", "1", "1"]` |
| `Set of Buttons Enable List` | `["0", "0", "0", "0", "0", "0", "0"]` |
| `test` | `[]` |

5. **Characters and Polos are separate sprites.** Performer sprites (Oren, Raddy, etc.) own the loop audio/costumes, while `Polo 1`…`Polo 7` are the seven character slots on stage. `Icons`, `Mute Buttons`, and controller sprites coordinate selection, muting, soloing, and removal via broadcasts, lists, and local variables.
6. **Custom blocks organize loop playback and animation.** The project defines **190** custom blocks and calls them **938** times. Many definitions use `warp=true` (run without screen refresh) so setup/reset logic executes atomically within one frame. See [CUSTOM_BLOCKS.md](CUSTOM_BLOCKS.md).

## 3. Phase 2 (horror mode) transition

- The `Phase 2` broadcast is **sent from 1 call site(s)** in: **Black?**.
- It is **received by 32 scripts across 32 targets**: Accent color, Blue (Jevin), Brown (brud), Dark mode, Fun Bot, Gold (Garnold), Gray (Gray), Green (Vineria), Lime (OWAKCX), Mr. Fun Computer, Mr. Sun, Mr. Tree, Orange (Oren), Pink (Pinki), Polo 2, Polo 3, Polo 4, Polo 5, Polo 6, Polo 7, Preview, Purple (Durple), Red (Raddy), Reset button, Silver (Clukr), Sky blue (Sky), Stage, Tan (Tunner), White (Wenda), Yellow (Simon), dark, loop controller.
- Stage backdrops include `backdropcute` and `backdropevil` (look at the Stage `looks_switchbackdropto` blocks).
- Start tracing at the sender links in [BROADCASTS.md](BROADCASTS.md#b-330708acff) and follow each receiver script. Characters typically switch costume sets, sounds/loops, and layer/effect state on this broadcast.

## 4. Timing and BPM controls

Original Stage notes about BPM:

> The default BPM is 120.
> If you want to change it, replace the number in the middle with the BPM of your project.
>
> The default BPM is 120.
> Just type your BPM in this space to change it.
>
Decompiled `Set Delay …` lines found in the code (grouped by distinct line text per target):

| Target / script line | Decompiled line |
|---|---|
| [00-Stage/001_when_green_flag_clicked.scr:L13](../src/00-Stage/scripts/001_when_green_flag_clicked.scr#L13) | `Set Delay (200)` |
| [00-Stage/002_when_I_receive_Phase_2.scr:L12](../src/00-Stage/scripts/002_when_I_receive_Phase_2.scr#L12) | `Set Delay (140)` |
| [00-Stage/004_define_Set_Delay_arg.scr:L10](../src/00-Stage/scripts/004_define_Set_Delay_arg.scr#L10) | `define Set Delay (DELAY)  # warp: run without screen refresh` |

## 5. Navigation grouping of all 46 targets

- **Stage:** Stage
- **Performers defining `play loop %s` (20):** Orange (Oren), Red (Raddy), Silver (Clukr), Fun Bot, Green (Vineria), Gray (Gray), Brown (brud), Gold (Garnold), Lime (OWAKCX), Sky blue (Sky), Mr. Sun, Purple (Durple), Mr. Tree, Yellow (Simon), Tan (Tunner), Mr. Fun Computer, White (Wenda), Pink (Pinki), Blue (Jevin), Black?
- **Polo slot sprites (7):** Polo 1, Polo 2, Polo 3, Polo 4, Polo 5, Polo 6, Polo 7
- **UI, assets, and controller sprites (18):** Assets, Icons, Preview, Bars, Close button, More button, Reset button, Settings, Dark mode, Accent color, Mute Buttons, loop controller, other controller, dark, Gallery, remove from gallery, gallery button, gallery screen + button

## 6. Original Scratch author notes (long-form documentation in the project)

These are verbatim notes embedded by the project's author(s) in Scratch. Reading them alongside the linked scripts explains intent that raw block JSON cannot convey.

<details><summary><strong>Orange (Oren)</strong> — --READ THIS PLEASE--</summary>

> --READ THIS PLEASE--
> (you can delete these 2 blocks after)
> 
> - These 2 blocks do the same thing, but the red block will only change the costume if the polo is not muted. 
> 
> - Use the red block instead of the purple one when making animations. 
> 
> - If you don't use the red block, the polo will try to do it's animation while muted, and that will cause it to stutter
> 
> - The only drawback to using the red block is that you have to type in the name of the costume instead of selecting it from the drop-down menu that the purple block has.
> 
> - If you have any questions, ask me in the comments.
> 
> ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

Attached block: [007_stack_procedures_call.scr line 10](../src/01-Orange_Oren/scripts/007_stack_procedures_call.scr#L10)

</details>

<details><summary><strong>Orange (Oren)</strong> — This is the code for the previously mentioned red block. First, it checks if the</summary>

> This is the code for the previously mentioned red block. First, it checks if the current polo that this sprite is located on is muted. Then it either sets this sprite to the specified costume, or sets it to the default.

Attached block: [014_define_Switch_Costume_arg.scr line 10](../src/01-Orange_Oren/scripts/014_define_Switch_Costume_arg.scr#L10)

</details>

<details><summary><strong>Red (Raddy)</strong> — --READ THIS PLEASE--</summary>

> --READ THIS PLEASE--
> (you can delete these 2 blocks after)
> 
> - These 2 blocks do the same thing, but the red block will only change the costume if the polo is not muted. 
> 
> - Use the red block instead of the purple one when making animations. 
> 
> - If you don't use the red block, the polo will try to do it's animation while muted, and that will cause it to stutter
> 
> - The only drawback to using the red block is that you have to type in the name of the costume instead of selecting it from the drop-down menu that the purple block has.
> 
> - If you have any questions, ask me in the comments.
> 
> ↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓↓

Unattached workspace note (position recorded in target.json).

</details>

<details><summary><strong>Red (Raddy)</strong> — This is the code for the previously mentioned red block. First, it checks if the</summary>

> This is the code for the previously mentioned red block. First, it checks if the current polo that this sprite is located on is muted. Then it either sets this sprite to the specified costume, or sets it to the default.

Unattached workspace note (position recorded in target.json).

</details>

<details><summary><strong>Assets</strong> — Use these mouth and text assets to make animations and visuals for your mod!</summary>

> Use these mouth and text assets to make animations and visuals for your mod!
> 
> Credits to @craftyvision and @IncrediFedor1825

Unattached workspace note (position recorded in target.json).

</details>

<details><summary><strong>Icons</strong> — All the icons are in the same sprite. You just need to insert your icons into th</summary>

> All the icons are in the same sprite. You just need to insert your icons into the costumes. There are 3 icon positions for every sound: a - normal, b - dragged (have a shadow), and c - putted. 
> 
> ATTENTION: Do not change costume names, otherwise the project will not run properly

Unattached workspace note (position recorded in target.json).

</details>

<details><summary><strong>Preview</strong> — Create a preview art so people could be interested in your project. To make it v</summary>

> Create a preview art so people could be interested in your project. To make it visible, just stop the project and save it before leaving.

Unattached workspace note (position recorded in target.json).

</details>

## 7. Per-target quick map

| Target | Costumes | Sounds | Local vars | Broadcasts received (unique) | Custom block proccodes (sample) |
|---|---:|---:|---:|---|---|
| [Stage](../src/00-Stage/README.md) | 5 | 0 | 24 | `Loop 2`, `Phase 2`, `Restart`, `start` | `Set Delay %s`, `reset characters` |
| [Orange (Oren)](../src/01-Orange_Oren/README.md) | 12 | 4 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `boom %s`, `delay kick` (+6 more) |
| [Red (Raddy)](../src/02-Red_Raddy/README.md) | 11 | 4 | 9 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+5 more) |
| [Silver (Clukr)](../src/03-Silver_Clukr/README.md) | 13 | 4 | 6 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+4 more) |
| [Fun Bot](../src/04-Fun_Bot/README.md) | 18 | 4 | 6 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `amen break ya`, `blabla` (+4 more) |
| [Green (Vineria)](../src/05-Green_Vineria/README.md) | 14 | 4 | 6 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+4 more) |
| [Gray (Gray)](../src/06-Gray_Gray/README.md) | 21 | 4 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+3 more) |
| [Brown (brud)](../src/07-Brown_brud/README.md) | 19 | 4 | 6 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+4 more) |
| [Gold (Garnold)](../src/08-Gold_Garnold/README.md) | 15 | 4 | 6 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `boringgggg`, `function` (+4 more) |
| [Lime (OWAKCX)](../src/09-Lime_OWAKCX/README.md) | 22 | 4 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+3 more) |
| [Sky blue (Sky)](../src/10-Sky_blue_Sky/README.md) | 17 | 4 | 21 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+3 more) |
| [Mr. Sun](../src/11-Mr._Sun/README.md) | 14 | 4 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `(o) %s`, `:D`, `Stuff %s`, `Switch Costume %s` (+4 more) |
| [Purple (Durple)](../src/12-Purple_Durple/README.md) | 29 | 6 | 16 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+3 more) |
| [Mr. Tree](../src/13-Mr._Tree/README.md) | 10 | 4 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+3 more) |
| [Yellow (Simon)](../src/14-Yellow_Simon/README.md) | 11 | 6 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `erherityioreotofwe %s`, `function` (+3 more) |
| [Tan (Tunner)](../src/15-Tan_Tunner/README.md) | 25 | 4 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `anim whistle %s %s`, `function` (+4 more) |
| [Mr. Fun Computer](../src/16-Mr._Fun_Computer/README.md) | 36 | 4 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+2 more) |
| [White (Wenda)](../src/17-White_Wenda/README.md) | 25 | 5 | 22 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `crazy %s`, `function` (+6 more) |
| [Pink (Pinki)](../src/18-Pink_Pinki/README.md) | 19 | 4 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `ahhh`, `function` (+5 more) |
| [Blue (Jevin)](../src/19-Blue_Jevin/README.md) | 16 | 6 | 9 | `Kill someone`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+4 more) |
| [Black?](../src/20-Black/README.md) | 1 | 2 | 3 | `Kill someone`, `Loop 1`, `Loop 2`, `Restart`, `Start Polo` | `Stuff %s`, `Switch Costume %s`, `function`, `go down` (+1 more) |
| [Assets](../src/21-Assets/README.md) | 5 | 0 | 0 | — | — |
| [Icons](../src/22-Icons/README.md) | 63 | 0 | 2 | `Loop 1`, `Loop 2`, `Put some Character`, `start` | `Create icons`, `Start Polo %s with Character %s`, `do functions` |
| [Preview](../src/23-Preview/README.md) | 3 | 1 | 0 | `Phase 2` | — |
| [Bars](../src/24-Bars/README.md) | 3 | 1 | 0 | `start` | — |
| [Close button](../src/25-Close_button/README.md) | 1 | 1 | 0 | `gallery`, `settings` | — |
| [More button](../src/26-More_button/README.md) | 1 | 1 | 1 | `Layer 1`, `start` | — |
| [Reset button](../src/27-Reset_button/README.md) | 16 | 1 | 0 | `Layer 1`, `Loop 1`, `Loop 2`, `Phase 2`, `Restart`, `Start loop` (+1 more) | `do functions` |
| [Settings](../src/28-Settings/README.md) | 2 | 1 | 0 | `close`, `settings` | — |
| [Dark mode](../src/29-Dark_mode/README.md) | 3 | 1 | 0 | `Phase 2`, `close`, `settings` | — |
| [Accent color](../src/30-Accent_color/README.md) | 7 | 1 | 0 | `Phase 2`, `close`, `settings` | — |
| [Polo 1](../src/31-Polo_1/README.md) | 15 | 0 | 3 | `Restart`, `home` | `Go up`, `Restart Polo`, `eye animation %s` |
| [Polo 2](../src/32-Polo_2/README.md) | 15 | 0 | 3 | `Phase 2`, `Restart`, `home` | `Go up`, `Restart Polo`, `eye animation %s` |
| [Polo 3](../src/33-Polo_3/README.md) | 15 | 0 | 3 | `Phase 2`, `Restart`, `home` | `Go up`, `Restart Polo`, `eye animation %s` |
| [Polo 4](../src/34-Polo_4/README.md) | 15 | 0 | 3 | `Phase 2`, `Restart`, `home` | `Go up`, `Restart Polo`, `eye animation %s` |
| [Polo 5](../src/35-Polo_5/README.md) | 15 | 0 | 3 | `Phase 2`, `Restart`, `home` | `Go up`, `Restart Polo`, `eye animation %s` |
| [Polo 6](../src/36-Polo_6/README.md) | 15 | 0 | 3 | `Phase 2`, `Restart`, `home` | `Go up`, `Restart Polo`, `eye animation %s` |
| [Polo 7](../src/37-Polo_7/README.md) | 15 | 0 | 3 | `Phase 2`, `Restart`, `home` | `Go up`, `Restart Polo`, `eye animation %s` |
| [Mute Buttons](../src/38-Mute_Buttons/README.md) | 5 | 1 | 1 | `Remove polo function but not from the button, from just clicking on them like a normal human being` | `DO IT`, `Remove Function`, `Solo (Select)`, `Solo (Unmute)` (+2 more) |
| [loop controller](../src/39-loop_controller/README.md) | 1 | 1 | 1 | `Phase 2`, `Start loop` | — |
| [other controller](../src/40-other_controller/README.md) | 1 | 1 | 0 | — | — |
| [dark](../src/41-dark/README.md) | 1 | 1 | 0 | `Phase 2` | — |
| [Gallery](../src/42-Gallery/README.md) | 22 | 1 | 0 | `close`, `gallery` | — |
| [remove from gallery](../src/43-remove_from_gallery/README.md) | 1 | 1 | 0 | — | — |
| [gallery button](../src/44-gallery_button/README.md) | 1 | 1 | 1 | `Layer 1`, `start` | — |
| [gallery screen + button](../src/45-gallery_screen_button/README.md) | 4 | 1 | 2 | `close`, `gallery` | `change page by %s`, `setup` |
