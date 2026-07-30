#!/usr/bin/env python3
"""Independent exact-integer attack harness for frozen claim L683.

This does not reuse the first-cycle Garcia--Tal code.  Its two main primitives
are direct forward shortcut-T orbit scans and Abel (summation-by-parts)
telescoping over prefix counts.  The first-cycle keeper used dyadic block
majorants, a Chernoff certificate, and reverse parity-word lifts.

The finite scan attacks convention, synchronized-collision, multiplicity, and
summation-endpoint seams.  It cannot exhibit a genuinely divergent Collatz
orbit and therefore does not replace the analytic proof.
"""

from __future__ import annotations

import argparse
import math
import sys
from fractions import Fraction


SAMPLE_STARTS = (27, 97, 871, 6171, 77031, 142587)


def shortcut_t(x: int) -> int:
    if x < 1:
        raise ValueError("shortcut_t is defined only on positive integers")
    return (3 * x + 1) // 2 if x & 1 else x // 2


def hasse_3_2(x: int, odd_adjust: int) -> int:
    """The d=2,m=3,R={0,-1} specialization, with a mutation hook."""
    if x < 1:
        raise ValueError("H is defined only on positive integers")
    return (3 * x + odd_adjust) // 2 if x & 1 else x // 2


def iterate(x: int, depth: int) -> int:
    for _ in range(depth):
        x = shortcut_t(x)
    return x


def orbit_until_repeat_or_cap(start: int, cap: int) -> tuple[list[int], bool]:
    values: list[int] = []
    seen: set[int] = set()
    x = start
    for _ in range(cap):
        if x in seen:
            return values, True
        values.append(x)
        seen.add(x)
        x = shortcut_t(x)
    return values, False


def abel_rhs(values: list[int], *, drop_endpoint: bool) -> Fraction:
    """Compressed exact form of A(N)/N + sum A(n)/(n(n+1))."""
    points = sorted(set(values))
    if not points:
        return Fraction(0)
    n_max = points[-1]
    rhs = Fraction(0) if drop_endpoint else Fraction(len(points), n_max)
    for count, (left, next_left) in enumerate(
        zip(points, points[1:]), start=1
    ):
        # A(n)=count on left <= n < next_left.
        rhs += count * (Fraction(1, left) - Fraction(1, next_left))
    return rhs


def direct_set_sum(values: list[int]) -> Fraction:
    return sum((Fraction(1, x) for x in set(values)), Fraction(0))


def lcg_set(seed: int, count: int, modulus: int) -> list[int]:
    state = seed & ((1 << 31) - 1)
    result: set[int] = set()
    while len(result) < count:
        state = (1103515245 * state + 12345) & ((1 << 31) - 1)
        result.add(1 + state % modulus)
    return sorted(result)


def prefix_cap(n: int) -> int:
    """A toy sublinear inventory used for exhaustive Abel-bound testing."""
    return math.isqrt(n) + 1


def exhaustive_prefix_bound(width: int) -> tuple[int, int, Fraction, Fraction]:
    """Exhaust every subset of [1,width] satisfying A(n)<=isqrt(n)+1."""
    total = 1 << width
    feasible = 0
    maximum = Fraction(0)
    for mask in range(total):
        count = 0
        reciprocal = Fraction(0)
        ok = True
        for n in range(1, width + 1):
            if mask & (1 << (n - 1)):
                count += 1
                reciprocal += Fraction(1, n)
            if count > prefix_cap(n):
                ok = False
                break
        if ok:
            feasible += 1
            maximum = max(maximum, reciprocal)

    majorant = Fraction(prefix_cap(width), width)
    for n in range(1, width):
        majorant += Fraction(prefix_cap(n), n * (n + 1))
    if maximum > majorant:
        raise AssertionError(
            f"prefix-bound counterexample: {maximum} > {majorant}"
        )
    return total, feasible, maximum, majorant


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-start", type=int, default=6000)
    parser.add_argument("--steps", type=int, default=240)
    parser.add_argument("--sync-depth", type=int, default=19)
    parser.add_argument("--subset-width", type=int, default=16)
    parser.add_argument("--synthetic-seed", type=int, default=68320260730)
    parser.add_argument("--odd-adjust", type=int, default=1)
    parser.add_argument("--collision-shift", type=int, default=0)
    parser.add_argument("--drop-abel-endpoint", action="store_true")
    parser.add_argument("--duplicate-time-term", action="store_true")
    return parser.parse_args()


