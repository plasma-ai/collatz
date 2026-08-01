#!/usr/bin/env python3
"""Show that the frozen driver's STEP-2 flag misses the exact counterexample."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from pathlib import Path


def valuation(integer: int, prime: int) -> int:
    integer = abs(integer)
    result = 0
    while integer and integer % prime == 0:
        result += 1
        integer //= prime
    return result


def v3(value: Fraction) -> int:
    if value == 0:
        raise ValueError("zero has no finite 3-adic valuation")
    return valuation(value.numerator, 3) - valuation(value.denominator, 3)


def load_driver(path: Path):
    spec = importlib.util.spec_from_file_location("frozen_l603_driver", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--e", type=int, default=2)
    args = parser.parse_args()
    driver = load_driver(args.source / "no_cancellation_proof.py")
    author_span, author_distinct, author_vanished = driver.analyse(
        (1,), (1,), (0,), (args.e,)
    )
    X = Fraction(2, 3)
    combined = X * (1 - 2**args.e)
    identity_holds = v3(combined) == -1
    blindness = (
        author_span
        and author_distinct
        and author_vanished == 0
        and not identity_holds
    )
    print(f"input: K=1, (a,b,c,e)=(1,1,0,{args.e})")
    print(f"frozen analyse result: span_ok={author_span}, distinct_ok={author_distinct}, vanished={author_vanished}")
    print(f"combined coefficient={combined}; actual_v3={v3(combined)}; claimed_v3=-1")
    print(f"card Step-2 valuation identity holds: {identity_holds}")
    print("AUTHOR_STEP2_BLINDNESS_REPRODUCED=" + str(blindness))
    return 0 if blindness else 1


if __name__ == "__main__":
    raise SystemExit(main())
