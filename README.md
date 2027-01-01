// The image screenshot is the title.
<img width="1248" height="144" alt="Screenshot 2027-01-01 6 11 19 PM (1)" src="https://github.com/user-attachments/assets/012f94b5-6580-4afa-8325-2ffb99adf240" />

Readable, organized decompilation and complete unpacked source tree of the original Sprunki by NyankoBfLol

> **Repository status:** Created **private**. Please read **[NOTICE.md](NOTICE.md)** before making it public — Sprunki and Incredibox assets remain under their respective creators' copyrights, and public mirrors of Sprunki have historically faced takedowns.

## At a glance

| Metric | Value |
|---|---:|
| Targets | **46** (1 Stage + 45 sprites) |
| Scratch blocks (block IDs) | **8,406** |
| Block IDs accounted for in decompiled tree | **8,406 / 8,406** (0 unaccounted) |
| `topLevel` scripts/stacks in original | **510** |
| `.scr` script/stack files written | **510** (includes loose/detached stacks recovered for completeness) |
| Custom block definitions / call sites | **190** definitions / **938** calls |
| Distinct opcodes used | **82** (vanilla Scratch 3; `extensions = []`) |
| Unknown / unhandled opcodes hit | **0** |
| Non-shadow blocks rendered in `.scr` code | **7203 / 7203** |
| Original ZIP asset members / unique files on disk | **596** ZIP members / **596** unique files (0 identical duplicates deduplicated) |
| Original Scratch comments preserved | **54** |
| Round-trip `.sb3` verification | **PASS** (`project.json` deep-equal; **596/596** assets byte-identical) |

Original archive SHA-256: `58d973bd7ecc38ae6bd13aad08da57ce3ec096da623179a39112156d244af840` (50,303,613 bytes).

## Start reading here

1. **[`src/00-Stage/scripts.md`](src/00-Stage/scripts.md)** — **Stage scripts on one page** (global state, tempo/delay, phase switching, reset, settings, gallery control).
2. **[`SOURCE_TREE.md`](SOURCE_TREE.md)** — annotated directory layout and links to **all 46 target folders**.
3. **[`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md)** — data-derived overview of how the game is wired: broadcasts, BPM/`Delay`, `Phase 2` horror transition, performers vs. Polo slots, and original author notes.
4. **[`docs/BROADCASTS.md`](docs/BROADCASTS.md)** — every broadcast message with clickable links to each sender line and receiver script.
5. **[`docs/SYNTAX.md`](docs/SYNTAX.md)** — how to read `.scr` notation (5-minute reference).
6. **[`docs/VERIFICATION.md`](docs/VERIFICATION.md)** — proof that the round-trip `.sb3` and block accounting are lossless.

Each target folder under `src/` contains:
- **`scripts/*.scr`** — clean, indented scripts (one per top-level stack) with original Scratch author notes as `# Scratch note:` comments.
- **`scripts.md`** — all of that target's scripts on one GitHub page.
- **`README.md`** — properties, variables (with exact IDs and disambiguated labels), lists, custom blocks, script index, costumes, sounds, and original comments.
- **`target.json`** — the original target's exact metadata/variables/lists/costumes/sounds/comments (only the bulky `blocks` map omitted here because it is preserved in full in `project/project.json`).
- **`block-map.json`** — maps every emitted line back to its exact Scratch block IDs.

## Decompiler notation cheat sheet

```text
when I receive "Loop 1"                          # hat
    if (`MuteEnable` = 0) then:                # `name` = variable
        switch costume to ("idle")               # "..." = string / costume / sound name
        start sound ("1")                        # start sound = non-blocking sound_play
        repeat (4) times:
            play loop (arg(loop))                # custom block call; arg(x) = procedure parameter

define play loop (loop)  # warp: run without screen refresh
    ...
```

Full rules (lists `@Name`, `item(@List, i)`, `touching?(...)`, variable `[id:…]` suffixes for duplicate names, warp behavior, and shadow fallbacks) are in **[`docs/SYNTAX.md`](docs/SYNTAX.md)**.

## Rebuild a runnable `.sb3`

Requires **Python 3.9+ only** (no pip packages needed).

```bash
python3 tools/build_sb3.py --root . --output build/sprunki-rebuilt.sb3
```

Then open `build/sprunki-rebuilt.sb3` in **TurboWarp** (`turbowarp.org`) or a **Scratch 3** editor that supports importing `.sb3` files. All original scripts, costumes, sounds, monitors, variables, and lists come from `project/project.json` and `assets/`.

To rebuild **and** verify byte-for-byte against a local copy of the original `.sb3`:

```bash
python3 tools/build_sb3.py --root . --output build/sprunki-rebuilt.sb3   --original "Incredibox - Sprunki.sb3" --verify
```

## Re-decompile from the original `.sb3` (or restore missing binary assets)

If you downloaded this repository as a partial git checkout without binary media, or just want to regenerate everything from scratch:

```bash
# Uses the source Google Drive link and verifies SHA-256:
python3 tools/fetch_original.py

# Or run the decompiler directly on a local .sb3:
python3 tools/decompile_sb3.py "Incredibox - Sprunki.sb3" --out .
```

Regeneration is **deterministic** — running it twice produces byte-identical text files.

## Upload the complete tree (with all binary assets) to GitHub

If your git clone currently has the code/docs/tools but not the binary media (or if you want a local commit containing everything):

```bash
python3 tools/push_full_tree.py
```

That script downloads the original `.sb3` (if needed), regenerates/verifies the complete tree, commits `src/`, `docs/`, `project/`, and `assets/`, and pushes using **your own local git credentials** (so no extra OAuth scopes on an MCP token are needed).

## Why `.sb3` "decompilation" looks like this

An `.sb3` is a ZIP archive containing a serialized Scratch VM block graph (`project.json`) plus hash-named media files. It is not native machine code — its "source" is the block graph itself. This project turns that graph into:

- idiomatic, indented control-flow text with resolved variable/argument/broadcast names,
- separated sprite-by-sprite directories and indexes,
- preserved author comments and exact asset links, and
- the **untouched canonical `project.json` + original assets**, so you never have to choose between readability and a working `.sb3`.

Original BPM note left by the project's author on the Stage: *"The default BPM is 120."*
