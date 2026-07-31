#!/usr/bin/env python3
"""Bounded exact reverse-tree probe rooted at an explicitly supplied integer."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from explore_rooted import profile, reverse_search


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=int, required=True)
    parser.add_argument("--V", type=int, required=True)
    parser.add_argument("--max-depth", type=int, required=True)
    parser.add_argument("--print-every", type=int, default=5)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    root_profile = profile(args.root, args.V)
    result = reverse_search(
        args.root,
        args.V,
        args.max_depth,
        print_every=args.print_every,
    )
    payload = {
        "scope": {
            "root": args.root,
            "V": args.V,
            "max_depth": args.max_depth,
            "arithmetic": "exact Python integers",
            "enumeration": "all guard-legal reverse values at every layer",
        },
        "root_compliant_prefix": [
            [r, d, q] for r, d, q, _x in root_profile["cp"]
        ],
        "result": result,
        "status": "WITNESS" if result and result.get("n") else "DRY",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(f"WROTE {args.output} status={payload['status']}")


if __name__ == "__main__":
    main()
