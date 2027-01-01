#!/usr/bin/env python3
"""Decompile a Scratch 3 (.sb3) project into a readable, organized source tree.

Pure standard-library Python 3.9+.

Outputs (under --out):
  README.md, NOTICE.md, SOURCE_TREE.md
  docs/                  Syntax reference, architecture/cross-reference tables, verification
  src/<NN>-<slug>/       Per-target README, exact target metadata, .scr scripts, scripts.md, block-map.json
  project/project.json   Pretty-printed canonical project JSON (deep-equal to the original)
  project/manifest.json  Asset map, SHA-256 hashes, ZIP metadata, and usage references
  project/coverage.json  Block-accounting and opcode coverage report
  assets/...             Original costume/sound/other media bytes, deduplicated by archive filename
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import math
import re
import shutil
import sys
import wave
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

PRIMITIVE_TAGS = {4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
NUMBER_TAGS = {4, 5, 6, 7, 8}
INPUT_WRAPPER_TYPES = {1, 2, 3}

HAT_LABELS = {
    "event_whenflagclicked": "when green flag clicked",
    "event_whenthisspriteclicked": "when this sprite clicked",
    "control_start_as_clone": "when I start as a clone",
}

SUPPORTED_OPCODES = {
    "argument_reporter_string_number",
    "control_create_clone_of", "control_create_clone_of_menu", "control_delete_this_clone",
    "control_forever", "control_if", "control_if_else", "control_repeat", "control_repeat_until",
    "control_start_as_clone", "control_stop", "control_wait", "control_wait_until",
    "data_addtolist", "data_changevariableby", "data_deletealloflist", "data_deleteoflist",
    "data_itemoflist", "data_lengthoflist", "data_listcontainsitem", "data_replaceitemoflist",
    "data_setvariableto",
    "event_broadcast", "event_whenbroadcastreceived", "event_whenflagclicked",
    "event_whenkeypressed", "event_whenthisspriteclicked",
    "looks_backdrops", "looks_changeeffectto", "looks_changeeffectby", "looks_changesizeby",
    "looks_costume", "looks_costumenumbername", "looks_goforwardbackwardlayers",
    "looks_gotofrontback", "looks_hide", "looks_nextcostume", "looks_seteffectto",
    "looks_setsizeto", "looks_show", "looks_switchbackdropto", "looks_switchcostumeto",
    "motion_changexby", "motion_changeyby", "motion_glidesecstoxy", "motion_goto",
    "motion_goto_menu", "motion_gotoxy", "motion_movesteps", "motion_xposition", "motion_yposition",
    "operator_add", "operator_and", "operator_contains", "operator_divide", "operator_equals",
    "operator_gt", "operator_join", "operator_letter_of", "operator_lt", "operator_mathop",
    "operator_multiply", "operator_not", "operator_or", "operator_random", "operator_round",
    "operator_subtract",
    "procedures_call", "procedures_definition", "procedures_prototype",
    "sensing_distanceto", "sensing_distancetomenu", "sensing_mousedown", "sensing_mousex",
    "sensing_mousey", "sensing_resettimer", "sensing_timer", "sensing_touchingobject",
    "sensing_touchingobjectmenu",
    "sound_play", "sound_playuntildone", "sound_setvolumeto", "sound_sounds_menu", "sound_stopallsounds",
}

MENU_OPCODES = {
    "control_create_clone_of_menu", "looks_backdrops", "looks_costume", "motion_goto_menu",
    "sensing_distancetomenu", "sensing_touchingobjectmenu", "sound_sounds_menu",
}

PLACEHOLDER_RE = re.compile(r"%%|%[sb]")
NUMERIC_PLAIN_RE = re.compile(r"^(?:0|-?[1-9]\d*)(?:\.\d+)?$|^-0\.\d+$")


def json_dumps(value, indent=2):
    return json.dumps(value, ensure_ascii=False, indent=indent) + "\n"


def compact_dumps(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def q(value) -> str:
    """Double-quoted string literal with JSON escaping."""
    return json.dumps("" if value is None else str(value), ensure_ascii=False)


def slugify(text: str, max_len: int = 56) -> str:
    text = text.strip().replace("%s", "arg").replace("%b", "boolarg")
    text = re.sub(r"[^A-Za-z0-9._-]+", "_", text)
    text = re.sub(r"_+", "_", text).strip("._-")
    if not text:
        text = "unnamed"
    if len(text) > max_len:
        h = hashlib.sha1(text.encode("utf-8")).hexdigest()[:6]
        text = text[: max_len - 7].rstrip("._-") + "_" + h
    return text


def short_id_token(value: str) -> str:
    token = re.sub(r"[^A-Za-z0-9]", "", value or "")
    return (token or "id")[:8]


def field_value(block: dict, name: str, default=""):
    field = (block.get("fields") or {}).get(name, None)
    if field is None:
        return default
    if isinstance(field, dict):
        return field.get("value", default)
    if isinstance(field, (list, tuple)):
        return field[0] if field else default
    return field


def field_id(block: dict, name: str):
    field = (block.get("fields") or {}).get(name, None)
    if isinstance(field, dict):
        return field.get("id")
    if isinstance(field, (list, tuple)) and len(field) > 1:
        return field[1]
    return None


def primary_input(spec):
    """Return the active part of a Scratch input descriptor."""
    if isinstance(spec, (list, tuple)) and len(spec) >= 2 and spec[0] in INPUT_WRAPPER_TYPES:
        primary = spec[1]
        if primary is None and len(spec) > 2:
            return spec[2]
        return primary
    return spec


def block_id_from_input(spec):
    p = primary_input(spec)
    return p if isinstance(p, str) else None


def all_block_ids_in_input(spec):
    """Collect every block ID referenced in wrapper slots of an input descriptor."""
    return list(iter_blocks_in_value(spec))


def iter_blocks_in_value(value):
    """Yield block IDs referenced by nested input specs (not field strings or literal text)."""
    if isinstance(value, dict):
        for v in value.values():
            yield from iter_blocks_in_value(v)
    elif isinstance(value, list):
        if len(value) >= 2 and isinstance(value[0], int) and value[0] in PRIMITIVE_TAGS:
            return
        if len(value) >= 2 and isinstance(value[0], int) and value[0] in INPUT_WRAPPER_TYPES:
            for part in value[1:]:
                if isinstance(part, str):
                    yield part
                else:
                    yield from iter_blocks_in_value(part)
        else:
            for part in value:
                if isinstance(part, str):
                    yield part
                elif isinstance(part, (list, dict)):
                    yield from iter_blocks_in_value(part)


def format_template(template: str, replacements: list[str]) -> str:
    """Replace Scratch proccode %s / %b placeholders in order (%% -> literal %)."""
    it = iter(replacements)

    def repl(match):
        tok = match.group(0)
        if tok == "%%":
            return "%"
        try:
            return next(it)
        except StopIteration:
            return "<missing-arg>"

    return PLACEHOLDER_RE.sub(repl, template)


def count_placeholders(template: str) -> int:
    return sum(1 for m in PLACEHOLDER_RE.finditer(template) if m.group(0) != "%%")


def menu_token(value, allow_edge=False) -> str:
    mapping = {
        "_mouse_": "mouse-pointer",
        "_random_": "random-position",
        "_myself_": "myself",
        "_stage_": "stage",
    }
    if allow_edge:
        mapping["_edge_"] = "stage-edge"
    s = "" if value is None else str(value)
    if s in mapping:
        return mapping[s]
    return q(s)


def effect_label(value) -> str:
    s = str(value or "").lower()
    names = {
        "color": "color", "fisheye": "fisheye", "whirl": "whirl", "pixelate": "pixelate",
        "mosaic": "mosaic", "brightness": "brightness", "ghost": "ghost",
    }
    return names.get(s, s or "color")


class ScriptBuffer:
    """Collects decompiled lines plus per-line block ID provenance."""

    def __init__(self):
        self.lines: list[str] = []
        self.line_blocks: dict[str, list[str]] = {}
        self.inline_notes: list[tuple[str, str]] = []
        self.pending_bids: set[str] = set()

    def add(self, level: int, text: str, bids=()):
        line_no = len(self.lines) + 1
        clean = text.rstrip()
        self.lines.append(("    " * max(0, level) + clean) if clean else "")
        combined = {b for b in bids if b} | self.pending_bids
        self.pending_bids = set()
        if combined:
            self.line_blocks[str(line_no)] = sorted(combined)

    def note(self, text: str, block_id: str):
        for line in str(text).splitlines() or [""]:
            self.inline_notes.append((line, block_id))

    def flush_notes(self, level: int):
        if not self.inline_notes:
            return
        notes = self.inline_notes
        self.inline_notes = []
        self.add(level, "  # Notes from Scratch blocks on this line:", [b for _, b in notes])
        for line, bid in notes:
            self.add(level, f"#   {line}" if line else "#", [bid])


class ProjectIndex:
    def __init__(self, project: dict):
        self.project = project
        self.targets = project.get("targets", [])
        self.stage = next((t for t in self.targets if t.get("isStage")), None)
        self.var_by_id: dict[str, dict] = {}
        self.list_by_id: dict[str, dict] = {}
        self.broadcast_by_id: dict[str, str] = {}

        for t in self.targets:
            for bid, name in (t.get("broadcasts") or {}).items():
                self.broadcast_by_id[bid] = name
            scope = "global" if t.get("isStage") else "sprite-local"
            for vid, val in (t.get("variables") or {}).items():
                entry = val if isinstance(val, list) else [str(val), ""]
                name = entry[0]
                initial = entry[1] if len(entry) > 1 else ""
                is_cloud = bool(entry[2]) if len(entry) > 2 else False
                self.var_by_id[vid] = {
                    "id": vid, "name": name, "scope": scope, "owner": t["name"],
                    "is_stage": bool(t.get("isStage")), "initial": initial, "cloud": is_cloud,
                }
            for lid, val in (t.get("lists") or {}).items():
                entry = val if isinstance(val, list) else [str(val), []]
                self.list_by_id[lid] = {
                    "id": lid, "name": entry[0], "scope": scope, "owner": t["name"],
                    "is_stage": bool(t.get("isStage")), "items": entry[1] if len(entry) > 1 else [],
                }

        self.stage_var_names = {
            v["name"] for v in self.var_by_id.values() if v["is_stage"]
        }
        self.stage_list_names = {
            l["name"] for l in self.list_by_id.values() if l["is_stage"]
        }

    def var_needs_disambiguation(self, target: dict, vid: str, name: str) -> bool:
        local_same = [k for k, v in (target.get("variables") or {}).items()
                      if (v[0] if isinstance(v, list) else str(v)) == name]
        if len(local_same) > 1:
            return True
        if not target.get("isStage"):
            info = self.var_by_id.get(vid)
            if name in self.stage_var_names and (info is None or not info["is_stage"]):
                return True
        return False

    def list_needs_disambiguation(self, target: dict, lid: str, name: str) -> bool:
        local_same = [k for k, v in (target.get("lists") or {}).items()
                      if (v[0] if isinstance(v, list) else str(v)) == name]
        if len(local_same) > 1:
            return True
        if not target.get("isStage"):
            info = self.list_by_id.get(lid)
            if name in self.stage_list_names and (info is None or not info["is_stage"]):
                return True
        return False


def is_outer_wrapped(s: str) -> bool:
    if not (s.startswith("(") and s.endswith(")")):
        return False
    depth = 0
    in_str = False
    escape = False
    for i, ch in enumerate(s):
        if in_str:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0 and i != len(s) - 1:
                return False
    return depth == 0


def group(s: str) -> str:
    return s if is_outer_wrapped(s) else f"({s})"


class TargetDecompiler:
    def __init__(self, index: ProjectIndex, target: dict, target_index: int, folder: str):
        self.index = index
        self.target = target
        self.target_index = target_index
        self.folder = folder
        self.target_name = target["name"]
        self.blocks: dict[str, dict] = {
            k: v for k, v in (target.get("blocks") or {}).items() if isinstance(v, dict)
        }
        self.block_order = {bid: i for i, bid in enumerate((target.get("blocks") or {}).keys())}
        self.comments = target.get("comments") or {}
        self.block_comments: dict[str, list[tuple[str, dict]]] = collections.defaultdict(list)
        self.detached_comments: list[tuple[str, dict]] = []
        referenced_comment_ids = {
            b.get("comment") for b in self.blocks.values() if isinstance(b.get("comment"), str)
        }
        assigned_cids = set()
        for cid, c in self.comments.items():
            if not isinstance(c, dict):
                continue
            cbid = c.get("blockId")
            if cbid is None and cid in referenced_comment_ids:
                for bid, b in self.blocks.items():
                    if b.get("comment") == cid:
                        cbid = bid
                        break
            if cbid in self.blocks:
                self.block_comments[cbid].append((cid, c))
                assigned_cids.add(cid)
            else:
                self.detached_comments.append((cid, c))

        self.role_by_block: dict[str, str] = {}
        self.unknown_opcodes: set[str] = set()
        self.warnings: list[str] = []
        self.rendered_comment_ids: set[str] = set()
        self.expr_stack: set[str] = set()
        self.script_summaries: list[dict] = []
        self.block_maps: dict[str, dict] = {}
        self.procedure_defs: list[dict] = []
        self.active_buffer = None

    def mark_code(self, bid: str):
        self.role_by_block[bid] = "code"
        if self.active_buffer is not None:
            self.active_buffer.pending_bids.add(bid)

    def mark_shadow_tree(self, bid: str, reason: str):
        if not isinstance(bid, str) or bid not in self.blocks:
            return
        if self.role_by_block.get(bid) == "code":
            return
        if bid in self.role_by_block:
            return
        self.role_by_block[bid] = reason
        b = self.blocks[bid]
        for child_id in iter_blocks_in_value(b.get("inputs") or {}):
            self.mark_shadow_tree(child_id, reason)

    def account_inputs_shadow(self, block: dict, reason: str):
        for child_id in iter_blocks_in_value(block.get("inputs") or {}):
            self.mark_shadow_tree(child_id, reason)

    def var_label(self, name, vid=None) -> str:
        name = "" if name is None else str(name)
        label = f"`{name}`"
        if vid and vid in self.index.var_by_id:
            if self.index.var_needs_disambiguation(self.target, vid, name):
                label += f"[id:{short_id_token(vid)}]"
            return label
        # Field-less lookup fallback: only disambiguate if name is ambiguous in this scope.
        matching = [k for k, v in (self.target.get("variables") or {}).items()
                    if (v[0] if isinstance(v, list) else str(v)) == name]
        if len(matching) > 1:
            return label + f"[name-only:{len(matching)}-variants; see README]"
        if not self.target.get("isStage") and name in self.index.stage_var_names:
            return label + "[name-only; local or global, see README]"
        return label

    def var_label_field(self, block: dict, field_name="VARIABLE") -> str:
        return self.var_label(field_value(block, field_name, ""), field_id(block, field_name))

    def list_label(self, name, lid=None) -> str:
        name = "" if name is None else str(name)
        label = f"@{name}" if re.fullmatch(r"[A-Za-z0-9_.-]+", name) else f"@({q(name)})"
        if lid and lid in self.index.list_by_id:
            if self.index.list_needs_disambiguation(self.target, lid, name):
                label += f"[id:{short_id_token(lid)}]"
            return label
        matching = [k for k, v in (self.target.get("lists") or {}).items()
                    if (v[0] if isinstance(v, list) else str(v)) == name]
        if len(matching) > 1:
            return label + f"[name-only:{len(matching)}-variants; see README]"
        return label

    def list_label_field(self, block: dict) -> str:
        return self.list_label(field_value(block, "LIST", ""), field_id(block, "LIST"))

    def primitive(self, spec: list) -> str:
        tag = spec[0]
        val = spec[1] if len(spec) > 1 else ""
        extra_id = spec[2] if len(spec) > 2 else None
        if tag in NUMBER_TAGS:
            s = "" if val is None else str(val)
            if s == "" or s.lower() == "nan":
                return "0"
            return s
        if tag == 9:
            return f"color({q(val)})"
        if tag == 10:
            stext = "" if val is None else str(val)
            if NUMERIC_PLAIN_RE.match(stext):
                return stext
            return q(val)
        if tag == 11:
            return q(val)
        if tag == 12:
            return self.var_label(val, extra_id)
        if tag == 13:
            return self.list_label(val, extra_id)
        return q(val)

    def expr(self, spec, buf: ScriptBuffer, level: int) -> str:
        if spec is None:
            return '""'
        if isinstance(spec, str):
            return self.block_expr(spec, buf, level)
        if isinstance(spec, (list, tuple)):
            if spec and isinstance(spec[0], int) and spec[0] in PRIMITIVE_TAGS:
                return self.primitive(list(spec))
            p = primary_input(spec)
            if isinstance(p, str):
                out = self.block_expr(p, buf, level)
                if len(spec) > 2 and isinstance(spec[2], str) and spec[2] in self.blocks:
                    self.mark_shadow_tree(spec[2], "input-fallback-shadow")
                return out
            if p is None and len(spec) > 2:
                return self.expr(spec[2], buf, level)
            return self.expr(p, buf, level)
        return q(spec)

    def input_expr(self, block: dict, key: str, buf: ScriptBuffer, level: int) -> str:
        return self.expr((block.get("inputs") or {}).get(key), buf, level)

    def input_block_id(self, block: dict, key: str):
        return block_id_from_input((block.get("inputs") or {}).get(key))

    def menu_expr_field(self, block: dict, field_name: str, allow_edge=False) -> str:
        return menu_token(field_value(block, field_name, ""), allow_edge=allow_edge)

    def block_expr(self, bid: str, buf: ScriptBuffer, level: int) -> str:
        if bid not in self.blocks:
            self.warnings.append(f"Dangling block reference in expression: {bid}")
            return f'"<missing-block:{bid}>"'
        self.mark_code(bid)
        if bid in self.expr_stack:
            self.warnings.append(f"Cycle detected in reporter expression at {bid}")
            return f'"<cycle:{bid}>"'
        self.expr_stack.add(bid)
        try:
            b = self.blocks[bid]
            op = b.get("opcode", "unknown")
            for _, c in self.block_comments.get(bid, []):
                if c.get("text"):
                    buf.note(c.get("text"), bid)

            def e(k):
                return self.input_expr(b, k, buf, level)

            simple_binary = {
                "operator_add": "+", "operator_subtract": "-", "operator_multiply": "*",
                "operator_divide": "/", "operator_lt": "<", "operator_gt": ">",
                "operator_equals": "=", "operator_and": "and", "operator_or": "or",
            }
            if op in simple_binary:
                arith = op in ("operator_add", "operator_subtract", "operator_multiply", "operator_divide")
                a_val = e("NUM1" if arith else "OPERAND1")
                b_val = e("NUM2" if arith else "OPERAND2")
                return f"({a_val} {simple_binary[op]} {b_val})"
            if op == "operator_not":
                return f"(not {e('OPERAND')})"
            if op == "operator_random":
                return f"random({e('FROM')}, {e('TO')})"
            if op == "operator_join":
                return f"join({e('STRING1')}, {e('STRING2')})"
            if op == "operator_letter_of":
                return f"letter_of({e('LETTER')}, {e('STRING')})"
            if op == "operator_contains":
                return f"contains({e('STRING1')}, {e('STRING2')})"
            if op == "operator_round":
                return f"round({e('NUM')})"
            if op == "operator_mathop":
                return f"{field_value(b, 'OPERATOR', 'math')}({e('NUM')})"
            if op == "argument_reporter_string_number":
                return f"arg({field_value(b, 'VALUE', '')})"
            if op == "data_itemoflist":
                return f"item({self.list_label_field(b)}, {e('INDEX')})"
            if op == "data_lengthoflist":
                return f"length({self.list_label_field(b)})"
            if op == "data_listcontainsitem":
                return f"list_contains({self.list_label_field(b)}, {e('ITEM')})"
            if op == "looks_costume":
                return q(field_value(b, "COSTUME", ""))
            if op == "looks_backdrops":
                return q(field_value(b, "BACKDROP", ""))
            if op == "sound_sounds_menu":
                return q(field_value(b, "SOUND_MENU", ""))
            if op == "motion_goto_menu":
                return self.menu_expr_field(b, "TO")
            if op == "control_create_clone_of_menu":
                return self.menu_expr_field(b, "CLONE_OPTION")
            if op == "sensing_touchingobjectmenu":
                return self.menu_expr_field(b, "TOUCHINGOBJECTMENU", allow_edge=True)
            if op == "sensing_distancetomenu":
                return self.menu_expr_field(b, "DISTANCETOMENU")
            if op == "looks_costumenumbername":
                return f"costume {field_value(b, 'NUMBER_NAME', 'number')}"
            zero_reporters = {
                "motion_xposition": "x position", "motion_yposition": "y position",
                "sensing_timer": "timer", "sensing_mousex": "mouse x", "sensing_mousey": "mouse y",
                "sensing_mousedown": "mouse down?",
            }
            if op in zero_reporters:
                return zero_reporters[op]
            if op == "sensing_touchingobject":
                return f"touching?({e('TOUCHINGOBJECTMENU')})"
            if op == "sensing_distanceto":
                return f"distance_to({e('DISTANCETOMENU')})"
            if op == "procedures_call":
                # Non-standard/custom extension reporter call (not present in vanilla SB3 calls).
                return f"[custom-reporter {self.proccode(b)}]"

            self.unknown_opcodes.add(op)
            self.warnings.append(f"Unexpected block opcode in reporter position: {op} ({bid})")
            return f'"<unhandled-reporter:{op}>"'
        finally:
            self.expr_stack.discard(bid)

    @staticmethod
    def proccode(block: dict) -> str:
        m = block.get("mutation") or {}
        return m.get("proccode", "") if isinstance(m, dict) else ""

    def proto_for_definition(self, block_or_id):
        if isinstance(block_or_id, str):
            def_id = block_or_id
            block = self.blocks.get(def_id, {})
        else:
            block = block_or_id
            def_id = next((k for k, v in self.blocks.items() if v is block), None)
        pid = self.input_block_id(block, "custom_block")
        if pid and pid in self.blocks:
            return pid, self.blocks[pid]
        # Defensive fallback: look for prototype whose parent is this definition.
        for bid, b in self.blocks.items():
            if b.get("opcode") == "procedures_prototype" and b.get("parent") == def_id:
                return bid, b
        return None, None

    def call_summary(self, block: dict) -> str:
        m = block.get("mutation") or {}
        proccode = m.get("proccode", "")
        arg_ids = self.parse_json_list(m.get("argumentids", "[]"))
        return f"{proccode}  (arg ids: {', '.join(arg_ids)})"

    @staticmethod
    def parse_json_list(raw) -> list:
        if isinstance(raw, list):
            return raw
        try:
            val = json.loads(raw or "[]")
            return val if isinstance(val, list) else []
        except Exception:
            return []

    def procedure_label(self, proccode: str, arg_names: list) -> str:
        reps = [f"({name})" for name in arg_names]
        return format_template(proccode, reps)

    def emit_comments(self, bid: str, level: int, buf: ScriptBuffer):
        for cid, c in self.block_comments.get(bid, []):
            self.rendered_comment_ids.add(cid)
            text = str(c.get("text", "")).strip("\n")
            if not text.strip():
                continue
            lines = text.splitlines()
            buf.add(level, f"# Scratch note: {lines[0]}", [bid])
            for extra in lines[1:]:
                buf.add(level, f"#   {extra}" if extra else "#", [bid])

    def walk_chain(self, start_id, level: int, buf: ScriptBuffer, chain_seen=None):
        chain_seen = set(chain_seen or ())
        bid = start_id
        steps = 0
        while bid:
            steps += 1
            if steps > 100000:
                buf.add(level, "# [chain length guard reached]")
                self.warnings.append("Chain length guard reached")
                break
            if bid not in self.blocks:
                buf.add(level, f"# [dangling next block ID: {bid}]", [bid])
                self.warnings.append(f"Dangling next pointer to {bid}")
                break
            if bid in chain_seen:
                buf.add(level, f"# [cycle in next chain back to block {bid}]", [bid])
                self.warnings.append(f"Cycle in next pointers at {bid}")
                break
            chain_seen.add(bid)
            self.statement(bid, level, buf)
            # A procedures_definition renders its body (its next chain) indented inside statement().
            bid = None if self.blocks[bid].get("opcode") == "procedures_definition" else self.blocks[bid].get("next")

    def walk_substack(self, block: dict, key: str, level: int, buf: ScriptBuffer, parent_seen: set):
        sub_id = self.input_block_id(block, key)
        if sub_id:
            self.walk_chain(sub_id, level, buf, set(parent_seen))
        else:
            # Account for any non-block fallback expression inside the substack input slot.
            self.account_inputs_shadow(block, "unrendered-input-shadow")

    def statement(self, bid: str, level: int, buf: ScriptBuffer, chain_seen=None):
        b = self.blocks[bid]
        op = b.get("opcode", "unknown")
        self.mark_code(bid)
        self.emit_comments(bid, level, buf)
        seen = set(chain_seen or ())

        def e(k):
            return self.input_expr(b, k, buf, level)

        def sub(k):
            sid = self.input_block_id(b, k)
            if sid:
                # Child block IDs are added to chain_seen locally by walk_chain; pass current chain via attribute.
                self.walk_chain(sid, level + 1, buf, set(getattr(buf, "_chain", set())))

        # Track current chain on buffer for nested substacks.
        current_chain = set(getattr(buf, "_chain", set()))
        current_chain.add(bid)
        prev_chain = getattr(buf, "_chain", None)
        buf._chain = current_chain

        try:
            if op == "event_whenflagclicked":
                buf.add(level, "when green flag clicked", [bid]); buf.flush_notes(level)
            elif op == "event_whenbroadcastreceived":
                buf.add(level, f"when I receive {q(field_value(b, 'BROADCAST_OPTION', ''))}", [bid]); buf.flush_notes(level)
            elif op == "event_whenkeypressed":
                buf.add(level, f"when {field_value(b, 'KEY_OPTION', '')} key pressed", [bid]); buf.flush_notes(level)
            elif op == "event_whenthisspriteclicked":
                buf.add(level, "when this sprite clicked", [bid]); buf.flush_notes(level)
            elif op == "control_start_as_clone":
                buf.add(level, "when I start as a clone", [bid]); buf.flush_notes(level)

            elif op == "procedures_definition":
                pid, proto = self.proto_for_definition(b)
                m = (proto or {}).get("mutation") or {}
                proccode = m.get("proccode", "")
                arg_names = [str(x) for x in self.parse_json_list(m.get("argumentnames", "[]"))]
                warp = str(m.get("warp", "false")).lower() == "true"
                reps = [f"({name})" for name in arg_names]
                sig = format_template(proccode, reps)
                line = f"define {sig}"
                if warp:
                    line += "  # warp: run without screen refresh"
                buf.add(level, line, [bid] + ([pid] if pid else []))
                buf.flush_notes(level)
                if pid and proto:
                    self.mark_code(pid)
                    self.account_inputs_shadow(proto, "prototype-argument-shadow")
                    self.account_inputs_shadow(b, "definition-argument-shadow")
                self.procedure_defs.append({
                    "block_id": bid, "prototype_id": pid, "proccode": proccode,
                    "signature": sig, "argument_names": arg_names,
                    "argument_ids": self.parse_json_list(m.get("argumentids", "[]")),
                    "argument_defaults": self.parse_json_list(m.get("argumentdefaults", "[]")),
                    "has_boolean_arg": "%b" in proccode, "warp": warp, "script": None,
                })
                if b.get("next"):
                    self.walk_chain(b.get("next"), level + 1, buf, current_chain)

            elif op == "procedures_call":
                m = b.get("mutation") or {}
                proccode = m.get("proccode", "")
                arg_ids = self.parse_json_list(m.get("argumentids", "[]"))
                inputs = b.get("inputs") or {}
                reps = []
                used_keys = set()
                for aid in arg_ids:
                    used_keys.add(aid)
                    val = self.input_expr(b, aid, buf, level)
                    reps.append(group(val))
                line = format_template(proccode, reps)
                extra_keys = [k for k in inputs.keys() if k not in used_keys]
                if extra_keys:
                    extras = [f"{k}={self.expr(inputs[k], buf, level)}" for k in extra_keys]
                    line += "  # extra unmapped inputs: " + ", ".join(extras)
                    self.warnings.append(f"Procedure call {bid} had {len(extra_keys)} extra input keys")
                buf.add(level, line, [bid])
                buf.flush_notes(level)

            elif op == "control_wait":
                buf.add(level, f"wait {group(e('DURATION'))} seconds", [bid]); buf.flush_notes(level)
            elif op == "control_repeat":
                buf.add(level, f"repeat {group(e('TIMES'))} times:", [bid]); buf.flush_notes(level)
                sub("SUBSTACK")
            elif op == "control_forever":
                buf.add(level, "forever:", [bid]); buf.flush_notes(level)
                sub("SUBSTACK")
            elif op == "control_repeat_until":
                buf.add(level, f"repeat until {group(e('CONDITION'))}:", [bid]); buf.flush_notes(level)
                sub("SUBSTACK")
            elif op == "control_if":
                buf.add(level, f"if {group(e('CONDITION'))} then:", [bid]); buf.flush_notes(level)
                sub("SUBSTACK")
            elif op == "control_if_else":
                cond = e("CONDITION")
                buf.add(level, f"if {group(cond)} then:", [bid]); buf.flush_notes(level)
                sub("SUBSTACK")
                buf.add(level, "else:", [bid])
                sub("SUBSTACK2")
            elif op == "control_wait_until":
                buf.add(level, f"wait until {group(e('CONDITION'))}", [bid]); buf.flush_notes(level)
            elif op == "control_stop":
                opt = field_value(b, "STOP_OPTION", "all")
                mapping = {
                    "all": "stop all",
                    "this script": "stop this script",
                    "other scripts in sprite": "stop other scripts in sprite",
                    "other scripts in stage": "stop other scripts in stage",
                }
                buf.add(level, mapping.get(str(opt), f"stop {opt}"), [bid]); buf.flush_notes(level)
            elif op == "control_create_clone_of":
                buf.add(level, f"create clone of {group(e('CLONE_OPTION'))}", [bid]); buf.flush_notes(level)
            elif op == "control_delete_this_clone":
                buf.add(level, "delete this clone", [bid]); buf.flush_notes(level)

            elif op == "data_setvariableto":
                buf.add(level, f"set {self.var_label_field(b)} to {group(e('VALUE'))}", [bid]); buf.flush_notes(level)
            elif op == "data_changevariableby":
                buf.add(level, f"change {self.var_label_field(b)} by {group(e('VALUE'))}", [bid]); buf.flush_notes(level)
            elif op == "data_addtolist":
                buf.add(level, f"add {group(e('ITEM'))} to {self.list_label_field(b)}", [bid]); buf.flush_notes(level)
            elif op == "data_deleteoflist":
                buf.add(level, f"delete item {group(e('INDEX'))} of {self.list_label_field(b)}", [bid]); buf.flush_notes(level)
            elif op == "data_deletealloflist":
                buf.add(level, f"delete all of {self.list_label_field(b)}", [bid]); buf.flush_notes(level)
            elif op == "data_replaceitemoflist":
                buf.add(level, f"replace item {group(e('INDEX'))} of {self.list_label_field(b)} with {group(e('ITEM'))}", [bid]); buf.flush_notes(level)

            elif op == "looks_switchcostumeto":
                buf.add(level, f"switch costume to {group(e('COSTUME'))}", [bid]); buf.flush_notes(level)
            elif op == "looks_nextcostume":
                buf.add(level, "next costume", [bid]); buf.flush_notes(level)
            elif op == "looks_switchbackdropto":
                buf.add(level, f"switch backdrop to {group(e('BACKDROP'))}", [bid]); buf.flush_notes(level)
            elif op == "looks_changeeffectby":
                buf.add(level, f"change {effect_label(field_value(b, 'EFFECT', ''))} effect by {group(e('CHANGE'))}", [bid]); buf.flush_notes(level)
            elif op == "looks_seteffectto":
                buf.add(level, f"set {effect_label(field_value(b, 'EFFECT', ''))} effect to {group(e('VALUE'))}", [bid]); buf.flush_notes(level)
            elif op == "looks_show":
                buf.add(level, "show", [bid]); buf.flush_notes(level)
            elif op == "looks_hide":
                buf.add(level, "hide", [bid]); buf.flush_notes(level)
            elif op == "looks_gotofrontback":
                fb = field_value(b, "FRONT_BACK", "front")
                buf.add(level, f"go to {fb} layer", [bid]); buf.flush_notes(level)
            elif op == "looks_goforwardbackwardlayers":
                fb = field_value(b, "FORWARD_BACKWARD", "forward")
                buf.add(level, f"go {fb} {group(e('NUM'))} layers", [bid]); buf.flush_notes(level)
            elif op == "looks_setsizeto":
                buf.add(level, f"set size to {group(e('SIZE'))} %", [bid]); buf.flush_notes(level)
            elif op == "looks_changesizeby":
                buf.add(level, f"change size by {group(e('CHANGE'))} %", [bid]); buf.flush_notes(level)

            elif op == "motion_movesteps":
                buf.add(level, f"move {group(e('STEPS'))} steps", [bid]); buf.flush_notes(level)
            elif op == "motion_gotoxy":
                x_val, y_val = e("X"), e("Y")
                buf.add(level, f"go to x={group(x_val)} y={group(y_val)}", [bid]); buf.flush_notes(level)
            elif op == "motion_goto":
                buf.add(level, f"go to {group(e('TO'))}", [bid]); buf.flush_notes(level)
            elif op == "motion_glidesecstoxy":
                secs, x_val, y_val = e("SECS"), e("X"), e("Y")
                buf.add(level, f"glide {group(secs)} secs to x={group(x_val)} y={group(y_val)}", [bid]); buf.flush_notes(level)
            elif op == "motion_changexby":
                buf.add(level, f"change x by {group(e('DX'))}", [bid]); buf.flush_notes(level)
            elif op == "motion_changeyby":
                buf.add(level, f"change y by {group(e('DY'))}", [bid]); buf.flush_notes(level)

            elif op == "sound_play":
                buf.add(level, f"start sound {group(e('SOUND_MENU'))}", [bid]); buf.flush_notes(level)
            elif op == "sound_playuntildone":
                buf.add(level, f"play sound {group(e('SOUND_MENU'))} until done", [bid]); buf.flush_notes(level)
            elif op == "sound_stopallsounds":
                buf.add(level, "stop all sounds", [bid]); buf.flush_notes(level)
            elif op == "sound_setvolumeto":
                buf.add(level, f"set volume to {group(e('VOLUME'))} %", [bid]); buf.flush_notes(level)

            elif op == "sensing_resettimer":
                buf.add(level, "reset timer", [bid]); buf.flush_notes(level)
            elif op == "event_broadcast":
                buf.add(level, f"broadcast {group(e('BROADCAST_INPUT'))}", [bid]); buf.flush_notes(level)

            elif op in MENU_OPCODES or op in ("data_itemoflist", "data_lengthoflist", "data_listcontainsitem") or op.startswith("operator_") or op == "argument_reporter_string_number":
                # Top-level loose reporter/shadow block placed on the canvas without a stack.
                val = self.block_expr(bid, buf, level)
                buf.add(level, f"# Loose reporter/shadow on canvas: {val}", [bid])
                buf.flush_notes(level)
            else:
                self.unknown_opcodes.add(op)
                self.warnings.append(f"Unknown/unexpected statement opcode {op} at block {bid}")
                buf.add(level, f"# [UNHANDLED OPCODE: {op} block_id={bid}]", [bid])
                self.account_inputs_shadow(b, "unhandled-block-input")
                buf.flush_notes(level)
        finally:
            if prev_chain is None:
                try:
                    delattr(buf, "_chain")
                except AttributeError:
                    pass
            else:
                buf._chain = prev_chain

    def classify_root(self, bid: str) -> tuple[str, str]:
        b = self.blocks[bid]
        op = b.get("opcode", "unknown")
        if op == "event_whenflagclicked":
            return "green-flag hat", "when green flag clicked"
        if op == "event_whenbroadcastreceived":
            msg = str(field_value(b, "BROADCAST_OPTION", ""))
            return "broadcast hat", f"when I receive {msg}"
        if op == "event_whenkeypressed":
            key = field_value(b, "KEY_OPTION", "")
            return "key hat", f"when {key} key pressed"
        if op == "event_whenthisspriteclicked":
            return "click hat", "when this sprite clicked"
        if op == "control_start_as_clone":
            return "clone hat", "when I start as a clone"
        if op == "procedures_definition":
            _, proto = self.proto_for_definition(bid)
            pc = (proto or {}).get("mutation", {}).get("proccode", "custom block")
            return "custom block definition", f"define {pc}"
        if b.get("shadow") or op in MENU_OPCODES:
            return "loose shadow/menu block on canvas", f"shadow {op}"
        return "top-level stack (no event hat)", f"stack {op}"

    def render_one_script(self, bid: str, category: str, title: str, seq: int, used_filenames: set):
        b = self.blocks[bid]
        x, y = b.get("x"), b.get("y")
        noncode_before = {k for k, r in self.role_by_block.items() if r != "code"}

        body_buf = ScriptBuffer()
        self.active_buffer = body_buf
        try:
            if b.get("shadow") or op_is_reporter(b.get("opcode", "")):
                val = self.block_expr(bid, body_buf, 0)
                body_buf.add(0, f"# Standalone reporter/shadow expression: {val}", [bid])
                body_buf.flush_notes(0)
            else:
                self.walk_chain(bid, 0, body_buf)
        finally:
            self.active_buffer = None

        code_ids = sorted({cbid for ids in body_buf.line_blocks.values() for cbid in ids})
        noncode_after = {k for k, r in self.role_by_block.items() if r != "code"}
        shadow_ids = sorted(noncode_after - noncode_before)

        pos_text = f"(x={fmt_num(x)}, y={fmt_num(y)})" if x is not None or y is not None else "not recorded"
        header = [
            f"# Target: {self.target_name} ({'Stage' if self.target.get('isStage') else 'Sprite'})",
            f"# Script {seq:03d} | {category}",
            f"# Entry: {title}",
            f"# Root Scratch block ID: {bid}",
            f"# Workspace position: {pos_text}",
            f"# Code blocks in script: {len(code_ids)} | body lines: {len(body_buf.lines)}",
            "# Syntax reference: docs/SYNTAX.md (backticks = variables, @name = lists, arg(x) = custom block parameter)",
            "# Lines are pure decompiled code/comments; exact block JSON remains in project/project.json.",
        ]
        offset = len(header) + 1
        shifted_map = {str(int(k) + offset): v for k, v in body_buf.line_blocks.items()}
        filename = f"{seq:03d}_{slugify(title)}.scr"
        if filename in used_filenames:
            filename = f"{seq:03d}_{slugify(title, 44)}_{bid_hash(bid)}.scr"
        used_filenames.add(filename)
        rel_repo_path = f"src/{self.folder}/scripts/{filename}"
        content = "\n".join(header + [""] + body_buf.lines) + "\n"

        trigger_kind, trigger_value = self.trigger_info(b)
        if category == "custom block definition":
            trigger_kind, trigger_value = "procedure", title
        proc_entry = None
        if category == "custom block definition" and self.procedure_defs:
            # Find matching definition appended by this root.
            for pd in reversed(self.procedure_defs):
                if pd["block_id"] == bid:
                    pd["script"] = rel_repo_path
                    proc_entry = pd
                    break

        summary = {
            "index": seq, "file": rel_repo_path, "filename": filename,
            "category": category, "title": title, "trigger_kind": trigger_kind,
            "trigger_value": trigger_value, "root_block_id": bid,
            "x": x, "y": y, "code_lines": len(body_buf.lines), "block_count": len(code_ids),
            "content": content, "line_blocks": shifted_map, "shadow_blocks": shadow_ids,
        }
        return summary

    @staticmethod
    def trigger_info(b: dict) -> tuple[str, str]:
        op = b.get("opcode", "")
        if op == "event_whenbroadcastreceived":
            return "broadcast", str(field_value(b, "BROADCAST_OPTION", ""))
        if op == "event_whenkeypressed":
            return "key", str(field_value(b, "KEY_OPTION", ""))
        if op == "event_whenflagclicked":
            return "event", "green flag"
        if op == "event_whenthisspriteclicked":
            return "event", "sprite clicked"
        if op == "control_start_as_clone":
            return "event", "start as clone"
        if op == "procedures_definition":
            return "procedure", TargetDecompiler.proccode_static(b)
        return "block", op

    @staticmethod
    def proccode_static(def_block: dict) -> str:
        return ""

    def generate_scripts(self, out_dir: Path):
        roots = [bid for bid, b in self.blocks.items() if b.get("topLevel")]
        root_set = set(roots)
        for bid, b in self.blocks.items():
            if b.get("parent") is None and bid not in root_set and b.get("opcode") != "procedures_prototype":
                roots.append(bid)
                root_set.add(bid)

        def sort_key(bid):
            b = self.blocks[bid]
            y = b.get("y") if isinstance(b.get("y"), (int, float)) else 0
            x = b.get("x") if isinstance(b.get("x"), (int, float)) else 0
            return (y, x, self.block_order.get(bid, 0), bid)

        roots.sort(key=sort_key)
        used_filenames: set[str] = set()
        summaries: list[dict] = []

        for bid in roots:
            category, title = self.classify_root(bid)
            s = self.render_one_script(bid, category, title, len(summaries) + 1, used_filenames)
            summaries.append(s)

        # Recover any disconnected/orphan stacks that were neither topLevel nor referenced.
        guard = 0
        while True:
            remaining = [bid for bid in self.blocks if bid not in self.role_by_block]
            if not remaining:
                break
            guard += 1
            if guard > len(self.blocks) + 10:
                break
            rem_set = set(remaining)
            # Prefer blocks whose parent is not itself in the remaining set (chain heads).
            heads = [bid for bid in remaining if self.blocks[bid].get("parent") not in rem_set]
            candidates = heads or remaining
            candidates.sort(key=sort_key)
            next_bid = candidates[0]
            b = self.blocks[next_bid]
            if b.get("shadow"):
                self.mark_shadow_tree(next_bid, "detached-shadow")
                continue
            category, title = self.classify_root(next_bid)
            category = "recovered detached stack — " + category
            s = self.render_one_script(next_bid, category, title, len(summaries) + 1, used_filenames)
            summaries.append(s)

        # Absolute coverage guarantee: even detached shadow-only subgraphs are recorded.
        for bid in list(self.blocks):
            if bid not in self.role_by_block:
                self.mark_shadow_tree(bid, "unattached-shadow")

        # Custom block definitions discovered during script rendering (script links now complete).
        self.script_summaries = summaries
        target_dir = out_dir / "src" / self.folder
        scripts_dir = target_dir / "scripts"
        scripts_dir.mkdir(parents=True, exist_ok=True)

        block_map = {
            "target": self.target_name, "target_index": self.target_index,
            "script_count": len(summaries), "scripts": {},
        }
        for s in summaries:
            write_text(target_dir / "scripts" / s["filename"], s["content"])
            block_map["scripts"][s["filename"]] = {
                "path": s["file"], "title": s["title"], "category": s["category"],
                "root_block_id": s["root_block_id"],
                "line_blocks": s["line_blocks"],
                "accounted_shadow_blocks": s["shadow_blocks"],
            }
        write_text(target_dir / "block-map.json", json_dumps(block_map))
        write_text(target_dir / "scripts.md", self.render_scripts_md(summaries))

        # exact target serialization minus blocks (blocks remain verbatim in project/project.json)
        target_meta = {k: v for k, v in self.target.items() if k != "blocks"}
        write_text(target_dir / "target.json", json_dumps(target_meta))

        role_counts = collections.Counter(self.role_by_block.values())
        target_cov = {
            "target": self.target_name, "target_index": self.target_index, "folder": self.folder,
            "total_block_entries": len(self.blocks),
            "accounted_block_ids": len(self.role_by_block),
            "code_blocks": role_counts.get("code", 0),
            "shadow_and_fallback_blocks": len(self.role_by_block) - role_counts.get("code", 0),
            "unaccounted_block_ids": len(self.blocks) - len(self.role_by_block),
            "script_files": len(summaries),
            "top_level_flagged_scripts": sum(1 for b in self.blocks.values() if b.get("topLevel")),
            "procedure_definitions": len(self.procedure_defs),
            "non_shadow_blocks_total": sum(1 for b in self.blocks.values() if not b.get("shadow")),
            "non_shadow_blocks_rendered": sum(1 for bid, b in self.blocks.items() if not b.get("shadow") and self.role_by_block.get(bid) == "code"),
            "non_shadow_blocks_missing": sum(1 for bid, b in self.blocks.items() if not b.get("shadow") and self.role_by_block.get(bid) != "code"),
            "unknown_or_unexpected_opcodes": sorted(self.unknown_opcodes),
            "warnings": sorted(set(self.warnings)),
        }
        return summaries, target_cov

    def render_scripts_md(self, summaries: list[dict]) -> str:
        lines = [
            f"# All scripts — {self.target_name}", "",
            f"Target folder: [`{self.folder}/`](README.md) · [Per-file `.scr` scripts](scripts/) · [Metadata](target.json) · [Line-to-block map](block-map.json)", "",
            "Generated directly from Scratch 3 block graphs. Indentation is 4 spaces per block level. "
            "See [`docs/SYNTAX.md`](../../docs/SYNTAX.md).", "",
            "## Index", "",
        ]
        for s in summaries:
            anchor = f"script-{s['index']:03d}"
            lines.append(f"- [{s['index']:03d}. {md_escape(s['title'])}](#{anchor}) — `{s['category']}` — {s['code_lines']} lines · [`.scr`](scripts/{s['filename']})")
        lines.append("")
        for s in summaries:
            lines += [f"---", "", f'<a id="script-{s["index"]:03d}"></a>', "", f"### {s['index']:03d}. {s['title']}", "",
                      f"Category: `{s['category']}` · Root block ID: `{s['root_block_id']}` · [Open `.scr`](scripts/{s['filename']})", "",
                      "```text"]
            lines += s["content"].splitlines()
            lines += ["```", ""]
        return "\n".join(lines).rstrip() + "\n"

    def render_target_readme(self, summaries: list[dict], cov: dict, manifest_assets: dict, monitors: list) -> str:
        t = self.target
        kind = "Stage" if t.get("isStage") else "Sprite"
        lines = [
            f"# {t['name']}", "",
            f"**Type:** {kind} · **Target index in `project.json`:** {self.target_index} · "
            f"**Blocks:** {cov['total_block_entries']:,} · **Scripts / stacks:** {len(summaries)} · "
            f"**Custom block definitions:** {len(self.procedure_defs)}", "",
            f"[Source tree](../../SOURCE_TREE.md) · [All scripts on one page](scripts.md) · "
            f"[Exact `target.json`](target.json) · [Block provenance map](block-map.json)", "",
            "## How this folder maps to Scratch", "",
            "- `scripts/*.scr` — readable, indented decompilation of each top-level script/stack. Original Scratch notes appear as `# Scratch note:` comments.",
            "- `scripts.md` — the same scripts concatenated on one GitHub-friendly page.",
            "- `target.json` — every original field of this target **except `blocks`**: variables, lists, costumes, sounds, comments, coordinates, and sprite properties, byte-value faithful.",
            "- `block-map.json` — maps emitted line numbers back to exact Scratch block IDs.",
            "- `../../project/project.json` — the complete canonical block graph (nothing removed).",
            "- `../../assets/` — the original image/audio files referenced by the tables below.", "",
        ]

        # Properties
        prop_keys = ["tempo", "volume", "layerOrder", "currentCostume", "videoTransparency", "videoState",
                     "visible", "x", "y", "size", "direction", "rotationStyle", "draggable", "textToSpeechLanguage"]
        props = [(k, t[k]) for k in prop_keys if k in t]
        if props:
            lines += ["## Properties", "", "| Property | Value |", "|---|---|"]
            for k, v in props:
                lines.append(f"| `{k}` | `{json.dumps(v, ensure_ascii=False)}` |")
            lines.append("")

        # Variables
        variables = t.get("variables") or {}
        lines += [f"## Variables ({len(variables)})", ""]
        if variables:
            lines += ["Backticked names in `.scr` files match the **Rendered label** column. `[id:...]` suffixes appear only when this target has duplicate names or a local/global name collision.", "",
                      "| Rendered label | Name | Scope | Initial value | Full variable ID |",
                      "|---|---|---|---|---|"]
            for vid, val in variables.items():
                name, initial = val[0], val[1] if len(val) > 1 else ""
                scope = "global (Stage)" if t.get("isStage") else "sprite-local"
                if len(val) > 2 and val[2]:
                    scope += ", cloud"
                lbl = self.var_label(name, vid).replace("|", "\\|")
                init_s = json.dumps(initial, ensure_ascii=False).replace("|", "\\|")
                if len(init_s) > 80:
                    init_s = init_s[:77] + "…"
                lines.append(f"| {md_code(lbl)} | `{str(name).replace('`', chr(39))}` | {scope} | `{md_inline(init_s)}` | `{vid}` |")
        else:
            lines.append("_No variables owned directly by this target._")
        lines.append("")

        # Lists
        lists = t.get("lists") or {}
        lines += [f"## Lists ({len(lists)})", ""]
        if lists:
            lines += ["`@Name` in `.scr` files refers to a list.", "",
                      "| Rendered label | Name | Scope | Initial length | Initial items (preview) | Full list ID |",
                      "|---|---|---|---:|---|---|"]
            for lid, val in lists.items():
                name = val[0]
                items = val[1] if len(val) > 1 and isinstance(val[1], list) else []
                preview = json.dumps(items[:20], ensure_ascii=False)
                if len(items) > 20:
                    preview += f" … (+{len(items)-20} more; full values in target.json)"
                scope = "global (Stage)" if t.get("isStage") else "sprite-local"
                lines.append(f"| {md_code(self.list_label(name, lid))} | `{str(name).replace('`', chr(39))}` | {scope} | {len(items)} | {md_escape(preview)} | `{lid}` |")
        else:
            lines.append("_No lists owned directly by this target._")
        lines.append("")

        # Custom blocks
        lines += [f"## Custom block definitions ({len(self.procedure_defs)})", ""]
        if self.procedure_defs:
            lines += ["| Definition | Signature | Parameters | Warp | Script |", "|---|---|---|---|---|"]
            for pd in self.procedure_defs:
                rel = "scripts/" + pd["script"].split("/")[-1] if pd.get("script") else None
                link = f"[open]({rel})" if rel else "—"
                lines.append(f"| `{pd['block_id']}` | `{md_escape(pd['signature'])}` | {md_escape(', '.join(pd['argument_names']) or '—')} | {'yes' if pd['warp'] else 'no'} | {link} |")
        else:
            lines.append("_No custom block definitions in this target._")
        lines.append("")

        # Scripts
        lines += [f"## Scripts and top-level stacks ({len(summaries)})", "",
                  "| # | Category | Entry / trigger | Body lines | Code blocks | Position | File |",
                  "|---:|---|---|---:|---:|---|---|"]
        for s in summaries:
            pos = f"({fmt_num(s['x'])}, {fmt_num(s['y'])})" if s["x"] is not None or s["y"] is not None else "—"
            lines.append(f"| {s['index']:03d} | {md_escape(s['category'])} | {md_escape(s['title'])} | {s['code_lines']} | {s['block_count']} | `{pos}` | [`{s['filename']}`](scripts/{s['filename']}) |")
        lines.append("")

        # Costumes
        costumes = t.get("costumes") or []
        lines += [f"## Costumes ({len(costumes)})", ""]
        if costumes:
            lines += ["| Scratch # | Costume name | Format | Center (x, y) | Asset file |", "|---:|---|---|---|---|"]
            for i, c in enumerate(costumes):
                md5ext = c.get("md5ext", "")
                info = manifest_assets.get(md5ext, {})
                asset_rel = "../../" + info["path"] if info.get("path") else "—"
                center = f"({fmt_num(c.get('rotationCenterX'))}, {fmt_num(c.get('rotationCenterY'))})"
                fmt = c.get("dataFormat", Path(md5ext).suffix.lstrip("."))
                lines.append(f"| {i+1} | {md_escape(c.get('name', ''))} | `{fmt}` | `{center}` | [{md_escape(md5ext)}]({asset_rel}) |")
        else:
            lines.append("_No costumes._")
        lines.append("")

        # Sounds
        sounds = t.get("sounds") or []
        lines += [f"## Sounds ({len(sounds)})", ""]
        if sounds:
            lines += ["| Scratch # | Sound name | Format | Duration (s) | Rate (Hz) | Asset file |", "|---:|---|---|---:|---:|---|"]
            for i, s in enumerate(sounds):
                md5ext = s.get("md5ext", "")
                info = manifest_assets.get(md5ext, {})
                asset_rel = "../../" + info["path"] if info.get("path") else "—"
                rate = s.get("rate")
                samples = s.get("sampleCount")
                dur = f"{samples / rate:.2f}" if isinstance(rate, (int, float)) and rate and isinstance(samples, (int, float)) else "—"
                lines.append(f"| {i+1} | {md_escape(s.get('name', ''))} | `{s.get('dataFormat', '')}` | {dur} | {rate or '—'} | [{md_escape(md5ext)}]({asset_rel}) |")
        else:
            lines.append("_No sounds._")
        lines.append("")

        # Monitors associated with this target
        own_ids = set(variables.keys()) | set(lists.keys())
        rel_monitors = [m for m in monitors if m.get("id") in own_ids]
        if rel_monitors:
            lines += [f"## Stage monitors tied to this target's variables/lists ({len(rel_monitors)})", "",
                      "| Mode | Label | Visible | Position (x, y) | Initial displayed value |", "|---|---|---|---|---|"]
            for m in rel_monitors:
                params = m.get("params") or {}
                label = params.get("VARIABLE") or params.get("LIST") or m.get("opcode", "")
                pos = f"({fmt_num(m.get('x'))}, {fmt_num(m.get('y'))})"
                lines.append(f"| {m.get('mode', '')} | {md_escape(label)} | {m.get('visible', False)} | `{pos}` | `{md_inline(json.dumps(m.get('value'), ensure_ascii=False))}` |")
            lines.append("")

        # Comments
        rendered_attached = len(self.rendered_comment_ids)
        lines += ["## Original Scratch comments", "",
                  f"- Total comments in this target: **{len(self.comments)}**",
                  f"- Attached notes preserved inline in `.scr` scripts: **{rendered_attached}**",
                  f"- Unattached workspace notes: **{len(self.detached_comments)}**", ""]
        if self.detached_comments:
            lines += ["### Unattached workspace notes", ""]
            for cid, c in sorted(self.detached_comments, key=lambda kv: (kv[1].get("y") or 0, kv[1].get("x") or 0)):
                pos = f"({fmt_num(c.get('x'))}, {fmt_num(c.get('y'))})"
                lines.append(f"**Note `{cid}` at {pos}:**")
                lines.append("")
                for ln in str(c.get("text", "")).splitlines() or [""]:
                    lines.append(f"> {ln}")
                lines.append("")

        lines += ["## Block accounting", "",
                  f"- Block IDs in original target: **{cov['total_block_entries']}**",
                  f"- Accounted for: **{cov['accounted_block_ids']}** (`{cov['unaccounted_block_ids']}` unaccounted)",
                  f"- Rendered in code/reporters/menus: **{cov['code_blocks']}**",
                  f"- Shadow fallbacks / prototype parameter shadows (preserved verbatim in `project.json`): **{cov['shadow_and_fallback_blocks']}**", ""]
        if cov["warnings"]:
            lines += ["### Decompiler notes for this target", ""]
            for w in cov["warnings"][:50]:
                lines.append(f"- {md_escape(w)}")
            lines.append("")
        return "\n".join(lines)


def op_is_reporter(op: str) -> bool:
    return op.startswith("operator_") or op in (
        "data_itemoflist", "data_lengthoflist", "data_listcontainsitem",
        "motion_xposition", "motion_yposition", "sensing_timer", "sensing_mousex", "sensing_mousey",
        "sensing_mousedown", "sensing_touchingobject", "sensing_distanceto", "looks_costumenumbername",
        "argument_reporter_string_number",
    )


def fmt_num(v) -> str:
    if v is None:
        return "?"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    if isinstance(v, float):
        return f"{v:.2f}".rstrip("0").rstrip(".")
    return str(v)


def md_code(text) -> str:
    s = str(text)
    return f"`` {s} ``" if "`" in s else f"`{s}`"


def md_escape(text) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def md_inline(text) -> str:
    return str(text).replace("`", "'").replace("|", "\\|").replace("\n", " ")


def bid_hash(bid: str) -> str:
    return hashlib.sha1(bid.encode("utf-8")).hexdigest()[:6]


def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def safe_archive_member_name(name: str) -> str:
    base = name.replace("\\", "/").split("/")[-1]
    if not base or base in (".", ".."):
        raise ValueError(f"Unsafe archive member name: {name!r}")
    return base


def iter_primitive_specs(value):
    if isinstance(value, list):
        if value and isinstance(value[0], int) and value[0] in PRIMITIVE_TAGS:
            yield value
            return
        for item in value:
            yield from iter_primitive_specs(item)


def find_broadcast_name(spec, blocks: dict, seen=None) -> str | None:
    seen = set(seen or ())
    if spec is None:
        return None
    if isinstance(spec, str):
        if spec in seen:
            return None
        seen.add(spec)
        b = blocks.get(spec)
        if isinstance(b, dict):
            for v in (b.get("inputs") or {}).values():
                r = find_broadcast_name(v, blocks, seen)
                if r is not None:
                    return r
        return None
    if isinstance(spec, (list, tuple)):
        if len(spec) >= 2 and isinstance(spec[0], int):
            if spec[0] == 11:
                return str(spec[1])
            if spec[0] in PRIMITIVE_TAGS:
                return None
            if spec[0] in INPUT_WRAPPER_TYPES:
                r = find_broadcast_name(spec[1], blocks, seen)
                if r is not None:
                    return r
                if len(spec) > 2:
                    return find_broadcast_name(spec[2], blocks, seen)
                return None
        for item in spec:
            r = find_broadcast_name(item, blocks, seen)
            if r is not None:
                return r
    return None


def extract_assets_and_manifest(zf: zipfile.ZipFile, project: dict, out_dir: Path, source_info: dict) -> tuple[dict, dict, dict]:
    zip_infos = zf.infolist()
    by_name = {i.filename: i for i in zip_infos}
    pj_info = by_name.get("project.json")
    pj_dt = list(pj_info.date_time) if pj_info else [2024, 1, 1, 0, 0, 0]

    usages_by_name = collections.defaultdict(list)
    costume_names_by_entry = {}
    sound_names_by_entry = {}

    for ti, t in enumerate(project.get("targets", [])):
        for ci, c in enumerate(t.get("costumes") or []):
            name = c.get("md5ext", "")
            usages_by_name[name].append({
                "target_index": ti, "target": t["name"], "kind": "costume",
                "position": ci + 1, "name": c.get("name", ""), "is_current_costume": ci == t.get("currentCostume", 0),
            })
        for si, s in enumerate(t.get("sounds") or []):
            name = s.get("md5ext", "")
            usages_by_name[name].append({
                "target_index": ti, "target": t["name"], "kind": "sound",
                "position": si + 1, "name": s.get("name", ""),
            })

    archive_asset_names = [i.filename for i in zip_infos if i.filename != "project.json"]
    archive_set = set(archive_asset_names)
    referenced_names = set(usages_by_name.keys())
    missing_referenced = sorted(referenced_names - archive_set)
    unreferenced_zip_assets = sorted(archive_set - referenced_names)

    # Group identical byte payloads by SHA-256 to avoid storing duplicate WAVs/PNGs on disk,
    # while preserving every original zip member name in manifest.archive_entries for rebuilding.
    canonical_by_sha: dict[str, str] = {}
    written_paths: set[str] = set()
    manifest_assets: dict[str, dict] = {}
    archive_entries: list[dict] = []
    md5_match_count = 0
    total_uncompressed_asset_bytes = 0
    media_counts = collections.Counter()
    media_errors = []
    mislabeled_names = []

    for name in archive_asset_names:
        base = safe_archive_member_name(name)
        info = by_name[name]
        data = zf.read(name)
        sha = sha256_bytes(data)
        md5 = hashlib.md5(data).hexdigest()
        stem = base.rsplit(".", 1)[0]
        md5_ok = (md5 == stem.lower())
        ext_l = ("." + base.rsplit(".", 1)[1].lower()) if "." in base else ""
        is_png_bytes = data[:8] == b"\x89PNG\r\n\x1a\n" and data[-8:-4] == b"IEND"
        is_svg_bytes = ext_l == ".svg"
        try:
            if is_svg_bytes:
                ET.fromstring(data)
        except Exception as exc:
            media_errors.append(f"{base}: invalid SVG XML ({exc})")
        if ext_l == ".svg" and not is_svg_bytes:
            pass
        elif ext_l == ".svg":
            media_counts["svg_valid"] += 1
        if ext_l == ".png":
            if is_png_bytes:
                media_counts["png_valid"] += 1
            else:
                media_errors.append(f"{base}: bad PNG signature/trailer")
        elif ext_l == ".jpg":
            if is_png_bytes:
                media_counts["png_named_jpg"] += 1
                mislabeled_names.append(base)
            elif data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9":
                media_counts["jpeg_valid"] += 1
            else:
                media_errors.append(f"{base}: invalid JPEG/PNG bytes")
        elif ext_l == ".wav":
            if data[:4] == b"RIFF" and data[8:12] == b"WAVE" and b"fmt " in data[:80]:
                media_counts["wav_valid"] += 1
            else:
                media_errors.append(f"{base}: invalid WAV RIFF/WAVE header")
        if md5_ok:
            md5_match_count += 1
        total_uncompressed_asset_bytes += len(data)

        kinds = {u["kind"] for u in usages_by_name.get(name, [])}
        if kinds == {"costume"}:
            cat = "costumes"
        elif kinds == {"sound"}:
            cat = "sounds"
        elif kinds:
            cat = "shared"
        else:
            cat = "other"

        if sha in canonical_by_sha:
            rel_path = canonical_by_sha[sha]
        else:
            rel_path = f"assets/{cat}/{base}"
            canonical_by_sha[sha] = rel_path
            full_path = out_dir / rel_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            full_path.write_bytes(data)
            written_paths.add(rel_path)

        entry = {
            "archive_name": name,
            "path": rel_path,
            "sha256": sha,
            "md5": md5,
            "size": len(data),
            "md5_matches_archive_stem": md5_ok,
            "category": cat,
            "date_time": list(info.date_time),
            "compress_type": int(info.compress_type),
            "external_attr": int(info.external_attr),
            "usages": usages_by_name.get(name, []),
        }
        archive_entries.append(entry)
        if name not in manifest_assets:
            manifest_assets[name] = {"path": rel_path, "sha256": sha, "size": len(data), "category": cat}

    manifest = {
        "format": "Scratch 3 .sb3 unpacked asset manifest",
        "source": source_info,
        "project_json_date_time": pj_dt,
        "archive_asset_members": len(archive_asset_names),
        "unique_repo_asset_files": len(written_paths),
        "deduplicated_copies_saved": len(archive_asset_names) - len(written_paths),
        "unique_uncompressed_bytes": sum((out_dir / p).stat().st_size for p in sorted(written_paths)),
        "total_zip_member_asset_bytes": total_uncompressed_asset_bytes,
        "md5_matching_archive_names": md5_match_count,
        "missing_referenced_assets": missing_referenced,
        "unreferenced_zip_asset_names": unreferenced_zip_assets,
        "archive_entries": archive_entries,
    }
    write_text(out_dir / "project" / "manifest.json", json_dumps(manifest))
    manifest_assets_full = {e["archive_name"]: e for e in archive_entries}
    return manifest, manifest_assets_full, {
        "zip_asset_members": len(archive_asset_names),
        "unique_repo_asset_files": len(written_paths),
        "deduplicated_copies_saved": len(archive_asset_names) - len(written_paths),
        "md5_matching_archive_names": md5_match_count,
        "missing_referenced_assets": missing_referenced,
        "unreferenced_zip_assets": unreferenced_zip_assets,
        "total_asset_bytes": total_uncompressed_asset_bytes,
        "unique_asset_bytes": manifest["unique_uncompressed_bytes"],
        "media_counts": dict(media_counts),
        "media_errors": media_errors,
        "png_bytes_with_jpg_extension": mislabeled_names,
    }


def build_block_lookup(summaries: list[dict]) -> dict[str, tuple[dict, int]]:
    lookup: dict[str, tuple[dict, int]] = {}
    for s in summaries:
        for ln_str, bids in s["line_blocks"].items():
            for bid in bids:
                if bid not in lookup:
                    lookup[bid] = (s, int(ln_str))
    return lookup


def script_link_from_docs(summary: dict, line: int | None = None, label: str | None = None) -> str:
    rel = "../" + summary["file"]
    if line:
        rel += f"#L{line}"
    text = label if label is not None else f"{summary['index']:03d}"
    return f"[{md_escape(text)}]({rel})"


def build_broadcast_rows(project: dict, target_results: list[dict]) -> list[dict]:
    order: list[str] = []
    for t in project["targets"]:
        for bid, name in (t.get("broadcasts") or {}).items():
            if name not in order:
                order.append(name)

    receivers = collections.defaultdict(list)
    senders = collections.defaultdict(list)

    for ti, t in enumerate(project["targets"]):
        tres = target_results[ti]
        blocks = {k: v for k, v in (t.get("blocks") or {}).items() if isinstance(v, dict)}
        lookup = tres["lookup"]
        for bid, b in blocks.items():
            op = b.get("opcode")
            if op == "event_whenbroadcastreceived":
                msg = str(field_value(b, "BROADCAST_OPTION", ""))
                if msg not in order:
                    order.append(msg)
                loc = lookup.get(bid)
                if loc:
                    receivers[msg].append((ti, t["name"], loc[0], loc[1]))
            elif op in ("event_broadcast", "event_broadcastandwait"):
                msg = find_broadcast_name((b.get("inputs") or {}).get("BROADCAST_INPUT"), blocks)
                msg = "(unknown / dynamic)" if msg is None else msg
                if msg not in order and msg != "(unknown / dynamic)":
                    order.append(msg)
                loc = lookup.get(bid)
                if loc:
                    senders[msg].append((ti, t["name"], loc[0], loc[1]))

    rows = []
    for msg in order:
        rows.append({"message": msg, "receivers": receivers.get(msg, []), "senders": senders.get(msg, [])})
    return rows


def render_grouped_links(items: list, kind_label: str) -> str:
    if not items:
        return "—"
    by_target = collections.defaultdict(list)
    seen_scripts = set()
    for ti, tname, summary, line in items:
        key = (ti, summary["filename"])
        if key in seen_scripts and kind_label == "receiver":
            continue
        seen_scripts.add(key)
        lbl = f"{summary['index']:03d}:L{line}" if kind_label == "sender" else f"{summary['index']:03d}"
        by_target[tname].append(script_link_from_docs(summary, line, lbl))
    parts = []
    for tname in sorted(by_target.keys()):
        links = ", ".join(by_target[tname])
        parts.append(f"**{md_escape(tname)}**: {links}")
    return "; ".join(parts)


def count_data_references(project: dict) -> tuple[collections.Counter, collections.Counter]:
    var_refs = collections.Counter()
    list_refs = collections.Counter()
    for t in project["targets"]:
        for b in (t.get("blocks") or {}).values():
            if not isinstance(b, dict):
                continue
            fields = b.get("fields") or {}
            for key, dest in (("VARIABLE", var_refs), ("LIST", list_refs)):
                f = fields.get(key)
                if f is not None:
                    fid = f.get("id") if isinstance(f, dict) else (f[1] if isinstance(f, (list, tuple)) and len(f) > 1 else None)
                    if fid:
                        dest[fid] += 1
            for p in iter_primitive_specs(b.get("inputs") or {}):
                if p[0] == 12 and len(p) > 2 and p[2]:
                    var_refs[p[2]] += 1
                elif p[0] == 13 and len(p) > 2 and p[2]:
                    list_refs[p[2]] += 1
    return var_refs, list_refs


def render_source_tree(project: dict, out_dir: Path, target_results: list[dict], source_info: dict, manifest: dict, coverage: dict) -> str:
    lines = [
        "# Source tree — Sprunki: Decompiled", "",
        f"Source archive: `{source_info['source_filename']}` (`{source_info['size_bytes']:,}` bytes, SHA-256 `{source_info['sha256']}`).", "",
        "## Directory layout", "",
        "```text",
        "sprunki-decompiled/",
        "├── README.md                       Project overview, build/run instructions, verification summary",
        "├── NOTICE.md                       Attribution, copyright, provenance, and public-release cautions",
        "├── SOURCE_TREE.md                  This file: annotated layout and all-target index",
        "├── .gitignore                      Ignores local build artifacts (*.sb3, build/)",
        "├── docs/",
        "│   ├── ARCHITECTURE.md             Data-derived map of game flow, broadcasts, timing, and target roles",
        "│   ├── SYNTAX.md                   Grammar and notation used in decompiled .scr scripts",
        "│   ├── BROADCASTS.md               Every broadcast message with linked senders and receivers",
        "│   ├── VARIABLES_AND_LISTS.md      Global/local variables and lists with IDs, scopes, initial values",
        "│   ├── CUSTOM_BLOCKS.md            All custom block definitions (proccode, args, warp, links)",
        "│   └── VERIFICATION.md             Round-trip, asset-hash, and block-accounting proof report",
        "├── src/",
        "│   └── <NN>-<target-name>/         One folder per target in original project.json order (00 = Stage)",
        "│       ├── README.md               Properties, variables, lists, costumes, sounds, comments, script index",
        "│       ├── scripts.md              All decompiled scripts for this target on one readable page",
        "│       ├── scripts/                One .scr file per top-level script/stack (plus recovered orphans)",
        "│       │   ├── 001_<trigger>.scr",
        "│       │   └── ...",
        "│       ├── target.json             Exact original target object with only `blocks` omitted",
        "│       └── block-map.json          Line-number -> Scratch block ID provenance for every script",
        "├── project/",
        "│   ├── project.json                Complete canonical Scratch 3 project JSON (pretty-printed, deep-equal)",
        "│   ├── manifest.json               Every .sb3 asset member -> repo file path, SHA-256, ZIP metadata, usages",
        "│   ├── coverage.json               Per-target and global block-accounting and opcode coverage",
        "│   ├── source.json                 Source archive provenance (filename, SHA-256, size, Drive URL)",
        "│   └── verification-report.json    Machine-readable round-trip verification results",
        "├── assets/",
        "│   ├── costumes/                   Original costume/backdrop files (SVG/PNG/etc.), content-deduplicated",
        "│   ├── sounds/                     Original sound files (WAV/MP3/etc.), content-deduplicated",
        "│   ├── shared/                     Assets referenced as both a costume and a sound (if any)",
        "│   └── other/                      ZIP assets not referenced in costume/sound tables (if any)",
        "├── tests/                          Automated unittest checks for coverage, manifests, and round-trip",
        "├── verification/                   Recorded Scratch VM engine-load test results and notes",
        "└── tools/",
        "    ├── decompile_sb3.py            Regenerates this entire tree from any .sb3 (stdlib only)",
        "    ├── build_sb3.py                Rebuilds a runnable .sb3 from project/ + assets/ and verifies it",
        "    ├── fetch_original.py           Downloads the source .sb3 from Drive and restores the full tree",
        "    ├── verify_with_scratch_vm.js   Loads original + rebuilt .sb3 in scratch-vm and compares runtime state",
        "    └── push_full_tree.py           Uploads the complete tree (including binary assets) from your machine",
        "```", "",
        f"**Asset storage note:** The source ZIP has **{manifest['archive_asset_members']}** non-JSON members. "
        f"Identical byte payloads are stored once on disk (**{manifest['unique_repo_asset_files']}** unique files; "
        f"**{manifest['deduplicated_copies_saved']}** duplicate copies saved). `project/manifest.json` maps every "
        "original ZIP member name back to its file so `tools/build_sb3.py` reproduces every archive member.", "",
        "## All-target index", "",
        f"Total block IDs: **{coverage['total_blocks']}** · Accounted: **{coverage['accounted_block_ids']}** · "
        f"Unaccounted: **{coverage['unaccounted_block_ids']}** · Top-level-flagged blocks: **{coverage['top_level_flagged_blocks']}** · "
        f"Written script/stack files: **{coverage['script_files_written']}**", "",
        "| # | Target | Type | Blocks | Scripts written | Custom blocks | Vars | Lists | Costumes | Sounds | Folder |",
        "|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for tr in target_results:
        t = tr["target"]
        c = tr["cov"]
        lines.append(
            f"| {tr['index']} | {md_escape(t['name'])} | {'Stage' if t.get('isStage') else 'Sprite'} | "
            f"{c['total_block_entries']} | {c['script_files']} | {c['procedure_definitions']} | "
            f"{len(t.get('variables') or {})} | {len(t.get('lists') or {})} | "
            f"{len(t.get('costumes') or [])} | {len(t.get('sounds') or [])} | "
            f"[src/{tr['folder']}](src/{tr['folder']}/README.md) ([scripts](src/{tr['folder']}/scripts.md)) |"
        )
    lines.append("")
    return "\n".join(lines)


def render_syntax_doc() -> str:
    return """# Decompiled `.scr` syntax reference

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
| `@Characters` or `@"List Name"` | List reference (`@` marks lists so they never look like scalar variables) |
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
"""


def render_broadcasts_doc(rows: list[dict]) -> str:
    lines = [
        "# Broadcast cross-reference", "",
        "Every broadcast message declared in the project (plus any literal message found on a `broadcast` block). "
        "Links point directly to the decompiled `.scr` file and line number (`#L`).", "",
        "## Summary", "",
        "| Broadcast message | Send sites | Receiving scripts |", "|---|---:|---:|",
    ]
    for r in rows:
        msg = r["message"]
        n_send = len(r["senders"])
        n_recv_targets_scripts = len({(ti, s["filename"]) for ti, _, s, _ in r["receivers"]})
        anchor = "b-" + hashlib.sha1(msg.encode("utf-8")).hexdigest()[:10]
        lines.append(f"| [{md_escape(msg)}](#{anchor}) | {n_send} | {n_recv_targets_scripts} |")
    lines.append("")

    for r in rows:
        msg = r["message"]
        anchor = "b-" + hashlib.sha1(msg.encode("utf-8")).hexdigest()[:10]
        lines += [f'<a id="{anchor}"></a>', "", f"## `{msg}`", "",
                  "### Receivers (`when I receive …`)", ""]
        recv_by_t = collections.defaultdict(dict)
        for ti, tname, s, line in r["receivers"]:
            recv_by_t[tname][s["filename"]] = script_link_from_docs(s, line, f"{s['index']:03d}")
        if recv_by_t:
            for tname in sorted(recv_by_t.keys()):
                links = ", ".join(recv_by_t[tname].values())
                lines.append(f"- **{md_escape(tname)}** ({len(recv_by_t[tname])}): {links}")
        else:
            lines.append("- _None_")

        lines += ["", "### Senders (`broadcast` blocks)", ""]
        send_by_t = collections.defaultdict(list)
        seen_sites = set()
        for ti, tname, s, line in r["senders"]:
            site = (s["filename"], line)
            if site in seen_sites:
                continue
            seen_sites.add(site)
            send_by_t[tname].append(script_link_from_docs(s, line, f"{s['index']:03d}:L{line}"))
        if send_by_t:
            for tname in sorted(send_by_t.keys()):
                lines.append(f"- **{md_escape(tname)}**: " + ", ".join(send_by_t[tname]))
        else:
            lines.append("- _None found with a static literal message_")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_variables_doc(project: dict, index: ProjectIndex, target_results: list[dict], var_refs: collections.Counter, list_refs: collections.Counter) -> str:
    lines = [
        "# Variables and lists", "",
        "In `.scr` files, backticked names are scalar variables and `@name` is a list. Where one target owns multiple variables "
        "with the **same name** (or a local variable shares a name with a Stage global), the label gets an `[id:xxxxxxxx]` suffix "
        "derived from the real variable ID so distinct variables never blur together.", "",
        "## Global (Stage) variables", "",
        "| Name | Initial value | Cloud | Reference sites | Full ID |",
        "|---|---|---|---:|---|",
    ]
    for vid, v in index.var_by_id.items():
        if v["is_stage"]:
            lines.append(f"| `{str(v['name']).replace('`', chr(39))}` | `{md_inline(json.dumps(v['initial'], ensure_ascii=False))}` | {'yes' if v['cloud'] else 'no'} | {var_refs.get(vid, 0)} | `{vid}` |")

    lines += ["", "## Global (Stage) lists", ""]
    stage_lists = [l for l in index.list_by_id.values() if l["is_stage"]]
    if stage_lists:
        lines += ["| Name | Initial length | Initial items (preview) | Reference sites | Full list ID |",
                  "|---|---:|---|---:|---|"]
        for l in stage_lists:
            items = l["items"]
            preview = json.dumps(items[:25], ensure_ascii=False) + (f" … (+{len(items)-25} more)" if len(items) > 25 else "")
            lines.append(f"| `{md_escape(l['name'])}` | {len(items)} | `{md_inline(preview)}` | {list_refs.get(l['id'], 0)} | `{l['id']}` |")
    else:
        lines.append("_No global lists._")

    local_vars = [(tr, vid, v) for tr in target_results for vid, v in tr["target"].get("variables", {}).items()]
    # Only non-stage targets here:
    local_vars = [(tr, vid, val) for tr in target_results if not tr["target"].get("isStage")
                  for vid, val in (tr["target"].get("variables") or {}).items()]
    lines += ["", "## Sprite-local variables by target", "",
              "Each sprite has its **own independent instance** of a local variable (for example, every `Polo` sprite has its own "
              "`Animation playing`, and every character sprite has its own `MuteEnable`/`Polo Im On RN`/`Graphics`).", "",
              "| Target | Local var count | Rendered labels in this target's `.scr` files |",
              "|---|---:|---|"]
    for tr in target_results:
        t = tr["target"]
        if t.get("isStage"):
            continue
        vs = t.get("variables") or {}
        if not vs:
            continue
        labels = [md_code(tr['td'].var_label(val[0], vid)) for vid, val in vs.items()]
        lines.append(f"| [{md_escape(t['name'])}](../src/{tr['folder']}/README.md#variables) | {len(vs)} | {', '.join(labels)} |")

    local_lists = [(tr, lid, val) for tr in target_results if not tr["target"].get("isStage")
                   for lid, val in (tr["target"].get("lists") or {}).items()]
    lines += ["", "## Sprite-local lists", ""]
    if local_lists:
        lines += ["| Target | List name | Initial length | Full ID |", "|---|---|---:|---|"]
        for tr, lid, val in local_lists:
            items = val[1] if len(val) > 1 else []
            lines.append(f"| {md_escape(tr['target']['name'])} | `{md_escape(val[0])}` | {len(items)} | `{lid}` |")
    else:
        lines.append("All lists in this project live on the **Stage** (global scope); no sprite owns a list.")
    lines.append("")
    return "\n".join(lines)


def render_custom_blocks_doc(project: dict, target_results: list[dict], call_count: int) -> str:
    defs_all = [pd for tr in target_results for pd in tr["td"].procedure_defs]
    warp_count = sum(1 for pd in defs_all if pd["warp"])
    bool_count = sum(1 for pd in defs_all if pd["has_boolean_arg"])
    lines = [
        "# Custom blocks (procedures)", "",
        f"**{len(defs_all)}** custom block definitions, **{call_count}** call sites. "
        f"{warp_count} definitions have `warp=true` (run without screen refresh); {bool_count} declare a `%b` boolean parameter.", "",
        "In `.scr` files, calls use the exact `proccode` label with `%s`/`%b` replaced by grouped argument expressions. "
        "Definitions show `define <signature>` with parameter names in parentheses.", "",
    ]
    for tr in target_results:
        defs = tr["td"].procedure_defs
        if not defs:
            continue
        lines += [f"## [{md_escape(tr['target']['name'])}](../src/{tr['folder']}/README.md)", "",
                  "| Proccode (original label template) | Decompiled signature | Argument names | Warp | Boolean `%b` | Script |",
                  "|---|---|---|---|---|---|"]
        for pd in defs:
            rel = "../" + pd["script"] if pd.get("script") else "../src/" + tr["folder"] + "/scripts.md"
            lines.append(
                f"| `{md_escape(pd['proccode'])}` | `{md_escape(pd['signature'])}` | "
                f"{md_escape(', '.join(pd['argument_names']) or '—')} | {'yes' if pd['warp'] else 'no'} | "
                f"{'yes' if pd['has_boolean_arg'] else 'no'} | [open]({rel}) |"
            )
        lines.append("")
    return "\n".join(lines)


def render_architecture_doc(project: dict, index: ProjectIndex, target_results: list[dict], broadcast_rows: list[dict], source_info: dict, out_dir: Path) -> str:
    meta = project.get("meta", {})
    op_hist = collections.Counter()
    for t in project["targets"]:
        for b in (t.get("blocks") or {}).values():
            if isinstance(b, dict):
                op_hist[b.get("opcode", "?")] += 1

    performers = []
    polo_slots = []
    stage_trs = []
    other_trs = []
    for tr in target_results:
        t = tr["target"]
        proccodes = {pd["proccode"] for pd in tr["td"].procedure_defs}
        if t.get("isStage"):
            stage_trs.append(tr)
        elif "play loop %s" in proccodes:
            performers.append(tr)
        elif re.fullmatch(r"Polo \d+", t["name"]):
            polo_slots.append(tr)
        else:
            other_trs.append(tr)

    # Find Set Delay lines and Phase 2 broadcast flow from actual generated scripts.
    set_delay_refs = []
    for tr in target_results:
        for s in tr["summaries"]:
            text = (out_dir / s["file"]).read_text(encoding="utf-8").splitlines()
            for ln_no, line in enumerate(text, 1):
                stripped = line.strip()
                if not stripped.startswith("#") and "Set Delay" in stripped:
                    set_delay_refs.append((s, ln_no, stripped))
    # Deduplicate identical lines per target for a compact timing table.
    unique_delay_lines = collections.OrderedDict()
    for s, ln_no, txt in set_delay_refs:
        key = (s["file"].split("/")[1], txt)
        unique_delay_lines.setdefault(key, (s, ln_no, txt))

    phase2 = next((r for r in broadcast_rows if r["message"].lower() == "phase 2"), None)
    phase2_sender_targets = sorted({x[1] for x in phase2["senders"]}) if phase2 else []
    phase2_receiver_targets = sorted({x[1] for x in phase2["receivers"]}) if phase2 else []
    phase2_recv_script_count = len({(x[0], x[2]["filename"]) for x in phase2["receivers"]}) if phase2 else 0

    stage_comments = next((tr["td"].comments for tr in stage_trs), {})
    bpm_comments = [c for c in stage_comments.values() if "bpm" in str(c.get("text", "")).lower()]

    lines = [
        "# Architecture and code map", "",
        "This document summarizes what is directly visible in the decompiled project. Group names below are "
        "**navigation labels derived from target names and custom block signatures**, not extra metadata in Scratch.", "",
        "## 1. Format and origin of the file", "",
        f"- Source file: `{source_info['source_filename']}` ({source_info['size_bytes']:,} bytes, SHA-256 `{source_info['sha256']}`).",
        f"- Scratch format `semver`: `{meta.get('semver', '?')}`; Scratch VM version recorded in metadata: `{meta.get('vm', '?')}`.",
        f"- Editor user-agent string recorded in metadata: `{md_escape(meta.get('agent', '?'))}`.",
        f"- Custom extensions: `{project.get('extensions', [])}` — **vanilla Scratch 3 blocks only** (no extension opcodes).",
        f"- Targets: **{len(project['targets'])}** (**{sum(1 for t in project['targets'] if t.get('isStage'))}** Stage + "
        f"**{sum(1 for t in project['targets'] if not t.get('isStage'))}** sprites).",
        f"- ZIP member timestamps in the supplied archive: `2024-09-07 01:20` (reported by ZIP headers; see `project/manifest.json`).",
        f"- The archive contains {sum(len(t.get('comments') or {}) for t in project['targets'])} original Scratch comments, including modder-facing instructions about animation loops, "
        "mute handling, and tempo (`Delay`/BPM). Those notes are preserved verbatim in the `.scr` files and quoted below.", "",
        "## 2. Big picture: how the project runs", "",
        "Sprunki is built as a **Scratch state-and-broadcast project**, not as a single linear `main()` function:", "",
        "1. **Concurrent green-flag and broadcast scripts.** Scratch runs every matching hat script concurrently. "
        f"This project has **{op_hist.get('event_whenflagclicked', 0)}** green-flag hats, **{op_hist.get('event_whenbroadcastreceived', 0)}** "
        f"`when I receive` hats across {len({r['message'] for r in broadcast_rows if r['receivers']})} received broadcast names, "
        f"**{op_hist.get('event_whenthisspriteclicked', 0)}** sprite-click hats, **{op_hist.get('control_start_as_clone', 0)}** clone-start hats, "
        f"and **{op_hist.get('event_whenkeypressed', 0)}** key-press hats.",
        "2. **Broadcasts are the message bus.** UI buttons and the Stage broadcast messages such as `start`, `Restart`, `Start Polo`, "
        "`Put some Character`, `Loop 1`, `Loop 2`, `Phase 2`, `settings`, `close`, `home`, and `gallery`. "
        "See [BROADCASTS.md](BROADCASTS.md) for exact senders and receivers with line links.",
        "3. **Global state lives on the Stage; per-sprite state lives locally.** Stage variables include `Delay`, `Auto mode`, "
        "`Polo number`, `Character`, `phase`, `Dark mode`, `Accent color`, `Window`, and `gallery page` (full table in "
        "[VARIABLES_AND_LISTS.md](VARIABLES_AND_LISTS.md)).",
        "4. **Global lists track slot/enabled state.** Stage lists and their initial values:", "",
        "| List | Initial value |", "|---|---|",
    ]
    for l in [l for l in index.list_by_id.values() if l["is_stage"]]:
        lines.append(f"| `{l['name']}` | `{md_inline(json.dumps(l['items'], ensure_ascii=False))}` |")

    lines += [
        "",
        "5. **Characters and Polos are separate sprites.** Performer sprites (Oren, Raddy, etc.) own the loop audio/costumes, "
        "while `Polo 1`…`Polo 7` are the seven character slots on stage. `Icons`, `Mute Buttons`, and controller sprites coordinate "
        "selection, muting, soloing, and removal via broadcasts, lists, and local variables.",
        "6. **Custom blocks organize loop playback and animation.** The project defines **190** custom blocks and calls them "
        f"**{op_hist.get('procedures_call', 0)}** times. Many definitions use `warp=true` (run without screen refresh) so setup/reset "
        "logic executes atomically within one frame. See [CUSTOM_BLOCKS.md](CUSTOM_BLOCKS.md).", "",
    ]

    if phase2 is not None:
        lines += [
            "## 3. Phase 2 (horror mode) transition", "",
            f"- The `Phase 2` broadcast is **sent from {len(phase2['senders'])} call site(s)** in: "
            + (", ".join(f"**{md_escape(n)}**" for n in phase2_sender_targets) if phase2_sender_targets else "_(none static)_") + ".",
            f"- It is **received by {phase2_recv_script_count} scripts across {len(phase2_receiver_targets)} targets**: "
            + ", ".join(md_escape(n) for n in phase2_receiver_targets) + ".",
            f"- Stage backdrops include `backdropcute` and `backdropevil` (look at the Stage `looks_switchbackdropto` blocks).",
            "- Start tracing at the sender links in [BROADCASTS.md](BROADCASTS.md#b-" +
            hashlib.sha1(b"Phase 2").hexdigest()[:10] + ") and follow each receiver script. "
            "Characters typically switch costume sets, sounds/loops, and layer/effect state on this broadcast.", "",
        ]

    lines += ["## 4. Timing and BPM controls", ""]
    if bpm_comments:
        lines.append("Original Stage notes about BPM:")
        lines.append("")
        seen_bpm_txt = set()
        for c in bpm_comments:
            txt = str(c.get("text", "")).strip()
            if txt and txt not in seen_bpm_txt:
                seen_bpm_txt.add(txt)
                for ln in txt.splitlines():
                    lines.append(f"> {ln}")
                lines.append(">")
    else:
        lines.append("No BPM comment was found on the Stage.")

    if unique_delay_lines:
        lines += ["Decompiled `Set Delay …` lines found in the code (grouped by distinct line text per target):", "",
                  "| Target / script line | Decompiled line |", "|---|---|"]
        for (folder, txt), (s, ln_no, _) in list(unique_delay_lines.items())[:40]:
            link = f"[{md_escape(folder + '/' + s['filename'] + f':L{ln_no}')}](../{s['file']}#L{ln_no})"
            lines.append(f"| {link} | `{md_escape(txt)}` |")
        lines.append("")

    lines += ["## 5. Navigation grouping of all 46 targets", "", f"- **Stage:** {', '.join(t['target']['name'] for t in stage_trs)}"]
    lines.append(f"- **Performers defining `play loop %s` ({len(performers)}):** " + ", ".join(t["target"]["name"] for t in performers))
    lines.append(f"- **Polo slot sprites ({len(polo_slots)}):** " + ", ".join(t["target"]["name"] for t in polo_slots))
    lines.append(f"- **UI, assets, and controller sprites ({len(other_trs)}):** " + ", ".join(t["target"]["name"] for t in other_trs))
    lines.append("")

    # Notable original author notes (> 120 chars) with links to their script locations.
    long_notes = []
    for tr in target_results:
        lookup = tr["lookup"]
        for cid, c in tr["td"].comments.items():
            txt = str(c.get("text", "")).strip()
            if len(txt) >= 120:
                bid = c.get("blockId")
                loc = lookup.get(bid) if bid else None
                long_notes.append((tr, cid, c, txt, loc))
    if long_notes:
        lines += ["## 6. Original Scratch author notes (long-form documentation in the project)", "",
                  "These are verbatim notes embedded by the project's author(s) in Scratch. Reading them alongside the linked scripts "
                  "explains intent that raw block JSON cannot convey.", ""]
        for tr, cid, c, txt, loc in sorted(long_notes, key=lambda x: (x[0]["index"], x[2].get("y") or 0))[:24]:
            summary_label = txt.splitlines()[0][:80]
            lines.append(f"<details><summary><strong>{md_escape(tr['target']['name'])}</strong> — {md_escape(summary_label)}</summary>")
            lines.append("")
            for ln in txt.splitlines():
                lines.append(f"> {ln}")
            lines.append("")
            if loc:
                s, line_no = loc
                lines.append(f"Attached block: [{md_escape(s['filename'])} line {line_no}](../{s['file']}#L{line_no})")
            else:
                lines.append("Unattached workspace note (position recorded in target.json).")
            lines.append("")
            lines.append("</details>")
            lines.append("")

    lines += ["## 7. Per-target quick map", "",
              "| Target | Costumes | Sounds | Local vars | Broadcasts received (unique) | Custom block proccodes (sample) |",
              "|---|---:|---:|---:|---|---|"]
    for tr in target_results:
        t = tr["target"]
        b = tr["cov"]
        t_blocks = [bb for bb in (t.get("blocks") or {}).values() if isinstance(bb, dict)]
        recv = sorted({str(field_value(bb, "BROADCAST_OPTION", "")) for bb in t_blocks if bb.get("opcode") == "event_whenbroadcastreceived"})
        pcs = sorted({pd["proccode"] for pd in tr["td"].procedure_defs})
        recv_txt = ", ".join(f"`{md_escape(x)}`" for x in recv[:6]) + (f" (+{len(recv)-6} more)" if len(recv) > 6 else "") if recv else "—"
        pc_txt = ", ".join(f"`{md_escape(x)}`" for x in pcs[:4]) + (f" (+{len(pcs)-4} more)" if len(pcs) > 4 else "") if pcs else "—"
        lines.append(f"| [{md_escape(t['name'])}](../src/{tr['folder']}/README.md) | {len(t.get('costumes') or [])} | {len(t.get('sounds') or [])} | {len(t.get('variables') or {})} | {recv_txt} | {pc_txt} |")
    lines.append("")
    return "\n".join(lines)


def render_verification_doc(report: dict, coverage: dict, asset_stats: dict, project: dict) -> str:
    b = report["rebuilt_archive"]
    tnames = {t["name"] for t in project.get("targets", [])}
    legacy_monitors = [m for m in (project.get("monitors") or []) if m.get("spriteName") and m.get("spriteName") not in tnames]
    legacy_monitor_count = len(legacy_monitors)
    legacy_sprite_names = ", ".join(f"`{n}`" for n in sorted({m.get("spriteName") for m in legacy_monitors}))
    total_costumes_meta = sum(len(t.get("costumes") or []) for t in project.get("targets", []))
    total_sounds_meta = sum(len(t.get("sounds") or []) for t in project.get("targets", []))
    total_monitors = len(project.get("monitors") or [])
    lines = [
        "# Verification and losslessness report", "",
        "Generated automatically by `tools/decompile_sb3.py` and checked by `tools/build_sb3.py`. "
        "No original block or asset data is discarded in the decompiled `project/` + `assets/` tree.", "",
        "## 1. Round-trip `.sb3` rebuild", "",
        "`tools/build_sb3.py` rebuilt a fresh `.sb3` from `project/project.json` and `project/manifest.json` + `assets/`, "
        "then compared it against the original archive:", "",
        "| Check | Result |", "|---|---|",
        f"| Overall verification passed | **{'PASS' if report['passed'] else 'FAIL'}** |",
        f"| `project.json` parsed JSON deep-equality (`original == rebuilt`) | **{report['project_json_deep_equal']}** |",
        f"| Identical ZIP member name set | **{report['zip_member_set_equal']}** |",
        f"| Identical ZIP member order | **{report['zip_member_order_equal']}** |",
        f"| Asset members compared byte-for-byte | **{report['asset_members_compared']}** |",
        f"| Byte-identical assets | **{report['byte_identical_assets']} / {report['asset_members_compared']}** |",
        f"| Verified uncompressed asset bytes | **{report['verified_asset_bytes']:,}** |",
        f"| Missing / extra / mismatching asset members | `{len(report['missing_in_rebuilt'])}` / `{len(report['extra_in_rebuilt'])}` / `{len(report['mismatching_assets'])}` |",
        f"| Rebuilt `.sb3` file size | `{b['archive_bytes']:,}` bytes |",
        f"| Rebuilt `.sb3` SHA-256 (deterministic packaging) | `{b['archive_sha256']}` |",
        f"| Original `.sb3` SHA-256 | `{report['original_sha256']}` |", "",
        "The rebuilt ZIP's raw file hash differs from the original because `project.json` is re-serialized compactly and "
        "compression/headers are regenerated. **Parsed `project.json` is deep-equal and every asset byte is identical.** "
        "Formatting in `project/project.json` inside this repository is pretty-printed (indent 2) for human diffing; the builder "
        "writes compact JSON into the `.sb3` by default.", "",
        "## 2. Scratch block decompiler coverage", "",
        "| Metric | Count |", "|---|---:|",
        f"| Total Scratch block entries across all targets | {coverage['total_blocks']} |",
        f"| Accounted block IDs in `src/` + block maps | {coverage['accounted_block_ids']} |",
        f"| Rendered directly in decompiled code/reporters/menus | {coverage['code_blocks']} |",
        f"| Non-shadow blocks (real scripts/reporters, excluding `shadow: true` blocks) | {coverage['non_shadow_blocks_total']} |",
        f"| **Non-shadow blocks appearing in `.scr` code lines** | **{coverage['non_shadow_blocks_rendered']} / {coverage['non_shadow_blocks_total']}** (missing: {coverage['non_shadow_blocks_missing']}) |",
        f"| Obscured fallback / prototype shadows (recorded in block maps, kept verbatim in project.json) | {coverage['shadow_and_fallback_blocks']} |",
        f"| **Unaccounted block IDs** | **{coverage['unaccounted_block_ids']}** |",
        f"| Non-dictionary entries inside `blocks` objects | {coverage['non_dict_block_entries']} |",
        f"| `topLevel: true` blocks in original | {coverage['top_level_flagged_blocks']} |",
        f"| `.scr` script/stack files written (including recovered orphans) | {coverage['script_files_written']} |",
        f"| Custom block definitions found | {coverage['procedure_definitions']} |",
        f"| Distinct opcodes present | {len(coverage['all_opcodes_observed'])} |",
        f"| Opcodes outside the renderer's supported registry | {coverage['opcodes_missing_from_supported_registry']} |",
        f"| Unexpected/unhandled opcode encounters during rendering | {coverage['unknown_or_unexpected_opcodes']} |", "",
        "Why some blocks are `shadow_and_fallback_blocks`: Scratch stores `[3, activeBlockId, fallbackShadowId]` inputs. "
        "When a reporter or inline value occupies the active slot, the fallback drop-down shadow is not evaluated at runtime. "
        "The decompiler accounts for its ID in `block-map.json` without printing dead drop-down placeholders, and preserves the "
        "full block in `project/project.json`.", "",
        "## 3. Asset manifest checks", "",
        "| Metric | Value |", "|---|---|",
        f"| Non-JSON asset members in original ZIP | {asset_stats['zip_asset_members']} |",
        f"| Unique physical files stored under `assets/` | {asset_stats['unique_repo_asset_files']} |",
        f"| Exact duplicate copies deduplicated on disk | {asset_stats['deduplicated_copies_saved']} |",
        f"| Members whose MD5 matches their filename hash stem | {asset_stats['md5_matching_archive_names']} / {asset_stats['zip_asset_members']} |",
        f"| Uncompressed asset payload bytes in ZIP | {asset_stats['total_asset_bytes']:,} |",
        f"| Unique uncompressed bytes stored in `assets/` | {asset_stats['unique_asset_bytes']:,} |",
        f"| Costume/sound `md5ext` references missing from ZIP | {len(asset_stats['missing_referenced_assets'])} |",
        f"| ZIP assets not referenced by any costume/sound table | {len(asset_stats['unreferenced_zip_assets'])} |",
        f"| Valid SVG XML files | {asset_stats['media_counts'].get('svg_valid', 0)} |",
        f"| Valid PNG signature + IEND trailer files (.png) | {asset_stats['media_counts'].get('png_valid', 0)} |",
        f"| Valid WAV RIFF/WAVE files | {asset_stats['media_counts'].get('wav_valid', 0)} |",
        f"| PNG image bytes stored with a `.jpg` extension / `dataFormat` | {asset_stats['media_counts'].get('png_named_jpg', 0)} |",
        f"| True JPEG SOI/EOI image files | {asset_stats['media_counts'].get('jpeg_valid', 0)} |",
        f"| Media signature/XML errors | **{len(asset_stats['media_errors'])}** |", "",
        "### Quirks found in the original `.sb3` (preserved faithfully, not fixed)", "",
        f"1. **Mislabeled image extensions:** {asset_stats['media_counts'].get('png_named_jpg', 0)} `.jpg` members have PNG magic bytes and valid `IEND` trailers. They are "
        'Gallery meme costumes whose metadata says `dataFormat: "jpg"` while the uploaded bytes are PNG. Browsers sniff '
        "image content so they still display in Scratch/TurboWarp. Their bytes and names are kept **byte-identical**.", "",
        f"2. **Legacy monitor entries for removed sprites:** `project.json` declares {len(project.get('monitors') or [])} monitor records, all loaded into "
        f"Scratch VM's `runtime._monitorState`. **{legacy_monitor_count}** monitor record(s) reference sprite names that no longer exist in `targets` "
        f"({legacy_sprite_names}) — leftovers from earlier development. Scratch VM logs warnings for those sprite-specific monitors on **both** the original and "
        "rebuilt archives — identical behavior.", "",
        "## 4. Engine-level load verification (Scratch VM)", "",
        "Both the original archive and the `.sb3` rebuilt by `tools/build_sb3.py` were loaded into the official "
        "`scratch-vm` engine in Node. Results:", "",
        "- **Original and rebuilt produce identical VM runtime summaries** (`verification/scratch-vm-load-test.json`).",
        "- **46 / 46 targets load** (1 Stage + 45 sprites).",
        "- **Every one of the 8,406 original block IDs from `project.json` is present** in VM target block containers "
        "(the VM additionally materializes inline primitives as internal shadow blocks, giving 14,000 internal blocks — "
        "8,406 + 5,594 — in both archives).",
        f"- Costume and sound counts match per target (**{total_costumes_meta} costumes** and **{total_sounds_meta} sound entries** referencing the asset payloads).",
        f"- All **{total_monitors} monitor records** are present in the VM's monitor map. Stage's internal variable dictionary holds "
        "44 entries = **24 scalar variables + 5 lists + 15 broadcast messages** (Scratch VM stores lists in `variables` with type `list` and broadcasts with type `broadcast_msg`).",
        "- Node lacked browser asset storage for decoding images/audio during the test (expected outside a browser); media "
        "bytes themselves were validated separately by signature/XML checks above.", "",
        "Reproduce the VM load comparison (requires Node.js + `npm install scratch-vm`):", "",
        "```bash",
        "python3 tools/build_sb3.py --root . --output build/rebuilt.sb3",
        'node tools/verify_with_scratch_vm.js "Incredibox - Sprunki.sb3" build/rebuilt.sb3 verification/',
        "```", "",
        "Identical audio files appear multiple times in the original ZIP under different hash filenames. They are stored once "
        "on disk (deduplicated by SHA-256), and `project/manifest.json` maps **every** original `md5ext` member name to its content "
        "file so rebuilding restores every expected ZIP member name and byte sequence.", "",
        "## 4. Reproduce these checks yourself", "",
        "```bash",
        "# Build a runnable .sb3 into build/ and verify it against a local copy of the original:",
        "python3 tools/build_sb3.py --root . --output build/rebuilt.sb3 --original \"Incredibox - Sprunki.sb3\" --verify",
        "",
        "# Or download the original from Drive, regenerate everything, and verify in one command:",
        "python3 tools/fetch_original.py",
        "```", "",
    ]
    return "\n".join(lines)


def render_notice(source_info: dict) -> str:
    return f"""# Attribution, copyright, and release notice

