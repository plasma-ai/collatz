#!/usr/bin/env python3
"""Exact sign-site control for the plus/twin IFS all-zero branch."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-depth", type=int, required=True)
    ap.add_argument("--upper", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    assert args.max_depth > 0 and args.upper >= 4

    rows = []
    plus_first_dead = None
    for depth in range(1, args.max_depth + 1):
        modulus = 1 << (3 * depth)
        # Phi_0(z)=(8z-4)/9 fixes -4, hence its depth-j image is the
        # cylinder -4 mod 8^j.  The twin Psi_0(z)=(8z+4)/9 fixes +4.
        plus_residue = (-4) % modulus
        twin_residue = 4 % modulus
        assert (8 * (-4) - 4) == 9 * (-4)
        assert (8 * 4 + 4) == 9 * 4
        plus_hits = plus_residue <= args.upper or plus_residue == 0
        twin_hits = twin_residue <= args.upper
        if not plus_hits and plus_first_dead is None:
            plus_first_dead = depth
        rows.append(
            {
                "depth": depth,
                "modulus": modulus,
                "plus_residue": plus_residue,
                "plus_hits_range": plus_hits,
                "twin_residue": twin_residue,
                "twin_hits_range": twin_hits,
            }
        )

    assert plus_first_dead is not None
    assert all(row["twin_residue"] == 4 and row["twin_hits_range"] for row in rows)
    result = {
        "status": "PASS",
        "max_depth": args.max_depth,
        "upper": args.upper,
        "plus_all_zero_first_dead_depth": plus_first_dead,
        "twin_all_zero_survives_every_checked_depth": True,
        "twin_integer_point": 4,
        "sign_site": "translation -4 versus +4 in the d=2 inverse branch",
        "rows": rows,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "PASS plus first dead depth={} twin z=4 survives through depth={}".format(
            plus_first_dead, args.max_depth
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

