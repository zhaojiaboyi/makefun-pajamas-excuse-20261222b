#!/usr/bin/env python3
"""Pajamas excuse entry."""
import os
import tempfile
from pathlib import Path

LINE = "I am not staying in pajamas; I am wearing a legally distinct daytime uniform that happens to have cartoon moons and zero pockets for responsibilities."

def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode()
    fd, tmp_name = tempfile.mkstemp(dir=str(out_dir), suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(payload)
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, out_dir / "entry.txt")
        os.chmod(out_dir / "entry.txt", 0o644)
    finally:
        if os.path.exists(tmp_name):
            os.remove(tmp_name)
    if (out_dir / "entry.txt").read_bytes() != payload:
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