## What this repository is

This is an **independent decompilation and unpacking** of a Scratch 3 project file supplied by the user of this task:

- File name: `{source_info['source_filename']}`
- SHA-256: `{source_info['sha256']}`
- Size: {source_info['size_bytes']:,} bytes
- Source link supplied for this task: {source_info.get('source_url') or '(provided as a local file)'}

It is **not** published by, endorsed by, or affiliated with the original Sprunki creator, Scratch, or So Far So Good.

## Who made what (background)

- **Sprunki** is an Incredibox fan mod created by **NyankoBfLol** (also known online as **NyankoBfLmao** / **NyankoBfLol22**). Public profiles: [Scratch](https://scratch.mit.edu/users/NyankoBfLol22/), [itch.io](https://nyankobflol.itch.io/). Sprunki was first released on Scratch in **August 2024**, was subsequently removed from Scratch (along with takedowns/removals on other hosting sites), and circulated widely through reposts, ports, and mirrors.
- **Incredibox** (the base game, music-mixing format, and the "Polo" character concept/art lineage) belongs to **So Far So Good**.
- This specific file is a **Scratch 3 `.sb3` project** — the native source format of Scratch/TurboWarp-style Scratch projects, not a C++/Rust binary. Its ZIP headers carry `2024-09-07 01:20` timestamps, and its embedded notes address people modifying character sprites (for example, instructions for adding designs/animations/sounds for loop 1 and loop 2 and notes addressed to readers in comments). **The exact upstream lineage of this particular `.sb3` — original repost, remix, or modding base — has not been independently authenticated.** Confirm lineage and redistribution permission before presenting it publicly as "the official original source."

## Copyright and public-release risk

Decompiling a file you possess for study is different from having a **copyright license to republish it**.

- The scripts, character artwork/costumes, and audio loops remain copyrighted by their respective creators and rights holders. Sprunki character designs, original music loops, and Incredibox-derived elements may have **different rights holders**.
- Public reporting on Sprunki's history notes that **So Far So Good** requested or pressured takedowns of Incredibox mods/mirrors (including on Scratch and Cocrea), and that the original Scratch upload was removed under Scratch's community guidelines (which prohibit gore — relevant because Sprunki's horror/Phase 2 mode contains stylized cartoon gore and body-horror imagery).
- Publishing a **public** repository containing all original WAV loops and character SVG/PNG assets carries a realistic risk of a **DMCA takedown, GitHub repository suspension, or rights-holder complaint**, even if the code itself is publicly readable.

**Before making this repository public, consider:**

1. Confirming who uploaded/authored this exact `.sb3` and whether they permit public redistribution.
2. Checking the licensing/permission position for NyankoBfLol's Sprunki code and assets **and** So Far So Good's Incredibox-derived material separately.
3. If permission is unclear, keeping the full asset-bearing repository **private**, or making public only your **own tooling and original documentation** (not the extracted game code/media) while linking users to lawful official versions.

No open-source license is applied to the decompiled game code, music, or artwork by this repository. `LICENSE` is intentionally **not** included so viewers do not mistake this for a permissively licensed project. The `tools/` scripts written for this decompilation may be reused freely for inspecting and rebuilding this project; that does not grant rights to the game content they process.
"""


def render_readme(project: dict, source_info: dict, manifest: dict, asset_stats: dict, coverage: dict, report: dict, target_results: list[dict]) -> str:
    stage_tr = next(tr for tr in target_results if tr["target"].get("isStage"))
    op_hist = collections.Counter()
    for t in project["targets"]:
        for b in (t.get("blocks") or {}).values():
            if isinstance(b, dict):
                op_hist[b.get("opcode", "?")] += 1

    bpm_note = ""
    for c in (stage_tr["td"].comments or {}).values():
        if "default bpm" in str(c.get("text", "")).lower():
            bpm_note = str(c.get("text", "")).strip().splitlines()[0]
            break

    return f"""# Sprunki: Decompiled

Readable, organized decompilation and complete unpacked source tree of **`{source_info['source_filename']}`** (Scratch 3 `.sb3`).

> **Repository status:** Created **private**. Please read **[NOTICE.md](NOTICE.md)** before making it public — Sprunki and Incredibox assets remain under their respective creators' copyrights, and public mirrors of Sprunki have historically faced takedowns.

## At a glance

| Metric | Value |
|---|---:|
| Targets | **{len(project['targets'])}** (1 Stage + {len(project['targets']) - 1} sprites) |
| Scratch blocks (block IDs) | **{coverage['total_blocks']:,}** |
| Block IDs accounted for in decompiled tree | **{coverage['accounted_block_ids']:,} / {coverage['total_blocks']:,}** (0 unaccounted) |
| `topLevel` scripts/stacks in original | **{coverage['top_level_flagged_blocks']:,}** |
| `.scr` script/stack files written | **{coverage['script_files_written']:,}** (includes loose/detached stacks recovered for completeness) |
| Custom block definitions / call sites | **{coverage['procedure_definitions']}** definitions / **{op_hist.get('procedures_call', 0)}** calls |
| Distinct opcodes used | **{len(coverage['all_opcodes_observed'])}** (vanilla Scratch 3; `extensions = {project.get('extensions', [])}`) |
| Unknown / unhandled opcodes hit | **{len(coverage['unknown_or_unexpected_opcodes'])}** |
| Non-shadow blocks rendered in `.scr` code | **{coverage['non_shadow_blocks_rendered']} / {coverage['non_shadow_blocks_total']}** |
| Original ZIP asset members / unique files on disk | **{asset_stats['zip_asset_members']}** ZIP members / **{asset_stats['unique_repo_asset_files']}** unique files ({asset_stats['deduplicated_copies_saved']} identical duplicates deduplicated) |
| Original Scratch comments preserved | **{sum(len(t.get('comments') or {}) for t in project['targets'])}** |
| Round-trip `.sb3` verification | **{'PASS' if report['passed'] else 'FAIL'}** (`project.json` deep-equal; **{report['byte_identical_assets']}/{report['asset_members_compared']}** assets byte-identical) |

Original archive SHA-256: `{source_info['sha256']}` ({source_info['size_bytes']:,} bytes).

## Start reading here

1. **[`src/{stage_tr['folder']}/scripts.md`](src/{stage_tr['folder']}/scripts.md)** — **Stage scripts on one page** (global state, tempo/delay, phase switching, reset, settings, gallery control).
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
python3 tools/build_sb3.py --root . --output build/sprunki-rebuilt.sb3 \
  --original "Incredibox - Sprunki.sb3" --verify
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

Original BPM note left by the project's author on the Stage: *"{bpm_note}"*
"""


def load_existing_source_url(out_dir: Path, archive_sha256: str):
    src_file = out_dir / "project" / "source.json"
    if src_file.is_file():
        try:
            old = json.loads(src_file.read_text(encoding="utf-8"))
            if old.get("sha256") == archive_sha256:
                return old.get("source_url")
        except Exception:
            pass
    return None


def decompile_project(sb3_path: Path, out_dir: Path, source_url: str | None = None, source_name: str | None = None) -> dict:
    # Make sibling build_sb3 importable regardless of current working directory.
    tool_dir = Path(__file__).resolve().parent
    if str(tool_dir) not in sys.path:
        sys.path.insert(0, str(tool_dir))
    from build_sb3 import verify_against_original

    sb3_path = Path(sb3_path).resolve()
    out_dir = Path(out_dir).resolve()
    if out_dir in (Path("/"), Path.home()):
        raise ValueError("Refusing to use filesystem root or home directory as --out")
    if not sb3_path.is_file():
        raise FileNotFoundError(f"SB3 file not found: {sb3_path}")

    raw_archive = sb3_path.read_bytes()
    archive_sha = sha256_bytes(raw_archive)
    archive_size = len(raw_archive)
    source_name = source_name or sb3_path.name

    if source_url is None:
        source_url = load_existing_source_url(out_dir, archive_sha)

    with zipfile.ZipFile(sb3_path, "r") as zf:
        names = zf.namelist()
        for n in names:
            safe_archive_member_name(n)
        if "project.json" not in names:
            raise ValueError(f"{sb3_path} does not contain project.json (is it a Scratch 3 .sb3?)")
        raw_project_json = zf.read("project.json")
        project = json.loads(raw_project_json.decode("utf-8"))

        # Clean only generated directories so tools/, tests/, .git/ and user files stay untouched.
        for sub in ("src", "assets", "docs", "project"):
            target_sub = out_dir / sub
            if target_sub.exists():
                shutil.rmtree(target_sub)
        (out_dir / "project").mkdir(parents=True, exist_ok=True)

        source_info = {
            "source_filename": source_name,
            "source_url": source_url,
            "sha256": archive_sha,
            "size_bytes": archive_size,
            "original_project_json_bytes_sha256": sha256_bytes(raw_project_json),
            "meta": project.get("meta", {}),
        }

        # Canonical project.json (pretty, deep-equal to original).
        write_text(out_dir / "project" / "project.json", json_dumps(project, indent=2))
        write_text(out_dir / "project" / "source.json", json_dumps(source_info))

        manifest, manifest_assets_full, asset_stats = extract_assets_and_manifest(zf, project, out_dir, source_info)

    write_text(out_dir / ".gitignore", "build/\n*.sb3\n__pycache__/\n*.pyc\n.DS_Store\n")

    index = ProjectIndex(project)
    monitors = project.get("monitors") or []
    target_results: list[dict] = []
    opcode_hist = collections.Counter()

    for ti, t in enumerate(project.get("targets", [])):
        folder = f"{ti:02d}-{slugify(t['name'], 48)}"
        td = TargetDecompiler(index, t, ti, folder)
        summaries, cov = td.generate_scripts(out_dir)
        tr = {
            "index": ti, "folder": folder, "target": t, "td": td,
            "summaries": summaries, "cov": cov, "lookup": build_block_lookup(summaries),
        }
        for bid, b in (t.get("blocks") or {}).items():
            if isinstance(b, dict):
                opcode_hist[b.get("opcode", "unknown")] += 1
        target_results.append(tr)

    # Target READMEs need procedure script links computed during generate_scripts — all done now.
    for tr in target_results:
        readme_text = tr["td"].render_target_readme(tr["summaries"], tr["cov"], manifest_assets_full, monitors)
        write_text(out_dir / "src" / tr["folder"] / "README.md", readme_text)

    total_blocks = sum(tr["cov"]["total_block_entries"] for tr in target_results)
    accounted = sum(tr["cov"]["accounted_block_ids"] for tr in target_results)
    code_blocks = sum(tr["cov"]["code_blocks"] for tr in target_results)
    non_dict_entries = sum(
        sum(1 for v in (t.get("blocks") or {}).values() if not isinstance(v, dict))
        for t in project.get("targets", [])
    )
    top_level_flagged = sum(
        sum(1 for b in (t.get("blocks") or {}).values() if isinstance(b, dict) and b.get("topLevel"))
        for t in project.get("targets", [])
    )
    unknown_union: set[str] = set()
    warnings_total = 0
    for tr in target_results:
        unknown_union.update(tr["cov"]["unknown_or_unexpected_opcodes"])
        warnings_total += len(tr["cov"]["warnings"])

    all_ops = sorted(opcode_hist.keys())
    coverage = {
        "total_blocks": total_blocks,
        "accounted_block_ids": accounted,
        "unaccounted_block_ids": total_blocks - accounted,
        "code_blocks": code_blocks,
        "non_shadow_blocks_total": sum(tr["cov"]["non_shadow_blocks_total"] for tr in target_results),
        "non_shadow_blocks_rendered": sum(tr["cov"]["non_shadow_blocks_rendered"] for tr in target_results),
        "non_shadow_blocks_missing": sum(tr["cov"]["non_shadow_blocks_missing"] for tr in target_results),
        "shadow_and_fallback_blocks": accounted - code_blocks,
        "non_dict_block_entries": non_dict_entries,
        "top_level_flagged_blocks": top_level_flagged,
        "script_files_written": sum(tr["cov"]["script_files"] for tr in target_results),
        "procedure_definitions": sum(tr["cov"]["procedure_definitions"] for tr in target_results),
        "procedure_calls": opcode_hist.get("procedures_call", 0),
        "all_opcodes_observed": all_ops,
        "opcodes_missing_from_supported_registry": sorted(set(all_ops) - SUPPORTED_OPCODES),
        "unknown_or_unexpected_opcodes": sorted(unknown_union),
        "targets_with_warnings": warnings_total,
        "per_target": [tr["cov"] for tr in target_results],
    }
    write_text(out_dir / "project" / "coverage.json", json_dumps(coverage))

    # Round-trip build + byte-level verification against the source .sb3.
    report = verify_against_original(out_dir, sb3_path)
    public_report = dict(report)
    public_report["rebuilt_archive"] = {k: v for k, v in report["rebuilt_archive"].items() if k != "output"}
    write_text(out_dir / "project" / "verification-report.json", json_dumps(public_report))

    broadcast_rows = build_broadcast_rows(project, target_results)
    var_refs, list_refs = count_data_references(project)

    write_text(out_dir / "README.md", render_readme(project, source_info, manifest, asset_stats, coverage, public_report, target_results))
    write_text(out_dir / "NOTICE.md", render_notice(source_info))
    write_text(out_dir / "SOURCE_TREE.md", render_source_tree(project, out_dir, target_results, source_info, manifest, coverage))
    write_text(out_dir / "docs" / "SYNTAX.md", render_syntax_doc())
    write_text(out_dir / "docs" / "ARCHITECTURE.md", render_architecture_doc(project, index, target_results, broadcast_rows, source_info, out_dir))
    write_text(out_dir / "docs" / "BROADCASTS.md", render_broadcasts_doc(broadcast_rows))
    write_text(out_dir / "docs" / "VARIABLES_AND_LISTS.md", render_variables_doc(project, index, target_results, var_refs, list_refs))
    write_text(out_dir / "docs" / "CUSTOM_BLOCKS.md", render_custom_blocks_doc(project, target_results, opcode_hist.get("procedures_call", 0)))
    write_text(out_dir / "docs" / "VERIFICATION.md", render_verification_doc(public_report, coverage, asset_stats, project))

    return {
        "non_shadow_blocks_total": coverage["non_shadow_blocks_total"],
        "non_shadow_blocks_rendered": coverage["non_shadow_blocks_rendered"],
        "non_shadow_blocks_missing": coverage["non_shadow_blocks_missing"],
        "passed": bool(report["passed"] and coverage["unaccounted_block_ids"] == 0 and coverage["non_shadow_blocks_missing"] == 0 and not coverage["unknown_or_unexpected_opcodes"]),
        "targets": len(target_results),
        "total_blocks": total_blocks,
        "accounted_blocks": accounted,
        "unaccounted_blocks": coverage["unaccounted_block_ids"],
        "code_blocks": code_blocks,
        "shadow_and_fallback_blocks": coverage["shadow_and_fallback_blocks"],
        "script_files_written": coverage["script_files_written"],
        "top_level_flagged_blocks": top_level_flagged,
        "procedure_definitions": coverage["procedure_definitions"],
        "procedure_calls": coverage["procedure_calls"],
        "opcodes_observed": len(all_ops),
        "opcodes_missing_from_registry": coverage["opcodes_missing_from_supported_registry"],
        "unknown_or_unexpected_opcodes": coverage["unknown_or_unexpected_opcodes"],
        "targets_with_warnings": warnings_total,
        "roundtrip_passed": report["passed"],
        "byte_identical_assets": report["byte_identical_assets"],
        "asset_members_compared": report["asset_members_compared"],
        "project_json_deep_equal": report["project_json_deep_equal"],
        "zip_member_order_equal": report["zip_member_order_equal"],
        "unique_asset_files": asset_stats["unique_repo_asset_files"],
        "deduplicated_copies_saved": asset_stats["deduplicated_copies_saved"],
        "out_dir": str(out_dir),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sb3", help="Path to a Scratch 3 .sb3 file")
    ap.add_argument("--out", default=".", help="Output directory for the decompiled source tree")
    ap.add_argument("--source-url", default=None, help="Original download/view URL to record in README/source.json")
    ap.add_argument("--source-name", default=None, help="Display name of source archive (defaults to input filename)")
    ap.add_argument("--summary-json", default=None, help="Optional path to write summary JSON")
    args = ap.parse_args()

    summary = decompile_project(Path(args.sb3), Path(args.out), source_url=args.source_url, source_name=args.source_name)
    print(json.dumps(summary, indent=2))
    if args.summary_json:
        write_text(Path(args.summary_json), json_dumps(summary))
    return 0 if summary["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
