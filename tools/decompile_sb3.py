#!/usr/bin/env python3
"""Transport loader for the full decompiler source (Sprunki: Decompiled).

The complete plain Python source is LZMA-compressed and base64-encoded in
tools/_decomp_src_parts/part-*.b64 because the initial commit used GitHub's
text-only file API. Running this file executes the exact decompiler unchanged.

When tools/push_full_tree.py completes the full repository upload, it expands this
to the plain tools/decompile_sb3.py source and removes tools/_decomp_src_parts/.
"""
import base64
import lzma
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_PARTS_DIR = _HERE / "_decomp_src_parts"
_B64 = "".join(p.read_text(encoding="ascii").strip() for p in sorted(_PARTS_DIR.glob("part-*.b64")))
_SRC = lzma.decompress(base64.b64decode(_B64)).decode("utf-8")
exec(compile(_SRC, str(_HERE / "decompile_sb3.py"), "exec"), globals(), globals())
