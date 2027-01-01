#!/usr/bin/env python3
"""Build (and optionally verify) a Scratch 3 .sb3 from project/ + assets/.

Usage:
  python tools/build_sb3.py --root . --output build/sprunki.sb3
  python tools/build_sb3.py --root . --original "Incredibox - Sprunki.sb3" --verify

Standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tempfile
import zipfile
from pathlib import Path

FIXED_DT = (2024, 1, 1, 0, 0, 0)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_archive(root: Path, output: Path, compact_json: bool = True) -> dict:
    root = Path(root)
    project_path = root / "project" / "project.json"
    manifest_path = root / "project" / "manifest.json"
    project = json.loads(project_path.read_text(encoding="utf-8"))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    if compact_json:
        pj_bytes = json.dumps(project, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    else:
        pj_bytes = json.dumps(project, ensure_ascii=False, indent=2).encode("utf-8")

    entries = manifest["archive_entries"]
    cache: dict[str, bytes] = {}
    checked_paths: set[str] = set()
    total_bytes = len(pj_bytes)

    output.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output.with_suffix(output.suffix + ".tmp")
    if tmp_path.exists():
        tmp_path.unlink()

    pj_dt = tuple(manifest.get("project_json_date_time", FIXED_DT))
    with zipfile.ZipFile(tmp_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        pj_info = zipfile.ZipInfo("project.json", date_time=pj_dt)
        pj_info.compress_type = zipfile.ZIP_DEFLATED
        pj_info.external_attr = 0o644 << 16
        zf.writestr(pj_info, pj_bytes)

        for e in entries:
            rel_path = e["path"]
            full_path = (root / rel_path).resolve()
            root_resolved = root.resolve()
            if root_resolved not in full_path.parents and full_path != root_resolved:
                raise ValueError(f"Asset path escapes repository root: {rel_path}")
            if rel_path not in checked_paths:
                if not full_path.is_file():
                    raise FileNotFoundError(f"Missing asset: {full_path} (expected for archive entry {e['archive_name']})")
                checked_paths.add(rel_path)
            data = cache.get(rel_path)
            if data is None:
                data = full_path.read_bytes()
                actual_sha = sha256_bytes(data)
                if actual_sha != e["sha256"]:
                    raise ValueError(f"SHA-256 mismatch for {rel_path}: expected {e['sha256']}, got {actual_sha}")
                if len(data) != e["size"]:
                    raise ValueError(f"Size mismatch for {rel_path}: expected {e['size']}, got {len(data)}")
                cache[rel_path] = data

            dt = tuple(e.get("date_time", FIXED_DT))
            info = zipfile.ZipInfo(e["archive_name"], date_time=dt)
            info.compress_type = int(e.get("compress_type", zipfile.ZIP_DEFLATED))
            info.external_attr = int(e.get("external_attr", 0o644 << 16))
            zf.writestr(info, data, compress_type=info.compress_type, compresslevel=9)
            total_bytes += len(data)

    tmp_path.replace(output)
    archive_bytes = output.read_bytes()
    return {
        "output": str(output),
        "zip_member_count": 1 + len(entries),
        "unique_repo_asset_files": len(checked_paths),
        "archive_bytes": len(archive_bytes),
        "archive_sha256": sha256_bytes(archive_bytes),
        "uncompressed_payload_bytes": total_bytes,
    }


def verify_against_original(root: Path, original_sb3: Path, rebuilt_output: Path | None = None, keep_rebuilt: bool = False) -> dict:
    root = Path(root)
    original_sb3 = Path(original_sb3)
    temp_dir = None
    if rebuilt_output is None:
        temp_dir = Path(tempfile.mkdtemp(prefix="sb3-verify-"))
        rebuilt_output = temp_dir / "rebuilt.sb3"

    build_info = build_archive(root, rebuilt_output)

    with zipfile.ZipFile(original_sb3, "r") as zo, zipfile.ZipFile(rebuilt_output, "r") as zn:
        orig_names = zo.namelist()
        new_names = zn.namelist()
        same_member_set = set(orig_names) == set(new_names)
        same_member_order = orig_names == new_names

        orig_pj = json.loads(zo.read("project.json").decode("utf-8"))
        new_pj = json.loads(zn.read("project.json").decode("utf-8"))
        pj_equal = orig_pj == new_pj

        asset_names = [n for n in orig_names if n != "project.json"]
        missing_in_rebuilt = sorted(set(asset_names) - set(new_names))
        extra_in_rebuilt = sorted(set(new_names) - set(orig_names) - {"project.json"})
        mismatching_assets = []
        verified_asset_bytes = 0
        for name in asset_names:
            if name not in new_names:
                continue
            a = zo.read(name)
            b = zn.read(name)
            if a != b:
                mismatching_assets.append(name)
            else:
                verified_asset_bytes += len(a)

        # Also confirm every repo asset referenced in the manifest hashes cleanly.
        manifest = json.loads((root / "project" / "manifest.json").read_text(encoding="utf-8"))
        repo_hash_failures = []
        checked_paths = set()
        for e in manifest["archive_entries"]:
            p = e["path"]
            if p in checked_paths:
                continue
            checked_paths.add(p)
            data = (root / p).read_bytes()
            if sha256_bytes(data) != e["sha256"]:
                repo_hash_failures.append(p)

    passed = (
        pj_equal and same_member_set and not mismatching_assets
        and not missing_in_rebuilt and not extra_in_rebuilt and not repo_hash_failures
    )
    report = {
        "passed": passed,
        "original_file": Path(original_sb3).name,
        "original_sha256": sha256_bytes(Path(original_sb3).read_bytes()),
        "project_json_deep_equal": pj_equal,
        "zip_member_set_equal": same_member_set,
        "zip_member_order_equal": same_member_order,
        "asset_members_compared": len(asset_names),
        "byte_identical_assets": len(asset_names) - len(mismatching_assets) - len(missing_in_rebuilt),
        "verified_asset_bytes": verified_asset_bytes,
        "mismatching_assets": mismatching_assets,
        "missing_in_rebuilt": missing_in_rebuilt,
        "extra_in_rebuilt": extra_in_rebuilt,
        "repo_asset_sha256_failures": repo_hash_failures,
        "rebuilt_archive": build_info,
    }

    if temp_dir is not None and not keep_rebuilt:
        import shutil
        shutil.rmtree(temp_dir, ignore_errors=True)
    return report


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="Repository root containing project/ and assets/")
    ap.add_argument("--output", default=None, help="Output .sb3 path")
    ap.add_argument("--pretty-json", action="store_true", help="Write indented project.json inside the zip")
    ap.add_argument("--original", default=None, help="Original .sb3 to verify against")
    ap.add_argument("--verify", action="store_true", help="Run round-trip verification")
    ap.add_argument("--report", default=None, help="Optional path to write verification JSON report")
    args = ap.parse_args()

    root = Path(args.root)
    original = Path(args.original) if args.original else None
    if args.verify and not original:
        print("error: --verify requires --original <original.sb3>", file=sys.stderr)
        return 2

    if args.verify:
        keep = bool(args.output)
        out = Path(args.output) if args.output else None
        report = verify_against_original(root, original, out, keep_rebuilt=keep)
        text = json.dumps(report, indent=2) + "\n"
        if args.report:
            Path(args.report).parent.mkdir(parents=True, exist_ok=True)
            Path(args.report).write_text(text, encoding="utf-8")
        print(json.dumps({k: report[k] for k in (
            "passed", "project_json_deep_equal", "asset_members_compared",
            "byte_identical_assets", "zip_member_order_equal")}, indent=2))
        return 0 if report["passed"] else 1

    out = Path(args.output or "build/rebuilt.sb3")
    info = build_archive(root, out, compact_json=not args.pretty_json)
    print(json.dumps(info, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
