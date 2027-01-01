# Source tree — Sprunki: Decompiled

Source archive: `Incredibox - Sprunki.sb3` (`50,303,613` bytes, SHA-256 `58d973bd7ecc38ae6bd13aad08da57ce3ec096da623179a39112156d244af840`).

## Directory layout

```text
sprunki-decompiled/
├── README.md                       Project overview, build/run instructions, verification summary
├── NOTICE.md                       Attribution, copyright, provenance, and public-release cautions
├── SOURCE_TREE.md                  This file: annotated layout and all-target index
├── .gitignore                      Ignores local build artifacts (*.sb3, build/)
├── docs/
│   ├── ARCHITECTURE.md             Data-derived map of game flow, broadcasts, timing, and target roles
│   ├── SYNTAX.md                   Grammar and notation used in decompiled .scr scripts
│   ├── BROADCASTS.md               Every broadcast message with linked senders and receivers
│   ├── VARIABLES_AND_LISTS.md      Global/local variables and lists with IDs, scopes, initial values
│   ├── CUSTOM_BLOCKS.md            All custom block definitions (proccode, args, warp, links)
│   └── VERIFICATION.md             Round-trip, asset-hash, and block-accounting proof report
├── src/
│   └── <NN>-<target-name>/         One folder per target in original project.json order (00 = Stage)
│       ├── README.md               Properties, variables, lists, costumes, sounds, comments, script index
│       ├── scripts.md              All decompiled scripts for this target on one readable page
│       ├── scripts/                One .scr file per top-level script/stack (plus recovered orphans)
│       │   ├── 001_<trigger>.scr
│       │   └── ...
│       ├── target.json             Exact original target object with only `blocks` omitted
│       └── block-map.json          Line-number -> Scratch block ID provenance for every script
├── project/
│   ├── project.json                Complete canonical Scratch 3 project JSON (pretty-printed, deep-equal)
│   ├── manifest.json               Every .sb3 asset member -> repo file path, SHA-256, ZIP metadata, usages
│   ├── coverage.json               Per-target and global block-accounting and opcode coverage
│   ├── source.json                 Source archive provenance (filename, SHA-256, size, Drive URL)
│   └── verification-report.json    Machine-readable round-trip verification results
├── assets/
│   ├── costumes/                   Original costume/backdrop files (SVG/PNG/etc.), content-deduplicated
│   ├── sounds/                     Original sound files (WAV/MP3/etc.), content-deduplicated
│   ├── shared/                     Assets referenced as both a costume and a sound (if any)
│   └── other/                      ZIP assets not referenced in costume/sound tables (if any)
├── tests/                          Automated unittest checks for coverage, manifests, and round-trip
├── verification/                   Recorded Scratch VM engine-load test results and notes
└── tools/
    ├── decompile_sb3.py            Regenerates this entire tree from any .sb3 (stdlib only)
    ├── build_sb3.py                Rebuilds a runnable .sb3 from project/ + assets/ and verifies it
    ├── fetch_original.py           Downloads the source .sb3 from Drive and restores the full tree
    ├── verify_with_scratch_vm.js   Loads original + rebuilt .sb3 in scratch-vm and compares runtime state
    └── push_full_tree.py           Uploads the complete tree (including binary assets) from your machine
```

**Asset storage note:** The source ZIP has **596** non-JSON members. Identical byte payloads are stored once on disk (**596** unique files; **0** duplicate copies saved). `project/manifest.json` maps every original ZIP member name back to its file so `tools/build_sb3.py` reproduces every archive member.

## All-target index

Total block IDs: **8406** · Accounted: **8406** · Unaccounted: **0** · Top-level-flagged blocks: **510** · Written script/stack files: **510**

