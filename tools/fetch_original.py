#!/usr/bin/env python3
"""Fetch the original .sb3 from Google Drive (or a local path) and regenerate/restore the tree.

Examples:
  # Inside a clone of the GitHub repo: restore everything and verify round-trip
  python3 tools/fetch_original.py

  # Just download the .sb3 to a chosen file
  python3 tools/fetch_original.py --download-only --output "Incredibox - Sprunki.sb3"

Uses only Python's standard library and handles Drive's large-file confirmation page.
"""

from __future__ import annotations

import argparse
import hashlib
import html.parser
import json
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_FILE_ID = "1Y6toATlJJLMcHnRcBIN8adRZ-kb7Q6rQ"
DEFAULT_DRIVE_URL = f"https://drive.google.com/uc?export=download&id={DEFAULT_FILE_ID}"
DEFAULT_EXPECT_SHA256 = "58d973bd7ecc38ae6bd13aad08da57ce3ec096da623179a39112156d244af840"
USER_AGENT = "Mozilla/5.0 (compatible; sb3-decompiler-fetch/1.0)"


class ConfirmFormParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_confirm_form = False
        self.action = None
        self.inputs: dict[str, str] = {}

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "form":
            action = d.get("action", "")
            if "download" in action:
                self.in_confirm_form = True
                self.action = action
                self.inputs = {}
        elif tag == "input" and self.in_confirm_form:
            name = d.get("name")
            if name:
                self.inputs[name] = d.get("value", "")

    def handle_endtag(self, tag):
        if tag == "form" and self.in_confirm_form:
            self.in_confirm_form = False


def http_get(url: str, timeout: int = 120) -> tuple[bytes, str, object]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read(), resp.geturl(), dict(resp.headers.items())


def fetch_drive_file(file_id: str, direct_url: str | None = None) -> bytes:
    start_url = direct_url or f"https://drive.google.com/uc?export=download&id={urllib.parse.quote(file_id)}"
    data, final_url, headers = http_get(start_url)
    ctype = ""
    for k, v in headers.items():
        if k.lower() == "content-type":
            ctype = v.lower()
            break

    if data[:2] == b"PK":
        return data

    # Drive virus-scan confirmation interstitial for large files.
    text = data.decode("utf-8", errors="ignore")
    parser = ConfirmFormParser()
    parser.feed(text)
    if parser.action:
        action = parser.action
        if action.startswith("/"):
            parsed = urllib.parse.urlsplit(final_url)
            action = f"{parsed.scheme}://{parsed.netloc}{action}"
        params = dict(parser.inputs)
        params.setdefault("export", "download")
        params["confirm"] = "t"
        params["id"] = file_id
        url = action + ("&" if "?" in action else "?") + urllib.parse.urlencode(params)
        data2, _, _ = http_get(url, timeout=300)
        if data2[:2] == b"PK":
            return data2

    # Last-resort tokenless usercontent URL with confirm=t.
    fallback = (
        "https://drive.usercontent.google.com/download?"
        + urllib.parse.urlencode({"id": file_id, "export": "download", "confirm": "t"})
    )
    data3, _, _ = http_get(fallback, timeout=300)
    if data3[:2] == b"PK":
        return data3

    raise RuntimeError(
        f"Downloaded content is not a ZIP/SB3 archive (content-type={ctype}, first bytes={data[:40]!r}). "
        "Check that the Google Drive file still exists and is shared as 'Anyone with the link'."
    )


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    here = Path(__file__).resolve()
    default_root = here.parent.parent

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", default=None, help="Use a local .sb3 instead of downloading from Drive")
    ap.add_argument("--url", default=DEFAULT_DRIVE_URL, help="Direct Drive download URL")
    ap.add_argument("--file-id", default=DEFAULT_FILE_ID, help="Google Drive file ID")
    ap.add_argument("--expect-sha256", default=DEFAULT_EXPECT_SHA256, help="Expected SHA-256 (pass '' to skip)")
    ap.add_argument("--root", default=str(default_root), help="Repository root to regenerate")
    ap.add_argument("--download-only", action="store_true", help="Only save the .sb3; do not run decompiler")
    ap.add_argument("--output", default=None, help="Where to save the downloaded/local .sb3")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if args.input:
        src = Path(args.input).resolve()
        if not src.is_file():
            print(f"error: input file not found: {src}", file=sys.stderr)
            return 2
        tmp_copy = None
    else:
        print("Downloading original .sb3 from Google Drive…", flush=True)
        raw = fetch_drive_file(args.file_id, args.url)
        dest = Path(args.output).resolve() if args.output else (Path(tempfile.mkdtemp(prefix="sb3-fetch-")) / "Incredibox - Sprunki.sb3")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        src = dest
        print(f"Saved {len(raw):,} bytes to {src}")

    digest = sha256_file(src)
    print(f"SHA-256: {digest}")
    if args.expect_sha256 and digest.lower() != args.expect_sha256.lower():
        print(
            f"WARNING: SHA-256 differs from the originally inspected archive ({args.expect_sha256}). "
            "The Drive file may have been updated; continuing with the downloaded file.",
            file=sys.stderr,
        )

    if args.download_only:
        return 0

    decompiler = root / "tools" / "decompile_sb3.py"
    cmd = [
        sys.executable, str(decompiler), str(src),
        "--out", str(root),
        "--source-url", f"https://drive.google.com/file/d/{args.file_id}/view?usp=sharing",
        "--source-name", "Incredibox - Sprunki.sb3",
    ]
    print("Running decompiler and round-trip verification…", flush=True)
    subprocess.run(cmd, check=True)
    print("\nDone. The complete readable source tree, project.json, and assets/ are in:")
    print(f"  {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
