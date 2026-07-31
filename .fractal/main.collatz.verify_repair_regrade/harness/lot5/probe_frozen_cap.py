#!/usr/bin/env python3
"""Call the frozen evidence routine on the verifier's exact red input."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


def holds(seed: int, n: int, m: int) -> bool:
    return (seed + 1) * 3**m <= 2 ** (n + m)


def exact_floor(seed: int, n: int) -> int:
    low, high = 0, 1
    while holds(seed, n, high):
        high *= 2
    while low + 1 < high:
        middle = (low + high) // 2
        if holds(seed, n, middle):
            low = middle
        else:
            high = middle
    return low + 1


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("frozen_main", type=Path)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("lot5_frozen_main", args.frozen_main)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load frozen module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    seed, n = 2, 10000
    returned = module.kappa_floor(seed, n)
    exact = exact_floor(seed, n)
    print(
        "ACTUAL_FROZEN_KAPPA_CAP"
        f" seed={seed} N={n} returned={returned} exact_floor={exact}"
        f" returned_candidate_still_admissible={int(holds(seed, n, returned))}"
    )
    if returned == exact:
        print("UNEXPECTED_CAP_PROBE_NONFIRING")
        return 1
    print("FROZEN_CAP_DEFECT_CONFIRMED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
