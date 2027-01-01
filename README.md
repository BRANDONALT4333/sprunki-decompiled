# Sprunki: Decompiled

![Sprunki: Decompiled](https://github.com/user-attachments/assets/012f94b5-6580-4afa-8325-2ffb99adf240)

A readable, decompiled source tree, unpacked assets, and verification tools for **Incredibox Sprunki.**

# NOTICE
This .MD file from below this sentence was written with Kimi K3.2 Flash, take with a grain of salt, report issues to EclipseGMD on Discord: ``eclipsegmdwastaken``

This repository takes the `.sb3` block graph apart sprite by sprite and turns it into indented, human-readable `.scr` scripts — while also keeping the **exact original `project.json` and asset bytes** so you can rebuild a working `.sb3` at any time.

&gt; **Unofficial fan/decompilation project.** Sprunki was created by **NyankoBfLol** (also known as **NyankoBfLmao**). **Incredibox** belongs to **So Far So Good**. This repository is not affiliated with, endorsed by, or published by either creator, Scratch, or TurboWarp. Please read **[`NOTICE.md`](NOTICE.md)** for attribution, provenance, and copyright details.

&gt; **Content note:** Sprunki's Phase 2 ("horror") mode contains stylized cartoon gore and body-horror imagery, and plays loud music loops. Headphones recommended.

---

## Start here — where do you want to go?

| I want to… | Go to… |
|---|---|
| **Play the game** without installing anything to build | [Play a `.sb3` in TurboWarp or Scratch](#play-a-sb3-in-turbowarp-or-scratch) |
| **Read the code on GitHub** like normal source files | [Read the decompiled code](#read-the-decompiled-code-on-github) · [`src/00-Stage/scripts.md`](src/00-Stage/scripts.md) · [`SOURCE_TREE.md`](SOURCE_TREE.md) |
| **Understand how the whole project fits together** | [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) (game flow, broadcasts, Phase 2, timing) |
| **Trace a message, variable, or custom block** | [`docs/BROADCASTS.md`](docs/BROADCASTS.md) · [`docs/VARIABLES_AND_LISTS.md`](docs/VARIABLES_AND_LISTS.md) · [`docs/CUSTOM_BLOCKS.md`](docs/CUSTOM_BLOCKS.md) |
| **Learn what `.scr` notation means** | [`docs/SYNTAX.md`](docs/SYNTAX.md) (5-minute reference) |
| **Build a runnable `.sb3` from this repo** | [Build a runnable `.sb3`](#build-a-runnable-sb3-from-this-repo) (Python 3.9+, zero pip packages) |
| **Decompile your own `.sb3` file** | [Decompile or restore any `.sb3`](#decompile-or-restore-any-sb3) |
| **Check that nothing was lost or changed** | [Verify the decompilation](#verify-the-decompilation) · [`docs/VERIFICATION.md`](docs/VERIFICATION.md) |

---

## At a glance

| Metric | Value |
|---|---:|
| Targets | **46** (1 Stage + 45 sprites) |
| Scratch block IDs in `project.json` | **8,406** |
| Block IDs accounted for in this tree | **8,406 / 8,406** (0 missing, 0 orphans) |
| Non-shadow blocks rendered as `.scr` text | **7,203 / 7,203** |
| Top-level scripts → `.scr` files | **510 → 510** |
| Custom block definitions / call sites | **190** definitions / **938** calls |
| Scratch opcodes used | **82** — all vanilla Scratch 3 (`extensions = []`), **0** unknown |
| Original author comments preserved | **54** (inline as `# Scratch note:`) |
| Original media members in the `.sb3` | **596** — **596 / 596** byte-identical on rebuild |
| Round-trip `.sb3` verification | **PASS** (`project.json` deep-equal, every asset SHA-256 matches) |

Source archive: `Incredibox - Sprunki.sb3` · 50,303,613 bytes · SHA-256 `58d973bd7ecc38ae6bd13aad08da57ce3ec096da623179a39112156d244af840`

---

## Play a `.sb3` in TurboWarp or Scratch

You don't need to run any scripts to play it — a `.sb3` is already a runnable Scratch 3 project.

1. Get a `.sb3` file:
   - Check this repository's **[Releases](https://github.com/BRANDONALT4333/sprunki-decompiled/releases)** page for a packaged `.sb3` if one has been attached, **or**
   - Build one yourself from this repo in one command (see [below](#build-a-runnable-sb3-from-this-repo)), **or**
   - Download the source archive linked in [`project/source.json`](project/source.json) / [`NOTICE.md`](NOTICE.md).
2. Open **TurboWarp Editor** ([turbowarp.org/editor](https://turbowarp.org/editor)) — recommended — or a Scratch 3 editor.
3. Go to **File → Load from your computer** and select the `.sb3` file.
4. Click the **green flag**. To reach horror mode, find and click the character/item that sends `Phase 2` (traceable in [`docs/BROADCASTS.md`](docs/BROADCASTS.md)).

&gt; **Why TurboWarp?** This is a 50 MB project with hundreds of concurrent scripts and uncompressed audio. TurboWarp runs Scratch 3 projects much faster and with fewer audio dropouts than the standard Scratch website.

---

## Read the decompiled code on GitHub

An `.sb3` is not compiled machine code — it is a **ZIP archive** containing `project.json` (a graph of 8,406 serialized Scratch blocks) plus hash-named SVG/PNG/WAV files. Reading raw `project.json` by hand is painful, so this repo gives you **two views of the exact same project**:

1. **Human-readable view (`src/`)** — indented `.scr` files with real variable, list, sound, costume, and custom block names.
2. **Exact canonical view (`project/` + `assets/`)** — the untouched `project.json` and byte-for-byte original media used to rebuild `.sb3` archives.

### Recommended reading order

1. **[`src/00-Stage/scripts.md`](src/00-Stage/scripts.md)** — all Stage scripts on one page. Best first stop: green-flag startup, tempo (`Set Delay`), `Phase 2` switching, reset, and settings.
2. **[`SOURCE_TREE.md`](SOURCE_TREE.md)** — annotated folder map plus clickable links to **every one of the 46 target folders**.
3. **[`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)** — how the game actually works: broadcast-driven design, Stage globals vs. sprite-local state, the 7 Polo slots vs. performer sprites, and the Phase 2 transition.
4. **[`docs/BROADCASTS.md`](docs/BROADCASTS.md)** — every broadcast message with clickable links to where it's sent and every script that receives it. This is the fastest way to trace "when I click X, what runs?"
5. **[`src/01-Orange_Oren/scripts.md`](src/01-Orange_Oren/scripts.md)** — a typical performer (Oren) to see loop playback, costumes, mute handling, and custom blocks in action.

### What each target folder contains

Every folder under `src/&lt;NN&gt;-&lt;TargetName&gt;/` (for example `src/00-Stage/` or `src/01-Orange_Oren/`) has:

- **`scripts.md`** — every script for that sprite on **one GitHub-friendly page** (best for browsing on GitHub).
- **`scripts/*.scr`** — one clean, indented file per top-level script/stack (best for search, diffs, and line links).
- **`README.md`** — the sprite's variables, lists, custom blocks, costumes, sounds, comments, and a script index.
- **`target.json`** — the original target's exact Scratch metadata (only the bulky `blocks` map omitted here, since it lives in full in `project/project.json`).
- **`block-map.json`** — maps line numbers back to exact Scratch block IDs, so any `.scr` line can be traced to its source blocks.

### How to read `.scr` files

Real example from [`src/00-Stage/scripts/002_when_I_receive_Phase_2.scr`](src/00-Stage/scripts/002_when_I_receive_Phase_2.scr):

```text
when I receive "Phase 2"
switch backdrop to ("backdropevil")
Set Delay (140)
```

Notation rules at a glance:

- **`` `Name` ``** (backticks) = variable reference · **`@Name`** = list reference (lists with spaces use `@("List Name")`).
- **`"..."`** = string, sound, costume, backdrop, or broadcast name.
- **`arg(name)`** = parameter of a custom block.
- **`start sound (...)`** = non-blocking sound start · **`play sound (...) until done`** = blocks until finished.
- **`# Scratch note: ...`** = an **original comment written by the project's author/modder**, preserved verbatim next to the blocks it was attached to.
- **`# ...`** headers at the top of each `.scr` file give the target name, script entry trigger, root block ID, workspace position, and block count.
- **`[id:…]`** after a variable/list name only appears when two variables share the same name — it keeps them unambiguous.

Full grammar and edge cases: **[`docs/SYNTAX.md`](docs/SYNTAX.md)**.

---

## Repository layout

```text
sprunki-decompiled/
├── README.md                       This guide
├── NOTICE.md                       Attribution, provenance, copyright, and release notice
├── SOURCE_TREE.md                  Annotated directory layout + links to all 46 targets
├── docs/                           Architecture, broadcasts, variables/lists, custom blocks, syntax, verification
├── src/                            46 target folders (00-Stage, then each sprite in project order)
│   └── &lt;NN&gt;-&lt;TargetName&gt;/
│       ├── README.md               Sprite overview, variables, lists, costumes, sounds, script index
│       ├── scripts.md              All decompiled scripts for this target on one page
│       ├── scripts/*.scr           One readable file per top-level script/stack
│       ├── target.json             Original target metadata (everything except `blocks`)
│       └── block-map.json          Line number → Scratch block ID provenance
├── project/
│   ├── project.json                Complete, canonical Scratch 3 project JSON (deep-equal to original)
│   ├── manifest.json               Every original .sb3 asset name → repo path, SHA-256, size, usages
│   ├── coverage.json               Per-target and global block accounting and opcode coverage
│   ├── source.json                 Source archive provenance (filename, size, SHA-256, source link)
│   └── verification-report.json    Machine-readable round-trip verification results
├── assets/
│   ├── costumes/                   Original costume and backdrop files (SVG/PNG, etc.)
│   ├── sounds/                     Original sound loops and sound effects (WAV, etc.)
│   └── shared/                     Any media used as both a costume and a sound
├── tests/                          Automated Python unittest suite (stdlib only)
├── verification/                   Recorded official Scratch VM load-test results
└── tools/                          Decompiler, .sb3 builder, fetcher, and VM verification scripts
```

---

## Build a runnable `.sb3` from this repo

Requires **Python 3.9 or newer**. No `pip install`, no Node, and no third-party packages are needed.

From the repository root:

```bash
python3 tools/build_sb3.py --root . --output build/sprunki-rebuilt.sb3
```

That produces **`build/sprunki-rebuilt.sb3`**. Open it in TurboWarp or Scratch 3 via **File → Load from your computer**.

### Build *and* prove it matches the original `.sb3`

If you also have a local copy of the original `.sb3`, this rebuilds the project and checks that `project.json` is deeply equal and every one of the 596 media files is byte-identical:

```bash
python3 tools/build_sb3.py \
  --root . \
  --output build/sprunki-rebuilt.sb3 \
  --original "Incredibox - Sprunki.sb3" \
  --verify
```

&gt; **Note on `.gitignore`:** `build/` and `*.sb3` outputs are git-ignored by default so you don't accidentally commit 50 MB build artifacts on top of the tracked source tree.

---

## Decompile or restore any `.sb3`

### Restore missing assets or regenerate this whole tree

If you did a partial clone, only grabbed the code/docs, or just want a fresh deterministic rebuild of the tree:

```bash
# Download the original source .sb3 from Google Drive, verify its SHA-256,
# and regenerate src/, docs/, project/, and assets/:
python3 tools/fetch_original.py

# Or use a local .sb3 you already have on disk (no download):
python3 tools/fetch_original.py --input "/path/to/Incredibox - Sprunki.sb3"
```

Regeneration is **deterministic** — running it twice on the same input produces byte-identical text files. Regeneration only replaces generated folders (`src/`, `project/`, `assets/`, `docs/`) and never touches `.git/` or `tools/`.

### Decompile a different `.sb3` into its own folder

The decompiler works on other vanilla Scratch 3 `.sb3` files too:

```bash
python3 tools/decompile_sb3.py "/path/to/MyProject.sb3" --out decompiled/MyProject
```

Open `decompiled/MyProject/README.md` and `decompiled/MyProject/SOURCE_TREE.md` to browse the result.

---

## Verify the decompilation

All checks are optional for browsing, but everything is included so you don't have to take the "lossless" claim on faith.

### 1. Run the Python unit tests

```bash
python3 -m unittest discover -s tests -v
```

These check target counts, block coverage (`0` unaccounted blocks), asset manifest SHA-256 hashes, `.scr` and `target.json` consistency, and a `.sb3` build smoke test. If the original `.sb3` is available alongside the repo, the full round-trip test runs too (otherwise it skips cleanly).

### 2. Run the official Scratch VM engine check (Node.js)

Loads both the original and rebuilt `.sb3` in the official `scratch-vm` engine and compares runtime state (targets, variables, lists, costumes, sounds, broadcasts, monitors) and block IDs:

```bash
npm install scratch-vm
node tools/verify_with_scratch_vm.js "Incredibox - Sprunki.sb3" build/sprunki-rebuilt.sb3 verification
```

It writes `verification/scratch-vm-load-test.json` and exits with code `0` only if both load and match. A previously recorded passing report is already in [`verification/scratch-vm-load-test.json`](verification/scratch-vm-load-test.json), and the full methodology is in [`docs/VERIFICATION.md`](docs/VERIFICATION.md).

---

## Interesting things to find in the code

- **Tempo is set by a custom block named `Set Delay`.** Its body does BPM-to-seconds math — see [`src/00-Stage/scripts/004_define_Set_Delay_arg.scr`](src/00-Stage/scripts/004_define_Set_Delay_arg.scr):

  ```text
  define Set Delay (DELAY)  # warp: run without screen refresh
      set `Delay` to (floor((((60 / arg(DELAY)) * 16) * 20)) / 20)
  ```

  On green flag this build calls **`Set Delay (200)`** ([`001_when_green_flag_clicked.scr`](src/00-Stage/scripts/001_when_green_flag_clicked.scr)), and on `Phase 2` it calls **`Set Delay (140)`** ([`002_when_I_receive_Phase_2.scr`](src/00-Stage/scripts/002_when_I_receive_Phase_2.scr)) — even though a leftover author note right above it still says *"The default BPM is 120."* The value was changed; the comment wasn't.

- **Phase 2 is coordinated entirely by broadcasts.** `Phase 2` has a single sender (in `Black?`) and **32 receiving scripts across 32 targets** — switching backdrops (`backdropevil`), swapping costumes, recoloring the UI, and changing sprite behavior at once. Trace them in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and [`docs/BROADCASTS.md`](docs/BROADCASTS.md).
- **Performers and Polos are separate sprites.** Performer sprites (Oren, Raddy, Clukr, …) hold the music loops and animation logic, while `Polo 1` through `Polo 7` are the seven stage slots, coordinated through Stage lists like `Characters`, `Polos`, and `Enabled List`. See [`docs/VARIABLES_AND_LISTS.md`](docs/VARIABLES_AND_LISTS.md).
- **`warp` ("run without screen refresh") is used heavily.** Many of the 190 custom blocks run atomically in a single frame for setup and reset logic — flagged on `define` lines in `.scr`.
- **Small quirks of the original file were kept intact.** For example, 3 Gallery costume files have a `.jpg` extension but contain PNG bytes, and 9 legacy monitors refer to sprites no longer in the project. Nothing was "cleaned up" in a way that changes behavior.

---

## Credits, provenance, and legal notice

Please read **[`NOTICE.md`](NOTICE.md)** in full — it is part of this repository on purpose.

- **Sprunki** was created by **NyankoBfLol** (also known online as **NyankoBfLmao** / **NyankoBfLol22**):
  - Scratch profile: &lt;https://scratch.mit.edu/users/NyankoBfLol22/&gt;
  - itch.io page: &lt;https://nyankobflol.itch.io/&gt;
  - Sprunki first released on Scratch in **August 2024** and was later removed from Scratch, after which it circulated widely through reposts, ports, and mirrors.
- **Incredibox** — the base game concept, music-mixing format, and original "Polo" character design lineage — belongs to **So Far So Good**.
- **This specific file:** `Incredibox - Sprunki.sb3` (50,303,613 bytes, SHA-256 `58d973bd7ecc38ae6bd13aad08da57ce3ec096da623179a39112156d244af840`), with ZIP member timestamps of `2024-09-07 01:20`. Its embedded notes address people modifying sprites and adding loops. The exact upstream lineage of this particular `.sb3` (official upload, repost, remix, or modding base) **has not been independently authenticated**, so this repo does not claim it is an "official" release from the creator.

- **EclipseGMD:** — Original decompiler.

- **Kimi K3.2 Flash:** — Created the .MD, GitHub pusher.

### Licensing

**No open-source license is applied to the game content.** Decompiling a file does not relicense its code, music loops, or artwork, and a permissive license for someone else's game assets cannot be granted here. That is why there is intentionally **no `LICENSE` file** covering the game:

- All Sprunki code, character designs, and audio loops remain the property of their respective rights holders.
- Incredibox-derived elements remain the property of So Far So Good.
- Public mirrors of Sprunki and Incredibox mods have historically faced takedowns; mirroring, redistributing, or re-uploading this material is at your own risk.

The standalone scripts in `tools/` (decompiler, builder, fetcher, verification scripts) may be reused freely to inspect and rebuild Scratch projects. That permission applies **only to those tools**, never to the game code, music, or artwork they process.
