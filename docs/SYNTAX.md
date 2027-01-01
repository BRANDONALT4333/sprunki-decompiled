# Decompiled `.scr` syntax reference

`.scr` files are a **human-readable, deterministic rendering** of Scratch 3 block graphs. They are for reading, searching, diffing, and studying — you import/run the project by building a real `.sb3` with `tools/build_sb3.py` (which uses the untouched block graph in `project/project.json` plus the original files in `assets/`).

Every statement or expression in `.scr` corresponds to real Scratch blocks. `block-map.json` in each target folder maps each emitted line back to the exact Scratch block IDs, and `project/project.json` preserves the unmodified graph.

## Indentation and comments

- **4 spaces per nesting level** (inside `if`, `repeat`, `forever`, custom `define`, etc.).
- **`# ...`** starts a comment to the end of the line.
- `# Scratch note: ...` lines are **verbatim comments left in the original Scratch project**, placed immediately above the block they were attached to. Multi-line notes are prefixed with `#` on each line.
- Inline comments attached to a reporter/expression bubble onto the following `# Notes from Scratch blocks on this line:` lines directly beneath the statement so expressions stay on one line.

## Values and references

| Notation in `.scr` | Meaning in Scratch |
|---|---|
| `"hello"`, `"09"` | String literal (quotes preserved; leading-zero strings like `"09"` stay quoted) |
| `20`, `0.5`, `-1` | Number literal (canonical numeric strings are unquoted for readability; Scratch converts numbers dynamically anyway) |
| `` `Delay` `` | Variable named `Delay` |
| `` `Graphics`[id:a1b2c3d4] `` | Disambiguated variable when the same name exists more than once in this target's scope or collides with a global variable name (suffix = first 8 alphanumeric chars of the real Scratch variable ID; full ID is in the target README and `target.json`) |
| `@Characters` or `@("List Name")` | List reference (`@` marks lists so they never look like scalar variables) |
| `arg(loop)` | Custom block parameter reporter (`argument_reporter_string_number`) named `loop` |
| `"idle"`, `"pop"`, `"backdropcute"` | Costume, sound, or backdrop selected from a menu (rendered as its name string) |
| `mouse-pointer`, `random-position`, `myself`, `stage-edge` | Special Scratch menu choices (`_mouse_`, `_random_`, `_myself_`, `_edge_`) |

### Color literals

Color primitive values (`tag 9`) render as `color("#a1b2c3")` so the `#` hex prefix is never confused with a comment.

## Custom blocks (procedures)

Custom blocks use their original Scratch `proccode` labels, with `%s` / `%b` placeholders replaced by named arguments:

```text
# Definition (warp = run without screen refresh):
define Set Delay (DELAY)  # warp: run without screen refresh
    set `Delay` to (floor((((60 / arg(DELAY)) * 16) * 20)) / 20)

# Call (arguments grouped in parentheses):
Start Polo (7) with Character ("09")
```

- `define ...` headers list `(PARAM)` in place of each `%s` or `%b`.
- A trailing `# warp: run without screen refresh` on a `define` line means that custom block's `warp` mutation is `true`. Calls to it run in warp mode; calls are kept clean without repeating `# warp` on hundreds of call sites.
- If a proccode contains `%b`, that parameter is a Scratch **boolean** input (`%s` is string/number); `docs/CUSTOM_BLOCKS.md` flags definitions with boolean arguments.
- Literal custom block names without placeholders (such as `:D` or `Go up`) appear exactly as named in the project.

## Control flow

| Scratch block | `.scr` rendering |
|---|---|
| Green flag / key / click / clone hats | `when green flag clicked`, `when space key pressed`, `when this sprite clicked`, `when I start as a clone` |
| Broadcast received hat | `when I receive "Restart"` |
| `control_wait` | `wait (duration) seconds` |
| `control_repeat` | `repeat (times) times:` + indented body |
| `control_forever` | `forever:` + indented body |
| `control_repeat_until` | `repeat until (condition):` + indented body |
| `control_if` | `if (condition) then:` + indented body |
| `control_if_else` | `if (condition) then:` / body / `else:` at outer indent / body |
| `control_wait_until` | `wait until (condition)` |
| `control_stop` | `stop all`, `stop this script`, or `stop other scripts in sprite` |
| `control_create_clone_of` / `control_delete_this_clone` | `create clone of (...)` / `delete this clone` |

Note on `stop other scripts in sprite`: in Scratch this does **not** stop the current script, so following linked blocks execute normally and are shown in normal sequence.

## Expressions and reporters

Compound arithmetic/comparison/boolean expressions are parenthesized; nested expressions are therefore unambiguous without knowing operator precedence:

| Category | Examples |
|---|---|
| Arithmetic | `(a + b)`, `(a - b)`, `(a * b)`, `(a / b)`, `round(n)`, `floor(n)`, `random(from, to)` |
| Comparison / boolean | `(a < b)`, `(a > b)`, `(a = b)`, `(a and b)`, `(a or b)`, `(not a)` |
| Strings | `join(a, b)`, `letter_of(n, text)`, `contains(text, substring)` |
| Lists | `item(@List, index)`, `length(@List)`, `list_contains(@List, item)` |
| Looks | `costume number`, `costume name` |
| Motion | `x position`, `y position` |
| Sensing | `timer`, `mouse x`, `mouse y`, `mouse down?`, `touching?(target)`, `distance_to(target)` |
| Custom arg | `arg(parameter_name)` |

## Statements by palette

- **Data:** ``set `v` to (x)``, ``change `v` by (n)``, `add (x) to @List`, `delete item (i) of @List`, `delete all of @List`, `replace item (i) of @List with (x)`.
- **Looks:** `switch costume to (x)`, `next costume`, `switch backdrop to (x)`, `set ghost effect to (v)`, `change brightness effect by (v)`, `show`, `hide`, `go to front layer`, `go to back layer`, `go forward (n) layers` / `go backward (n) layers`, `set size to (n) %`, `change size by (n) %`.
- **Motion:** `move (n) steps`, `go to x=(x) y=(y)`, `go to (target)`, `glide (s) secs to x=(x) y=(y)`, `change x by (dx)`, `change y by (dy)`.
- **Sound:** `start sound (name)` (`sound_play` = non-blocking start in Scratch 3), `play sound (name) until done` (`sound_playuntildone`), `set volume to (v) %`, `stop all sounds`.
- **Sensing / Events:** `reset timer`, `broadcast (message)`.

## Shadow blocks and coverage

Scratch stores two kinds of values inside inputs:

1. **Inline primitives** (numbers, strings, variables, lists) — rendered directly by name/value.
2. **Shadow blocks** (menu drop-downs like `looks_costume` or `sensing_touchingobjectmenu`, and custom-block parameter reporters inside prototypes) — rendered when active.

When a reporter is plugged into an input that also has an **obscured fallback shadow** (input form `[3, activeBlockId, fallbackShadowId]`), only the active reporter is part of the running expression. The fallback shadow is **not** executed by Scratch, so it is accounted for as an `input-fallback-shadow` in `block-map.json` and `coverage.json` rather than polluting the readable line.

Every original block ID in the project — including prototypes and fallback shadows — is counted in `project/coverage.json` (`unaccounted_block_ids` is `0`). All blocks also remain verbatim in `project/project.json`, and `target.json` preserves everything else exactly.