def require_bounds(args: argparse.Namespace) -> None:
    if not 1 <= args.max_start <= 100_000:
        raise ValueError("--max-start must lie in [1,100000]")
    if not 2 <= args.steps <= 2000:
        raise ValueError("--steps must lie in [2,2000]")
    if not 0 <= args.sync_depth <= 100:
        raise ValueError("--sync-depth must lie in [0,100]")
    if not 1 <= args.subset_width <= 22:
        raise ValueError("--subset-width must lie in [1,22]")
    if args.collision_shift not in (0, 1):
        raise ValueError("--collision-shift must be 0 or 1")


def run(args: argparse.Namespace) -> None:
    require_bounds(args)

    seam_limit = 4 * args.max_start
    for x in range(1, seam_limit + 1):
        got = hasse_3_2(x, args.odd_adjust)
        want = shortcut_t(x)
        if got != want:
            raise AssertionError(f"map seam at x={x}: H={got}, T={want}")
    print(
        "L683 MAP PASS -- "
        f"H_(3,2,{{0,-1}})(x)=T(x) for every 1<=x<={seam_limit}"
    )

    orbit_count = 0
    identity_count = 0
    nonrepeating_caps = 0
    needed = args.steps + args.sync_depth + args.collision_shift + 1
    for start in range(1, args.max_start + 1):
        values, repeated = orbit_until_repeat_or_cap(start, needed)
        orbit_count += 1
        if not repeated:
            nonrepeating_caps += 1
        usable = len(values) - args.sync_depth - args.collision_shift
        if usable <= 0:
            continue
        for index in range(usable):
            for depth in range(args.sync_depth + 1):
                right_index = index + depth + args.collision_shift
                if right_index >= len(values):
                    break
                left = iterate(values[index], depth)
                right = values[right_index]
                if left != right:
                    raise AssertionError(
                        "synchronized-index seam at "
                        f"start={start},i={index},k={depth}: "
                        f"T^k(x_i)={left}, x_(i+k+shift)={right}"
                    )
                identity_count += 1
        # Before the first repeat, synchronized images at equal depths cannot
        # collide: they are later members of the same repeat-free prefix.
        for depth in range(args.sync_depth + 1):
            images = [iterate(x, depth) for x in values[:usable]]
            if len(images) != len(set(images)):
                raise AssertionError(
                    f"synchronized collision at start={start},depth={depth}"
                )
    print(
        "L683 SYNCHRONY PASS -- "
        f"starts=1..{orbit_count}, steps<={needed}, "
        f"identities={identity_count}, cap-without-repeat={nonrepeating_caps}"
    )

    abel_sets: list[list[int]] = []
    for start in SAMPLE_STARTS:
        values, _ = orbit_until_repeat_or_cap(start, args.steps)
        abel_sets.append(values)
    abel_sets.append(lcg_set(args.synthetic_seed, 137, 200_003))
    for set_index, values in enumerate(abel_sets):
        direct = direct_set_sum(values)
        rhs = abel_rhs(values, drop_endpoint=args.drop_abel_endpoint)
        if direct != rhs:
            raise AssertionError(
                f"Abel endpoint seam on set={set_index}: direct={direct}, rhs={rhs}"
            )
        time_values = list(values)
        if args.duplicate_time_term:
            time_values.append(values[0])
        time_sum = sum((Fraction(1, x) for x in time_values), Fraction(0))
        if len(time_values) == len(set(values)) and time_sum != direct:
            raise AssertionError(
                f"time/set mismatch on repeat-free set={set_index}"
            )
        if args.duplicate_time_term and time_sum == direct:
            raise AssertionError("duplicate-time mutation was not detected")
        if args.duplicate_time_term:
            raise AssertionError(
                f"time multiplicity seam on set={set_index}: "
                f"time={time_sum}, set={direct}"
            )
    print(
        "L683 ABEL PASS -- "
        f"exact prefix-count identity on {len(abel_sets)} sets; "
        f"synthetic-seed={args.synthetic_seed}"
    )

    total, feasible, maximum, majorant = exhaustive_prefix_bound(
        args.subset_width
    )
    print(
        "L683 PREFIX-BOUND PASS -- "
        f"subsets={total}, feasible={feasible}, "
        f"max-sum={maximum.numerator}/{maximum.denominator}, "
        f"Abel-majorant={majorant.numerator}/{majorant.denominator}"
    )
    print(
        "L683 FAILING INPUTS -- --odd-adjust=-1; --collision-shift=1; "
        "--drop-abel-endpoint; --duplicate-time-term"
    )
    print(
        "L683 OVERALL PASS -- no convention, synchronized-collision, "
        "multiplicity, or Abel-endpoint counterexample in the bounded domain"
    )


def main() -> int:
    args = parse_args()
    try:
        run(args)
    except (AssertionError, ValueError) as exc:
        print(f"L683 FAIL -- {exc}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
