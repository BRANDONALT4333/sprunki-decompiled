# Sprunki: Decompiled

Readable decompilation, source tree, and unpacking tools for **`Incredibox - Sprunki.sb3`** (Scratch 3 project, 50,303,613 bytes, SHA-256 `58d973bd7ecc38ae6bd13aad08da57ce3ec096da623179a39112156d244af840`).

> **Repository visibility:** Created **private**, as requested. Please read **[`NOTICE.md`](NOTICE.md)** before making it public.

## Current state of this GitHub repository

This initial commit contains:
- **Complete `tools/`** — the decompiler, `.sb3` builder/verifier, Google Drive fetcher, Scratch VM load tester, and full-tree GitHub uploader.
- **Complete `src/00-Stage/`** — every decompiled Stage script (17 `.scr` files plus `scripts.md`, `README.md`, `target.json`, `block-map.json`). Stage holds the global variables/lists and master broadcasts.
- **All 21 decompiled scripts for Oren (`src/01-Orange_Oren/scripts/`)** as a complete character example.
- **`docs/SYNTAX.md` and `docs/VERIFICATION.md`**, **`NOTICE.md`**, and **`tests/test_roundtrip.py`**.

The **complete 46-target source tree (`src/` for all 45 sprites), cross-reference docs, and all 596 binary media files (~50 MB of WAV/SVG/PNG) are already decompiled and verified locally**, but GitHub's OAuth token connected here cannot create Actions workflows (missing `workflow` scope) and its file API accepts text only. Two one-step ways to put **everything** on GitHub are below.

### Option A — Have me finish it automatically (no terminal)

Reconnect the **GitHub** plugin in Kimi with the **`workflow`** permission scope enabled, then reply **"finish the upload to sprunki-decompiled"**. I will push a GitHub Actions workflow that fetches the `.sb3` from your Drive link, unpacks all 596 media files and all 510 decompiled scripts, verifies them, and commits everything to this private repo.

### Option B — One command on your own machine (works right now)

Using git already logged into your GitHub account (for example in your Crostini Debian terminal):

```bash
git clone https://github.com/BRANDONALT4333/sprunki-decompiled.git
cd sprunki-decompiled
python3 tools/push_full_tree.py
```

`push_full_tree.py` automatically detects that this checkout is partial, downloads the `.sb3` from the Drive link, runs the decompiler, verifies coverage and asset SHA-256 hashes, expands `tools/decompile_sb3.py` to plain source, commits all `src/`, `docs/`, `project/`, and `assets/`, and pushes to `main` using your local git login.

Or, to generate everything **locally without pushing** and open the full tree in an editor:

```bash
python3 tools/fetch_original.py
```

## What the source is

An `.sb3` is a ZIP archive containing a Scratch 3 block graph (`project.json`) and hash-named media. This is not native machine code — its native source is Scratch blocks. The decompiler converts those block graphs into readable, indented `.scr` text while preserving the **untouched block graph** in `project/project.json` and original media bytes in `assets/` so you can always rebuild a runnable `.sb3`.

### Stats (verified)

- **46 targets** (1 Stage + 45 sprites), pure Scratch 3 (`extensions: []`)
- **8,406 block entries** in `project.json` — **8,406/8,406 accounted**, **0 unaccounted**
- **7,203/7,203 non-shadow blocks** (all scripts/statements/active reporters) rendered directly in `.scr` text
- **510 top-level scripts/stacks** -> **510 `.scr` files**, **190 custom block definitions**, **938 custom block calls**
- **82 distinct opcodes**, all mapped; **0 unknown/unhandled opcodes**; **0 warnings**
- **54 original Scratch comments** preserved inline as `# Scratch note:` comments
- **596 media payloads**: 514 SVGs, 9 PNG payloads (6 `.png` + 3 PNG bytes labeled `.jpg` in Gallery), 73 WAVs
- **Round-trip rebuild PASS**: rebuilt `project.json` deep-equal to original and **596/596 assets byte-identical**
- **Official `scratch-vm` load test PASS**: original and rebuilt produce identical runtime summaries (46 targets, all 8,406 JSON block IDs present, 45 monitor records loaded)

## Browse what's live now

### Stage (complete)

- [Stage overview, variables, lists, costumes, and script index](src/00-Stage/README.md)
- [All Stage scripts](src/00-Stage/scripts.md)
- Custom tempo helper: [`004_define_Set_Delay_arg.scr`](src/00-Stage/scripts/004_define_Set_Delay_arg.scr)
- Horror mode: [`002_when_I_receive_Phase_2.scr`](src/00-Stage/scripts/002_when_I_receive_Phase_2.scr)
- Restart: [`016_when_I_receive_Restart.scr`](src/00-Stage/scripts/016_when_I_receive_Restart.scr)
- Reset procedure: [`012_define_reset_characters.scr`](src/00-Stage/scripts/012_define_reset_characters.scr)
- Start: [`005_when_I_receive_start.scr`](src/00-Stage/scripts/005_when_I_receive_start.scr)

### Oren (`Orange (Oren)`) — all 21 scripts

- [`scripts/`](src/01-Orange_Oren/scripts/) folder (links below go straight to key scripts)
- Loop 1 receiver: [`009_when_I_receive_Loop_1.scr`](src/01-Orange_Oren/scripts/009_when_I_receive_Loop_1.scr)
- Loop dispatcher: [`006_define_play_loop_arg.scr`](src/01-Orange_Oren/scripts/006_define_play_loop_arg.scr)
- Mute/phase loop logic: [`008_define_loop_stuff_arg.scr`](src/01-Orange_Oren/scripts/008_define_loop_stuff_arg.scr)
- Phase 2 handler: [`017_when_I_receive_Phase_2.scr`](src/01-Orange_Oren/scripts/017_when_I_receive_Phase_2.scr)

### Sample decompiled code

```text
define loop stuff (loop)
    if (item(@Characters, 1) = 1) then:
        set `MuteEnable` to (1)
        if (`phase` = 2) then:
            play loop (arg(loop) + 2)
        else:
            play loop (arg(loop))
```

- `` `name` `` = variable (`[id:…]` suffix only when a target has duplicate names or local/global collisions)
- `@Name` = list; `arg(x)` = custom block parameter
- `# Scratch note: …` = original comment left in the Scratch project
- Full notation guide: **[`docs/SYNTAX.md`](docs/SYNTAX.md)** · Verification proof: **[`docs/VERIFICATION.md`](docs/VERIFICATION.md)**

## Tools and rebuilding

Requires Python 3.9+ (standard library only for decompiling, fetching, and rebuilding):

```bash
# Fetch the original .sb3 from Drive and generate/restore the full local source tree + verify:
python3 tools/fetch_original.py

# Build a runnable .sb3 from project/ + assets/ (after fetch_original.py or full push):
python3 tools/build_sb3.py --root . --output build/sprunki.sb3

# Run structural tests:
python3 -m unittest discover -s tests -v
```

Once built, open `build/sprunki.sb3` in **TurboWarp** (`turbowarp.org`) or a Scratch 3 editor via "Load from your computer".
