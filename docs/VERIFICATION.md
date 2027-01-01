# Verification and losslessness report

Generated automatically by `tools/decompile_sb3.py` and checked by `tools/build_sb3.py`. No original block or asset data is discarded in the decompiled `project/` + `assets/` tree.

## 1. Round-trip `.sb3` rebuild

`tools/build_sb3.py` rebuilt a fresh `.sb3` from `project/project.json` and `project/manifest.json` + `assets/`, then compared it against the original archive:

| Check | Result |
|---|---|
| Overall verification passed | **PASS** |
| `project.json` parsed JSON deep-equality (`original == rebuilt`) | **True** |
| Identical ZIP member name set | **True** |
| Identical ZIP member order | **True** |
| Asset members compared byte-for-byte | **596** |
| Byte-identical assets | **596 / 596** |
| Verified uncompressed asset bytes | **82,320,071** |
| Missing / extra / mismatching asset members | `0` / `0` / `0` |
| Rebuilt `.sb3` file size | `50,267,733` bytes |
| Rebuilt `.sb3` SHA-256 (deterministic packaging) | `e257c1f402a63fb9f52cd9a9b1ed9859f2b2d19c9d84cf39914173e1151dd2d9` |
| Original `.sb3` SHA-256 | `58d973bd7ecc38ae6bd13aad08da57ce3ec096da623179a39112156d244af840` |

The rebuilt ZIP's raw file hash differs from the original because `project.json` is re-serialized compactly and compression/headers are regenerated. **Parsed `project.json` is deep-equal and every asset byte is identical.** Formatting in `project/project.json` inside this repository is pretty-printed (indent 2) for human diffing; the builder writes compact JSON into the `.sb3` by default.

## 2. Scratch block decompiler coverage

| Metric | Count |
|---|---:|
| Total Scratch block entries across all targets | 8406 |
| Accounted block IDs in `src/` + block maps | 8406 |
| Rendered directly in decompiled code/reporters/menus | 8230 |
| Non-shadow blocks (real scripts/reporters, excluding `shadow: true` blocks) | 7203 |
| **Non-shadow blocks appearing in `.scr` code lines** | **7203 / 7203** (missing: 0) |
| Obscured fallback / prototype shadows (recorded in block maps, kept verbatim in project.json) | 176 |
| **Unaccounted block IDs** | **0** |
| Non-dictionary entries inside `blocks` objects | 0 |
| `topLevel: true` blocks in original | 510 |
| `.scr` script/stack files written (including recovered orphans) | 510 |
| Custom block definitions found | 190 |
| Distinct opcodes present | 82 |
| Opcodes outside the renderer's supported registry | [] |
| Unexpected/unhandled opcode encounters during rendering | [] |

Why some blocks are `shadow_and_fallback_blocks`: Scratch stores `[3, activeBlockId, fallbackShadowId]` inputs. When a reporter or inline value occupies the active slot, the fallback drop-down shadow is not evaluated at runtime. The decompiler accounts for its ID in `block-map.json` without printing dead drop-down placeholders, and preserves the full block in `project/project.json`.

## 3. Asset manifest checks

| Metric | Value |
|---|---|
| Non-JSON asset members in original ZIP | 596 |
| Unique physical files stored under `assets/` | 596 |
| Exact duplicate copies deduplicated on disk | 0 |
| Members whose MD5 matches their filename hash stem | 596 / 596 |
| Uncompressed asset payload bytes in ZIP | 82,320,071 |
| Unique uncompressed bytes stored in `assets/` | 82,320,071 |
| Costume/sound `md5ext` references missing from ZIP | 0 |
| ZIP assets not referenced by any costume/sound table | 0 |
| Valid SVG XML files | 514 |
| Valid PNG signature + IEND trailer files (.png) | 6 |
| Valid WAV RIFF/WAVE files | 73 |
| PNG image bytes stored with a `.jpg` extension / `dataFormat` | 3 |
| True JPEG SOI/EOI image files | 0 |
| Media signature/XML errors | **0** |

### Quirks found in the original `.sb3` (preserved faithfully, not fixed)

1. **Mislabeled image extensions:** 3 `.jpg` members have PNG magic bytes and valid `IEND` trailers. They are Gallery meme costumes whose metadata says `dataFormat: "jpg"` while the uploaded bytes are PNG. Browsers sniff image content so they still display in Scratch/TurboWarp. Their bytes and names are kept **byte-identical**.

2. **Legacy monitor entries for removed sprites:** `project.json` declares 45 monitor records, all loaded into Scratch VM's `runtime._monitorState`. **9** monitor record(s) reference sprite names that no longer exist in `targets` (`Beat 1`, `Beat 2`, `Character Switchy Off Things`, `Effect 3`, `Sprite2`) — leftovers from earlier development. Scratch VM logs warnings for those sprite-specific monitors on **both** the original and rebuilt archives — identical behavior.

## 4. Engine-level load verification (Scratch VM)

Both the original archive and the `.sb3` rebuilt by `tools/build_sb3.py` were loaded into the official `scratch-vm` engine in Node. Results:

- **Original and rebuilt produce identical VM runtime summaries** (`verification/scratch-vm-load-test.json`).
- **46 / 46 targets load** (1 Stage + 45 sprites).
- **Every one of the 8,406 original block IDs from `project.json` is present** in VM target block containers (the VM additionally materializes inline primitives as internal shadow blocks, giving 14,000 internal blocks — 8,406 + 5,594 — in both archives).
- Costume and sound counts match per target (**598 costumes** and **101 sound entries** referencing the asset payloads).
- All **45 monitor records** are present in the VM's monitor map. Stage's internal variable dictionary holds 44 entries = **24 scalar variables + 5 lists + 15 broadcast messages** (Scratch VM stores lists in `variables` with type `list` and broadcasts with type `broadcast_msg`).
- Node lacked browser asset storage for decoding images/audio during the test (expected outside a browser); media bytes themselves were validated separately by signature/XML checks above.

Reproduce the VM load comparison (requires Node.js + `npm install scratch-vm`):

```bash
python3 tools/build_sb3.py --root . --output build/rebuilt.sb3
node tools/verify_with_scratch_vm.js "Incredibox - Sprunki.sb3" build/rebuilt.sb3 verification/
```

Identical audio files appear multiple times in the original ZIP under different hash filenames. They are stored once on disk (deduplicated by SHA-256), and `project/manifest.json` maps **every** original `md5ext` member name to its content file so rebuilding restores every expected ZIP member name and byte sequence.

## 4. Reproduce these checks yourself

```bash
# Build a runnable .sb3 into build/ and verify it against a local copy of the original:
python3 tools/build_sb3.py --root . --output build/rebuilt.sb3 --original "Incredibox - Sprunki.sb3" --verify

# Or download the original from Drive, regenerate everything, and verify in one command:
python3 tools/fetch_original.py
```
