#!/usr/bin/env python3
"""Exact counterexample to the advertised uncapped free-zone window routine."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


def load_author(source: Path):
    spec = importlib.util.spec_from_file_location("frozen_free_zone", source)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {source}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def feasible(bits: int, odd: int) -> bool:
    """For M=2^bits-1 and demand d>=O, is any permitted d available?"""
    # The least demanded depth is d=O.  Thus feasibility is exactly
    # 2^(2O) <= 3^O (M+1) = 3^O 2^bits.
    return (1 << (2 * odd)) <= 3**odd * (1 << bits)


def true_window_binary(bits: int) -> int:
    """Find the true finite window using a monotone exact binary search."""
    lo, hi = 0, 3 * bits
    # hi is certainly infeasible: 2^(6b)=64^b > 54^b=3^(3b)2^b.
    assert feasible(bits, lo)
    assert not feasible(bits, hi)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if feasible(bits, mid):
            lo = mid
        else:
            hi = mid
    return lo


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, type=Path,
                    help="frozen anchor_free_zone/evidence/main.py")
    ap.add_argument("--bits", type=int, default=2000)
    ap.add_argument("--cap", type=int, default=3000)
    args = ap.parse_args()
    if args.bits < 1 or args.cap < 1:
        raise ValueError("bits and cap must be positive")

    author = load_author(args.source)
    seed = (1 << args.bits) - 1

    def demand(odd: int, depth: int) -> bool:
        return depth >= odd

    author_answer = author.free_zone_window(demand, seed, o_cap=args.cap)
    oracle_answer = true_window_binary(args.bits)
    reproduced = oracle_answer > args.cap and author_answer == args.cap

    print(f"BITS={args.bits}")
    print(f"CAP={args.cap}")
    print("REGION=P(O,d): d>=O (upward-closed in d)")
    print(f"AUTHOR_CAPPED_ANSWER={author_answer}")
    print(f"INDEPENDENT_TRUE_WINDOW={oracle_answer}")
    print(f"BOUNDARY_O_FEASIBLE={feasible(args.bits, oracle_answer)}")
    print(f"BOUNDARY_O_PLUS_ONE_FEASIBLE={feasible(args.bits, oracle_answer + 1)}")
    print(f"TRUE_WINDOW_EXCEEDS_CAP={oracle_answer > args.cap}")
    print(f"CAPPED_DECISION_PROCEDURE_REFUTED={reproduced}")
    return 0 if reproduced else 1


if __name__ == "__main__":
    raise SystemExit(main())