| # | Target | Type | Blocks | Scripts written | Custom blocks | Vars | Lists | Costumes | Sounds | Folder |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | Stage | Stage | 60 | 17 | 2 | 24 | 5 | 5 | 0 | [src/00-Stage](src/00-Stage/README.md) ([scripts](src/00-Stage/scripts.md)) |
| 1 | Orange (Oren) | Sprite | 243 | 21 | 10 | 3 | 0 | 12 | 4 | [src/01-Orange_Oren](src/01-Orange_Oren/README.md) ([scripts](src/01-Orange_Oren/scripts.md)) |
| 2 | Red (Raddy) | Sprite | 219 | 18 | 9 | 9 | 0 | 11 | 4 | [src/02-Red_Raddy](src/02-Red_Raddy/README.md) ([scripts](src/02-Red_Raddy/scripts.md)) |
| 3 | Silver (Clukr) | Sprite | 207 | 17 | 8 | 6 | 0 | 13 | 4 | [src/03-Silver_Clukr](src/03-Silver_Clukr/README.md) ([scripts](src/03-Silver_Clukr/scripts.md)) |
| 4 | Fun Bot | Sprite | 317 | 18 | 8 | 6 | 0 | 18 | 4 | [src/04-Fun_Bot](src/04-Fun_Bot/README.md) ([scripts](src/04-Fun_Bot/scripts.md)) |
| 5 | Green (Vineria) | Sprite | 210 | 21 | 8 | 6 | 0 | 14 | 4 | [src/05-Green_Vineria](src/05-Green_Vineria/README.md) ([scripts](src/05-Green_Vineria/scripts.md)) |
| 6 | Gray (Gray) | Sprite | 245 | 16 | 7 | 3 | 0 | 21 | 4 | [src/06-Gray_Gray](src/06-Gray_Gray/README.md) ([scripts](src/06-Gray_Gray/scripts.md)) |
| 7 | Brown (brud) | Sprite | 239 | 17 | 8 | 6 | 0 | 19 | 4 | [src/07-Brown_brud](src/07-Brown_brud/README.md) ([scripts](src/07-Brown_brud/scripts.md)) |
| 8 | Gold (Garnold) | Sprite | 213 | 17 | 8 | 6 | 0 | 15 | 4 | [src/08-Gold_Garnold](src/08-Gold_Garnold/README.md) ([scripts](src/08-Gold_Garnold/scripts.md)) |
| 9 | Lime (OWAKCX) | Sprite | 230 | 17 | 7 | 3 | 0 | 22 | 4 | [src/09-Lime_OWAKCX](src/09-Lime_OWAKCX/README.md) ([scripts](src/09-Lime_OWAKCX/scripts.md)) |
| 10 | Sky blue (Sky) | Sprite | 248 | 16 | 7 | 21 | 0 | 17 | 4 | [src/10-Sky_blue_Sky](src/10-Sky_blue_Sky/README.md) ([scripts](src/10-Sky_blue_Sky/scripts.md)) |
| 11 | Mr. Sun | Sprite | 225 | 17 | 8 | 3 | 0 | 14 | 4 | [src/11-Mr._Sun](src/11-Mr._Sun/README.md) ([scripts](src/11-Mr._Sun/scripts.md)) |
| 12 | Purple (Durple) | Sprite | 312 | 17 | 7 | 16 | 0 | 29 | 6 | [src/12-Purple_Durple](src/12-Purple_Durple/README.md) ([scripts](src/12-Purple_Durple/scripts.md)) |
| 13 | Mr. Tree | Sprite | 194 | 16 | 7 | 3 | 0 | 10 | 4 | [src/13-Mr._Tree](src/13-Mr._Tree/README.md) ([scripts](src/13-Mr._Tree/scripts.md)) |
| 14 | Yellow (Simon) | Sprite | 260 | 16 | 7 | 3 | 0 | 11 | 6 | [src/14-Yellow_Simon](src/14-Yellow_Simon/README.md) ([scripts](src/14-Yellow_Simon/scripts.md)) |
| 15 | Tan (Tunner) | Sprite | 269 | 17 | 8 | 3 | 0 | 25 | 4 | [src/15-Tan_Tunner](src/15-Tan_Tunner/README.md) ([scripts](src/15-Tan_Tunner/scripts.md)) |
| 16 | Mr. Fun Computer | Sprite | 260 | 15 | 6 | 3 | 0 | 36 | 4 | [src/16-Mr._Fun_Computer](src/16-Mr._Fun_Computer/README.md) ([scripts](src/16-Mr._Fun_Computer/scripts.md)) |
| 17 | White (Wenda) | Sprite | 362 | 19 | 10 | 22 | 0 | 25 | 5 | [src/17-White_Wenda](src/17-White_Wenda/README.md) ([scripts](src/17-White_Wenda/scripts.md)) |
| 18 | Pink (Pinki) | Sprite | 240 | 18 | 9 | 3 | 0 | 19 | 4 | [src/18-Pink_Pinki](src/18-Pink_Pinki/README.md) ([scripts](src/18-Pink_Pinki/scripts.md)) |
| 19 | Blue (Jevin) | Sprite | 232 | 18 | 8 | 9 | 0 | 16 | 6 | [src/19-Blue_Jevin](src/19-Blue_Jevin/README.md) ([scripts](src/19-Blue_Jevin/scripts.md)) |
| 20 | Black? | Sprite | 134 | 13 | 5 | 3 | 0 | 1 | 2 | [src/20-Black](src/20-Black/README.md) ([scripts](src/20-Black/scripts.md)) |
| 21 | Assets | Sprite | 0 | 0 | 0 | 0 | 0 | 5 | 0 | [src/21-Assets](src/21-Assets/README.md) ([scripts](src/21-Assets/scripts.md)) |
| 22 | Icons | Sprite | 301 | 11 | 3 | 2 | 0 | 63 | 0 | [src/22-Icons](src/22-Icons/README.md) ([scripts](src/22-Icons/scripts.md)) |
| 23 | Preview | Sprite | 10 | 2 | 0 | 0 | 0 | 3 | 1 | [src/23-Preview](src/23-Preview/README.md) ([scripts](src/23-Preview/scripts.md)) |
| 24 | Bars | Sprite | 57 | 2 | 0 | 0 | 0 | 3 | 1 | [src/24-Bars](src/24-Bars/README.md) ([scripts](src/24-Bars/scripts.md)) |
| 25 | Close button | Sprite | 24 | 4 | 0 | 0 | 0 | 1 | 1 | [src/25-Close_button](src/25-Close_button/README.md) ([scripts](src/25-Close_button/scripts.md)) |
| 26 | More button | Sprite | 26 | 4 | 0 | 1 | 0 | 1 | 1 | [src/26-More_button](src/26-More_button/README.md) ([scripts](src/26-More_button/scripts.md)) |
| 27 | Reset button | Sprite | 81 | 11 | 1 | 0 | 0 | 16 | 1 | [src/27-Reset_button](src/27-Reset_button/README.md) ([scripts](src/27-Reset_button/scripts.md)) |
| 28 | Settings | Sprite | 18 | 3 | 0 | 0 | 0 | 2 | 1 | [src/28-Settings](src/28-Settings/README.md) ([scripts](src/28-Settings/scripts.md)) |
| 29 | Dark mode | Sprite | 36 | 6 | 0 | 0 | 0 | 3 | 1 | [src/29-Dark_mode](src/29-Dark_mode/README.md) ([scripts](src/29-Dark_mode/scripts.md)) |
| 30 | Accent color | Sprite | 37 | 5 | 0 | 0 | 0 | 7 | 1 | [src/30-Accent_color](src/30-Accent_color/README.md) ([scripts](src/30-Accent_color/scripts.md)) |
| 31 | Polo 1 | Sprite | 329 | 8 | 3 | 3 | 0 | 15 | 0 | [src/31-Polo_1](src/31-Polo_1/README.md) ([scripts](src/31-Polo_1/scripts.md)) |
| 32 | Polo 2 | Sprite | 332 | 9 | 3 | 3 | 0 | 15 | 0 | [src/32-Polo_2](src/32-Polo_2/README.md) ([scripts](src/32-Polo_2/scripts.md)) |
| 33 | Polo 3 | Sprite | 332 | 9 | 3 | 3 | 0 | 15 | 0 | [src/33-Polo_3](src/33-Polo_3/README.md) ([scripts](src/33-Polo_3/scripts.md)) |
| 34 | Polo 4 | Sprite | 332 | 9 | 3 | 3 | 0 | 15 | 0 | [src/34-Polo_4](src/34-Polo_4/README.md) ([scripts](src/34-Polo_4/scripts.md)) |
| 35 | Polo 5 | Sprite | 332 | 9 | 3 | 3 | 0 | 15 | 0 | [src/35-Polo_5](src/35-Polo_5/README.md) ([scripts](src/35-Polo_5/scripts.md)) |
| 36 | Polo 6 | Sprite | 332 | 9 | 3 | 3 | 0 | 15 | 0 | [src/36-Polo_6](src/36-Polo_6/README.md) ([scripts](src/36-Polo_6/scripts.md)) |
| 37 | Polo 7 | Sprite | 332 | 9 | 3 | 3 | 0 | 15 | 0 | [src/37-Polo_7](src/37-Polo_7/README.md) ([scripts](src/37-Polo_7/scripts.md)) |
| 38 | Mute Buttons | Sprite | 334 | 15 | 6 | 1 | 0 | 5 | 1 | [src/38-Mute_Buttons](src/38-Mute_Buttons/README.md) ([scripts](src/38-Mute_Buttons/scripts.md)) |
| 39 | loop controller | Sprite | 33 | 3 | 0 | 1 | 0 | 1 | 1 | [src/39-loop_controller](src/39-loop_controller/README.md) ([scripts](src/39-loop_controller/scripts.md)) |
| 40 | other controller | Sprite | 50 | 2 | 0 | 0 | 0 | 1 | 1 | [src/40-other_controller](src/40-other_controller/README.md) ([scripts](src/40-other_controller/scripts.md)) |
| 41 | dark | Sprite | 8 | 2 | 0 | 0 | 0 | 1 | 1 | [src/41-dark](src/41-dark/README.md) ([scripts](src/41-dark/scripts.md)) |
| 42 | Gallery | Sprite | 25 | 3 | 0 | 0 | 0 | 22 | 1 | [src/42-Gallery](src/42-Gallery/README.md) ([scripts](src/42-Gallery/scripts.md)) |
| 43 | remove from gallery | Sprite | 0 | 0 | 0 | 0 | 0 | 1 | 1 | [src/43-remove_from_gallery](src/43-remove_from_gallery/README.md) ([scripts](src/43-remove_from_gallery/scripts.md)) |
| 44 | gallery button | Sprite | 26 | 4 | 0 | 1 | 0 | 1 | 1 | [src/44-gallery_button](src/44-gallery_button/README.md) ([scripts](src/44-gallery_button/scripts.md)) |
| 45 | gallery screen + button | Sprite | 100 | 10 | 2 | 2 | 0 | 4 | 1 | [src/45-gallery_screen_button](src/45-gallery_screen_button/README.md) ([scripts](src/45-gallery_screen_button/scripts.md)) |
