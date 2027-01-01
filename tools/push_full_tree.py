#!/usr/bin/env python3
"""Push the complete decompiled source tree (code + metadata + all binary assets) to GitHub.

Uses YOUR normal local git login (HTTPS PAT / Git Credential Manager / SSH), so it works
without any OAuth scope changes and without GitHub Actions.

Easiest way (from the full decompilation ZIP):
  1. Unzip Sprunki-Decompiled-Full-Source.zip
  2. cd into the unzipped folder
  3. python3 tools/push_full_tree.py

What it does:
  1. Verifies the local decompiled tree (manifest SHA-256 on every asset + coverage report).
  2. Clones the target private GitHub repo into a temporary folder.
  3. Copies the complete source tree (src/, docs/, project/, assets/, tools/, tests/, verification/, README/NOTICE/etc.).
  4. Commits and pushes to main using your git credentials (git will prompt normally if needed).

Options:
  --repo URL               Override git remote (default: https://github.com/BRANDONALT4333/sprunki-decompiled.git)
  --branch NAME            Target branch (default: main)
  --from-sb3 PATH          Re-run the decompiler from a local .sb3 before pushing (instead of using local tree)
  --download-from-drive    Force downloading the .sb3 from Google Drive and decompiling fresh before pushing
  --no-push                Commit in a temp clone and print its path without pushing (dry run)
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_REMOTE = "https://github.com/BRANDONALT4333/sprunki-decompiled.git"
SOURCE_FILE_NAME = "Incredibox - Sprunki.sb3"
DRIVE_VIEW_URL = "https://drive.google.com/file/d/1Y6toATlJJLMcHnRcBIN8adRZ-kb7Q6rQ/view?usp=sharing"


def run(cmd, cwd=None, capture=False):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    return subprocess.run(
        [str(c) for c in cmd], cwd=cwd, check=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
        text=True if capture else None,
    )


def verify_local_tree(root: Path):
    manifest = json.loads((root / "project" / "manifest.json").read_text(encoding="utf-8"))
    coverage = json.loads((root / "project" / "coverage.json").read_text(encoding="utf-8"))
    if coverage.get("unaccounted_block_ids") != 0 or coverage.get("non_shadow_blocks_missing") != 0:
        raise RuntimeError("Coverage report shows missing blocks; refusing to push an incomplete tree.")

    import hashlib
    checked = set()
    for e in manifest["archive_entries"]:
        rel = e["path"]
        if rel in checked:
            continue
        checked.add(rel)
        data = (root / rel).read_bytes()
        if hashlib.sha256(data).hexdigest() != e["sha256"]:
            raise RuntimeError(f"Asset SHA-256 mismatch: {rel}")
    if len(checked) != manifest["unique_repo_asset_files"]:
        raise RuntimeError("Manifest unique asset count mismatch.")

    # Confirm target folders and script files exist.
    target_dirs = [p for p in (root / "src").iterdir() if p.is_dir()]
    scr_files = list((root / "src").glob("*/scripts/*.scr"))
    if len(target_dirs) != 46 or len(scr_files) != coverage["script_files_written"]:
        raise RuntimeError(f"Expected 46 target dirs and {coverage['script_files_written']} .scr files, found {len(target_dirs)} and {len(scr_files)}.")

    print(f"Verified local tree: 46 target folders, {len(scr_files)} .scr scripts, {len(checked)} asset files (all SHA-256 OK).")


def copy_tree_contents(src_root: Path, dst_root: Path):
    include_top = [
        "README.md", "NOTICE.md", "SOURCE_TREE.md", ".gitignore",
        "src", "docs", "project", "assets", "tools", "tests", "verification",
    ]
    for name in include_top:
        s = src_root / name
        d = dst_root / name
        if not s.exists():
            continue
        if s.is_dir():
            if d.exists():
                shutil.rmtree(d)
            shutil.copytree(s, d, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        else:
            shutil.copy2(s, d)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=DEFAULT_REMOTE, help="Git remote URL (HTTPS or SSH)")
    ap.add_argument("--branch", default="main", help="Target branch (default: main)")
    ap.add_argument("--from-sb3", default=None, help="Rebuild from this local .sb3 before pushing")
    ap.add_argument("--download-from-drive", action="store_true", help="Download from Drive and decompile fresh")
    ap.add_argument("--no-push", action="store_true", help="Commit locally in a temp clone only (dry run)")
    args = ap.parse_args()

    script_root = Path(__file__).resolve().parent.parent
    tmp = Path(tempfile.mkdtemp(prefix="sprunki-push-"))
    staging = script_root

    needs_rebuild = args.from_sb3 or args.download_from_drive or not (script_root / "project" / "project.json").is_file()
    if needs_rebuild:
        staging = tmp / "staging"
        staging.mkdir(parents=True, exist_ok=True)
        if args.from_sb3:
            sb3_path = Path(args.from_sb3).resolve()
            if not sb3_path.is_file():
                print(f"error: .sb3 not found: {sb3_path}", file=sys.stderr)
                return 2
        else:
            print("Downloading source .sb3 from Google Drive…", flush=True)
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            from fetch_original import fetch_drive_file, DEFAULT_FILE_ID
            raw = fetch_drive_file(DEFAULT_FILE_ID)
            sb3_path = tmp / SOURCE_FILE_NAME
            sb3_path.write_bytes(raw)
            print(f"Downloaded {len(raw):,} bytes.")

        run([
            sys.executable, str(Path(__file__).resolve().parent / "decompile_sb3.py"),
            str(sb3_path), "--out", str(staging),
            "--source-url", DRIVE_VIEW_URL, "--source-name", SOURCE_FILE_NAME,
        ])
        # Copy authored tools/tests/verification into staging so staging is a complete tree.
        for sub in ("tools", "tests", "verification"):
            src_sub = script_root / sub
            if src_sub.exists():
                shutil.copytree(src_sub, staging / sub, ignore=shutil.ignore_patterns("__pycache__"), dirs_exist_ok=True)

    verify_local_tree(staging)

    clone_dir = tmp / "repo"
    print(f"Cloning {args.repo}…", flush=True)
    run(["git", "clone", args.repo, str(clone_dir)])
    run(["git", "checkout", args.branch], cwd=clone_dir)

    copy_tree_contents(staging, clone_dir)

    # Expand chunked text-transport decompiler source (if present) and remove temporary parts.
    parts_dir = clone_dir / "tools" / "_decomp_src_parts"
    dec_path = clone_dir / "tools" / "decompile_sb3.py"
    if parts_dir.is_dir():
        import base64, lzma
        b64 = "".join(pt.read_text(encoding="ascii").strip() for pt in sorted(parts_dir.glob("part-*.b64")))
        plain_src = lzma.decompress(base64.b64decode(b64)).decode("utf-8")
        dec_path.write_text(plain_src, encoding="utf-8")
        shutil.rmtree(parts_dir)
        print("Expanded chunked decompiler source into plain tools/decompile_sb3.py and removed temporary parts.")

    # If the decompiler in the tree is still the text-transport wrapper, expand it to plain Python source.
    dec_path = clone_dir / "tools" / "decompile_sb3.py"
    if dec_path.is_file():
        txt = dec_path.read_text(encoding="utf-8")
        if "_PAYLOAD = (" in txt and "import lzma as _lzma" in txt:
            import ast, base64, lzma
            tree = ast.parse(txt)
            payload_str = None
            for node in tree.body:
                if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "_PAYLOAD" for t in node.targets):
                    payload_str = ast.literal_eval(node.value)
                    break
            if payload_str:
                plain_src = lzma.decompress(base64.b64decode(payload_str)).decode("utf-8")
                dec_path.write_text(plain_src, encoding="utf-8")
                print("Expanded tools/decompile_sb3.py wrapper to plain readable Python source.")

    # Verify copied tree inside the clone as well.
    sys.path.insert(0, str(clone_dir / "tools"))
    from build_sb3 import build_archive
    build_archive(clone_dir, tmp / "verify-rebuild.sb3")

    run(["git", "add", "-A"], cwd=clone_dir)
    status_out = subprocess.run(["git", "status", "--porcelain"], cwd=clone_dir, check=True, stdout=subprocess.PIPE, text=True).stdout
    if status_out.strip():
        count = len([l for l in status_out.splitlines() if l.strip()])
        print(f"Committing {count} changed/new files…")
        run([
            "git", "-c", "user.name=EclipseGMD",
            "-c", "user.email=brandonlavine59@gmail.com",
            "commit", "-m", "Add complete decompiled Sprunki source tree, metadata, docs, and all original assets",
        ], cwd=clone_dir)
    else:
        print("Nothing new to commit (clone already matches complete tree).")

    if args.no_push:
        out_path = Path.cwd() / "sprunki-dry-run-clone"
        if out_path.exists():
            shutil.rmtree(out_path)
        shutil.copytree(clone_dir, out_path, symlinks=False)
        print(f"\nDry run complete (--no-push). Committed repo saved at:\n  {out_path}")
        shutil.rmtree(tmp, ignore_errors=True)
        return 0

    print(f"Pushing to {args.repo} ({args.branch})…", flush=True)
    run(["git", "push", "origin", f"HEAD:{args.branch}"], cwd=clone_dir)
    shutil.rmtree(tmp, ignore_errors=True)
    print("\nSuccess! Full decompiled source tree and all original assets are now on GitHub.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
