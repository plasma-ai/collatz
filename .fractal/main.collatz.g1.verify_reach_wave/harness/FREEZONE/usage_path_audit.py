#!/usr/bin/env python3
"""Check the frozen driver's own Usage filename against its archive."""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, type=Path)
    ap.add_argument("--filename", default="free_zone_test.py")
    args = ap.parse_args()
    text = args.source.read_text()
    advertised = f"Usage:  python3 {args.filename} [OUTPUT_DIR]" in text
    target = args.source.with_name(args.filename)
    missing = not target.exists()
    reproduced = advertised and missing
    print(f"FILENAME={args.filename}")
    print(f"USAGE_LINE_PRESENT={advertised}")
    print(f"ADVERTISED_FILE_EXISTS={not missing}")
    print(f"USAGE_PATH_REFUTATION_REPRODUCED={reproduced}")
    return 0 if reproduced else 1


if __name__ == "__main__":
    raise SystemExit(main())
