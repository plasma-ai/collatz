#!/usr/bin/env python3
"""Independent multiplier-walk attack on L581's word-level steps.

This deliberately never constructs an integer Collatz realizer.  It walks the
exact multiplier tree directly, with odd/even edges 3/2 and 1/2.  The exhaustive
leg is depth-first rather than the author's integer-mask/bit-lift enumeration.
"""

from __future__ import annotations

import argparse
import random
import sys
from fractions import Fraction
from typing import Iterable, Iterator, Sequence


def multipliers(bits: Sequence[int]) -> list[Fraction]:
    out = [Fraction(1)]
    for bit in bits:
        out.append(out[-1] * (Fraction(3, 2) if bit else Fraction(1, 2)))
    return out


def words_depth_first(length: int) -> Iterator[tuple[int, ...]]:
    """Depth-first multiplier-tree generation; no integer realizers."""

    stack: list[tuple[int, ...]] = [()]
    while stack:
        prefix = stack.pop()
        if len(prefix) == length:
            yield prefix
            continue
        # Push 1 first so the 0-edge is visited first.
        stack.append(prefix + (1,))
        stack.append(prefix + (0,))


def crossing_failure(
    values: Sequence[Fraction], lo: Fraction, hi: Fraction
) -> tuple[int, int] | None:
    """Return a last-high/first-low counterexample, if one exists."""

    last_high: int | None = None
    saw_band = False
    for n, value in enumerate(values):
        if value > hi:
            last_high = n
            saw_band = False
        elif last_high is not None and lo < value <= hi:
            saw_band = True
        elif last_high is not None and value <= lo:
            if not saw_band:
                return last_high, n
            last_high = None
            saw_band = False
    return None


def next_odd_indices(bits: Sequence[int]) -> list[int | None]:
    nxt: int | None = None
    out: list[int | None] = [None] * len(bits)
    for n in range(len(bits) - 1, -1, -1):
        if bits[n]:
            nxt = n
        out[n] = nxt
    return out


def nu(bits: Sequence[int], values: Sequence[Fraction], n: int) -> int:
    return sum(
        1
        for j in range(n)
        if bits[j] and values[j] < values[n]
    )


def check_walk(
    bits: Sequence[int],
    widths: Sequence[int],
    *,
    full_local_checks: bool,
) -> tuple[bool, int, int, tuple[int, int, int, tuple[int, ...]] | None]:
    """Check Lemmas 0/1 and the finite strict-count arithmetic.

    Returns (ok, crossing_checks, local_count_checks, narrow_mutation_witness).
    """

    values = multipliers(bits)
    ok = True
    crossing_checks = 0
    local_count_checks = 0
    mutation = None
    nxt = next_odd_indices(bits)

    for width in widths:
        lo = Fraction(2**width)
        hi = 2 * lo
        crossing_checks += 1
        if crossing_failure(values, lo, hi) is not None:
            ok = False

        narrow_hi = Fraction(7, 5) * lo
        bad = crossing_failure(values, lo, narrow_hi)
        if bad is not None and mutation is None:
            mutation = (width, bad[0], bad[1], tuple(bits))

        # Lemma 0's finite local content: before a truncated boundary, the
        # next odd time after a tame time is no higher than that tame time.
        for n in range(len(bits)):
            j = nxt[n]
            if values[n] <= lo and j is not None:
                local_count_checks += 1
                if values[j] > values[n]:
                    ok = False

        if not full_local_checks:
            continue

        # Case 2a's strictness: every earlier odd W-tame index is counted at
        # an endpoint in T_{W+1}\\T_W.
        for n, value in enumerate(values[1:], start=1):
            if lo < value <= hi:
                expected = sum(
                    1
                    for j in range(n)
                    if bits[j] and values[j] <= lo
                )
                local_count_checks += 1
                if nu(bits, values, n) < expected:
                    ok = False

        # Case 1b's endpoint/off-by-one arithmetic.  At an odd W-tame j,
        # j itself is strictly supercritical at N=j+1, and the endpoint is
        # (W+1)-tame.
        for j, bit in enumerate(bits):
            if bit and values[j] <= lo:
                endpoint = values[j + 1]
                local_count_checks += 1
                if endpoint > hi or not (values[j] < endpoint):
                    ok = False
                if nu(bits, values, j + 1) < 1:
                    ok = False

    return ok, crossing_checks, local_count_checks, mutation


