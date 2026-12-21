#!/usr/bin/env python3
"""Packages the Windows-only remote-desktop obox extension into a .oix archive."""
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST_DIR = ROOT / "dist-oix"
INCLUDE_FILES = ["manifest.json", "extensions.js", "index.html"]
INCLUDE_DIRS = ["i18n"]


def main() -> None:
    manifest_path = ROOT / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    ext_id = manifest["id"]
    version = manifest["version"]
    platforms = manifest.get("platforms", ["win32"])
    if "win32" not in [p.lower() for p in platforms]:
        raise SystemExit("manifest.json must declare platforms: ['win32']")

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_name = f"{ext_id}-{version}-win32.oix"
    out_path = DIST_DIR / out_name

    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in INCLUDE_FILES:
            full = ROOT / rel
            if not full.is_file():
                raise SystemExit(f"Missing required extension file: {rel}")
            zf.write(full, arcname=rel)
        for rel_dir in INCLUDE_DIRS:
            dpath = ROOT / rel_dir
            if dpath.is_dir():
                for child in sorted(dpath.rglob("*")):
                    if child.is_file():
                        zf.write(child, arcname=child.relative_to(ROOT).as_posix())

    digest = hashlib.sha256(out_path.read_bytes()).hexdigest()
    (DIST_DIR / "SHA256SUMS.txt").write_text(f"{digest}  {out_name}\n", encoding="utf-8")
    print(f"Built {out_path} ({out_path.stat().st_size} bytes)")
    print(f"SHA256: {digest}")


if __name__ == "__main__":
    main()
