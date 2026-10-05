#!/usr/bin/env python3
"""Independent algebraic verifier for S-11's saved certificate."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate")
    args = ap.parse_args()
    data = json.loads(Path(args.certificate).read_text())
    checks: list[tuple[str, bool]] = [
        ("overall falsified-as-probed", data["verdict"] == "FALSIFIED_AS_PROBED")
    ]
    for rung in data["rungs"]:
        tag = rung["name"]
        primes = [int(x) for x in rung["factorization"]]
        checks.extend(
            [
                (tag + " factor product", math.prod(primes) == rung["D"]),
                (
                    tag + " local period lcm",
                    math.lcm(*(x["order"] for x in rung["local_data"])) == rung["P"],
                ),
                (tag + " compatibility one", rung["compatibility_factor"] == 1),
                (
                    tag + " mixed conductor product",
                    math.prod(rung["active_quadratic_primes"])
                    == rung["mixed_character_conductor"],
                ),
                (
                    tag + " mixed exceeds pmax",
                    rung["mixed_character_conductor"] > rung["largest_prime_factor"],
                ),
                (tag + " mutation fires", rung["mutation_drop_mixed_fires"]),
            ]
        )
        for row in rung["census"]:
            checks.append(
                (
                    f"{tag} v={row['v']} exact reconstruction",
                    row["exact_sign_cells"] == row["reconstructed_sign_cells"],
                )
            )
            checks.append(
                (
                    f"{tag} v={row['v']} cells partition units",
                    sum(row["exact_sign_cells"].values()) == row["odd_unit_count"],
                )
            )
    failed = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} {name}")
    print(f"VERIFIER={'PASS' if not failed else 'FAIL'} checks={len(checks)}")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