def periodic_boundary(length: int) -> tuple[int, Fraction]:
    bits = ([1, 0, 0] * ((length + 2) // 3))[:length]
    values = multipliers(bits)
    max_nu = 0
    max_s = Fraction(0)
    for n in range(1, length + 1):
        count = 0
        mass = Fraction(0)
        for j in range(n):
            if bits[j] and values[j] < values[n]:
                count += 1
                mass += values[n] / (3 * values[j])
        max_nu = max(max_nu, count)
        max_s = max(max_s, mass)
    return max_nu, max_s


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--exhaustive-length", type=int, required=True)
    parser.add_argument("--random-cases", type=int, required=True)
    parser.add_argument("--random-length", type=int, required=True)
    parser.add_argument("--periodic-length", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--widths", type=int, nargs="+", required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if not (1 <= args.exhaustive_length <= 22):
        raise SystemExit("exhaustive length must lie in [1,22]")
    if not (0 <= args.random_cases <= 100_000):
        raise SystemExit("random cases must lie in [0,100000]")
    if not (1 <= args.random_length <= 10_000):
        raise SystemExit("random length must lie in [1,10000]")
    if not (3 <= args.periodic_length <= 10_000):
        raise SystemExit("periodic length must lie in [3,10000]")

    total_words = 0
    crossing_checks = 0
    local_checks = 0
    mutation = None
    for bits in words_depth_first(args.exhaustive_length):
        ok, ncross, nlocal, witness = check_walk(
            bits, args.widths, full_local_checks=True
        )
        if not ok:
            print("[FAIL] exhaustive multiplier-walk implication", bits)
            return 1
        total_words += 1
        crossing_checks += ncross
        local_checks += nlocal
        if mutation is None and witness is not None:
            mutation = witness

    rng = random.Random(args.seed)
    random_checks = 0
    for case in range(args.random_cases):
        bits = tuple(rng.getrandbits(1) for _ in range(args.random_length))
        ok, ncross, nlocal, witness = check_walk(
            bits, args.widths, full_local_checks=False
        )
        if not ok:
            print("[FAIL] random multiplier-walk implication", case)
            return 1
        random_checks += ncross + nlocal
        if mutation is None and witness is not None:
            mutation = witness

    max_periodic_nu, max_periodic_s = periodic_boundary(args.periodic_length)

    print(
        "[PASS] direct multiplier DFS:",
        f"{total_words} words of length {args.exhaustive_length};",
        f"{crossing_checks} exhaustive crossing checks;",
        f"{local_checks} strict/local checks",
    )
    print(
        "[PASS] deterministic random long walks:",
        f"{args.random_cases} words x {args.random_length};",
        f"{random_checks} checks; seed={args.seed}",
    )
    if mutation is None:
        print("[FAIL] factor-1.4 crossing mutation produced no witness")
        return 1
    width, n1, n2, bits = mutation
    print(
        "[PASS] mutation control fired:",
        f"W={width}, N1={n1}, N2={n2},",
        f"word={''.join(map(str, bits))}",
    )
    if max_periodic_nu > 1 or max_periodic_s > Fraction(1, 2):
        print(
            "[FAIL] periodic hypothesis-boundary control:",
            max_periodic_nu,
            max_periodic_s,
        )
        return 1
    print(
        "[PASS] omitted-hypothesis falsifier (100)^inf prefix:",
        f"length={args.periodic_length}, max nu={max_periodic_nu},",
        f"max S={max_periodic_s}; escape fails without nonperiodicity",
    )
    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

