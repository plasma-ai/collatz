#!/usr/bin/env python3
"""Deterministic exact-arithmetic evidence for L562.

Quick mode exhausts every odd 00-free x with 3 <= x < 2^18.
Full mode exhausts every odd 00-free x with 3 <= x < 2^22.
The default is full mode; ``--full`` selects it explicitly.

Expected runtime on an ordinary laptop: below one second in quick mode and
below five seconds in full mode.  No third-party packages, randomness, floating
point, cached outputs, or network access are used.

This finite program corroborates the stated grids.  The universal quantifiers
in L562 are carried by the elementary proof, not by this computation.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import NoReturn


class CheckFailure(RuntimeError):
    """A named evidence leg found a discrepancy."""


def fail(leg: str, detail: str) -> NoReturn:
    raise CheckFailure(f"{leg}: {detail}")


def require(condition: bool, leg: str, detail: str) -> None:
    if not condition:
        fail(leg, detail)


def v2(n: int) -> int:
    """The 2-adic valuation of a positive integer."""

    require(n > 0, "arithmetic", f"v2 received nonpositive n={n}")
    return (n & -n).bit_length() - 1


def syracuse(x: int) -> tuple[int, int, int]:
    """Return (S(x), v_2(3x+1), 3x+1) using exact integer arithmetic."""

    require(x > 0 and x % 2 == 1, "arithmetic", f"nonpositive/even x={x}")
    y = 3 * x + 1
    valuation = v2(y)
    return y >> valuation, valuation, y


def is_00_free(x: int) -> bool:
    """Whether the canonical binary word of x contains no adjacent 00."""

    return x > 0 and "00" not in f"{x:b}"


def blocks_msb(x: int) -> tuple[int, ...]:
    """Lengths (a_0,...,a_m) of the one-blocks, most significant first."""

    require(
        x > 0 and x % 2 == 1 and is_00_free(x),
        "block_parser",
        f"x={x} is not a positive odd 00-free integer",
    )
    blocks = tuple(len(block) for block in f"{x:b}".split("0"))
    require(
        all(length >= 1 for length in blocks),
        "block_parser",
        f"empty block for x={x}",
    )
    return blocks


def has_saturated_shape(x: int) -> bool:
    """The raw word predicate x = 1^a(01)^m, including boundary x=1."""

    if x <= 0 or x % 2 == 0 or not is_00_free(x):
        return False
    return all(length == 1 for length in blocks_msb(x)[1:])


def is_nonboundary_saturated(x: int) -> bool:
    """The L562 dynamical stratum: saturated shape and x>1."""

    return x > 1 and has_saturated_shape(x)


def seam_prediction(x: int) -> int:
    """The positional-seam prediction for the integer 3x+1.

    For a 00-free odd x of bit length L it sets digit L+1, sets digit i
    (1 <= i <= L-1) exactly when adjacent input digits i and i-1 agree,
    and leaves digits 0 and L zero.
    """

    length = x.bit_length()
    predicted = 1 << (length + 1)
    for i in range(1, length):
        if ((x >> i) & 1) == ((x >> (i - 1)) & 1):
            predicted |= 1 << i
    return predicted


def saturated_word(a: int, m: int) -> int:
    require(a >= 1 and m >= 0, "word_constructor", f"a={a}, m={m}")
    return int("1" * a + "01" * m, 2)


def max_consecutive(values: list[int], predicate) -> int:
    longest = 0
    run = 0
    for value in values:
        if predicate(value):
            run += 1
            longest = max(longest, run)
        else:
            run = 0
    return longest


def orbit_until(start: int, stop: int, leg: str) -> list[int]:
    """Compute the odd Syracuse stretch from start through its first stop."""

    values = [start]
    seen = {start}
    while values[-1] != stop:
        nxt, _, _ = syracuse(values[-1])
        require(nxt not in seen, leg, f"cycle before {stop}: next={nxt}")
        values.append(nxt)
        seen.add(nxt)
        require(len(values) <= 10_000, leg, f"failed to reach {stop}")
    return values


@dataclass(frozen=True)
class GridStats:
    inputs: int
    surviving: int
    branch_a_ge_2: int
    branch_a_eq_1: int
    reentries: int
    max_00_free_run: int


def check_seam_sharpness() -> None:
    leg = "seam"
    x = 9
    truth = 3 * x + 1
    predicted = seam_prediction(x)
    require(not is_00_free(x), leg, "x=9 unexpectedly 00-free")
    require(truth == 28, leg, f"3*9+1={truth}, expected 28")
    require(predicted == 36, leg, f"prediction at x=9 is {predicted}, expected 36")
    require(predicted != truth, leg, "seam formula unexpectedly holds at x=9")


def check_sign_site_witnesses() -> None:
    leg = "branch_a_eq_1"
    for m, x, expected_v in zip(
        range(1, 5),
        (5, 21, 85, 341),
        (4, 6, 8, 10),
        strict=True,
    ):
        sx, valuation, y = syracuse(x)
        require(x == saturated_word(1, m), leg, f"witness word mismatch x={x}")
        require(x == ((1 << (2 * m + 2)) - 1) // 3, leg, f"closed form x={x}")
        require(y == 1 << (2 * m + 2), leg, f"power equality x={x}, y={y}")
        require(valuation == expected_v == 2 * m + 2, leg, f"x={x}, v={valuation}")
        require(valuation != 2 * m + 1, leg, f"false formula survived x={x}")
        require(sx == 1, leg, f"x={x}, S(x)={sx}")


def check_tight_and_boundary_examples() -> None:
    leg = "stretch"
    for start in (13, 53):
        first, _, _ = syracuse(start)
        second, _, _ = syracuse(first)
        require(first == 5 and second == 1, leg, f"tight orbit from {start}")
        require(
            is_nonboundary_saturated(start) and is_nonboundary_saturated(first),
            leg,
            f"tight pair not saturated from {start}",
        )

    boundary = [5]
    for _ in range(3):
        boundary.append(syracuse(boundary[-1])[0])
    require(boundary == [5, 1, 1, 1], leg, f"boundary orbit={boundary}")
    require(
        all(has_saturated_shape(x) for x in boundary),
        leg,
        "boundary shape predicate is not vacuously true at 1",
    )
    require(
        boundary[0] > 1 and any(x == 1 for x in boundary[1:]),
        leg,
        "boundary does not falsify the initial-only >1 hypothesis",
    )


def check_total_count_fences() -> None:
    leg = "fence_total_count"
    orbit7 = orbit_until(7, 5, leg)
    require(
        orbit7 == [7, 11, 17, 13, 5],
        leg,
        f"unexpected 7 stretch: {orbit7}",
    )
    sat7 = [x for x in orbit7 if is_nonboundary_saturated(x)]
    require(sat7 == [7, 13, 5], leg, f"7 saturated points={sat7}")
    require(
        max_consecutive(orbit7, is_nonboundary_saturated) == 2,
        leg,
        "7 stretch consecutive run is not 2",
    )

    orbit1819 = orbit_until(1819, 5, leg)
    require(all(x > 1 for x in orbit1819), leg, "1819 stretch meets boundary early")
    sat1819 = [x for x in orbit1819 if is_nonboundary_saturated(x)]
    require(
        sat1819 == [2047, 127, 29, 13, 5],
        leg,
        f"1819 saturated points={sat1819}",
    )
    require(
        max_consecutive(orbit1819, is_nonboundary_saturated) == 2,
        leg,
        "1819 stretch has a saturated run longer than 2",
    )


def check_image_independence(limit: int) -> int:
    """Explicitly check that the normalized a>=2 image is independent of m."""

    leg = "branch_a_ge_2"
    comparisons = 0
    max_a = limit.bit_length() - 1
    for a in range(2, max_a + 1):
        images: set[int] = set()
        observed: list[tuple[int, int]] = []
        m = 0
        while True:
            x = saturated_word(a, m)
            if x >= limit:
                break
            sx, valuation, _ = syracuse(x)
            images.add(sx)
            observed.append((m, valuation))
            m += 1
        if observed:
            expected_image = 3 * (1 << (a - 1)) - 1
            require(images == {expected_image}, leg, f"a={a}, images={images}")
            require(
                observed == [(m0, 2 * m0 + 1) for m0, _ in observed],
                leg,
                f"a={a}, valuation sequence={observed}",
            )
            comparisons += max(0, len(observed) - 1)
    return comparisons


def check_grid(limit: int) -> GridStats:
    counts = {
        "inputs": 0,
        "surviving": 0,
        "branch_a_ge_2": 0,
        "branch_a_eq_1": 0,
        "reentries": 0,
    }
    max_free_run = 0

    for x in range(3, limit, 2):
        if not is_00_free(x):
            continue
        counts["inputs"] += 1
        blocks = blocks_msb(x)
        a = blocks[0]
        m = len(blocks) - 1
        survives = all(length == 1 for length in blocks[1:])
        sx, valuation, y = syracuse(x)

        require(
            seam_prediction(x) == y,
            "seam",
            f"x={x}, predicted={seam_prediction(x)}, truth={y}",
        )
        require(
            is_00_free(sx) == survives,
            "dichotomy",
            f"x={x}, blocks={blocks}, S(x)={sx}",
        )

        if survives:
            counts["surviving"] += 1
            require(
                x == saturated_word(a, m),
                "dichotomy",
                f"surviving reconstruction x={x}, a={a}, m={m}",
            )
            if a >= 2:
                counts["branch_a_ge_2"] += 1
                expected_image = 3 * (1 << (a - 1)) - 1
                expected_y = (1 << (2 * m + 1)) * expected_image
                require(y == expected_y, "branch_a_ge_2", f"x={x}, y={y}")
                require(
                    valuation == 2 * m + 1,
                    "branch_a_ge_2",
                    f"x={x}, v={valuation}, m={m}",
                )
                require(
                    sx == expected_image,
                    "branch_a_ge_2",
                    f"x={x}, S(x)={sx}, expected={expected_image}",
                )
                require(
                    f"{sx:b}" == "10" + "1" * (a - 1),
                    "branch_a_ge_2",
                    f"x={x}, image word={sx:b}, a={a}",
                )
            else:
                counts["branch_a_eq_1"] += 1
                require(m >= 1, "branch_a_eq_1", f"x={x} has a=1, m={m}")
                expected_power = 1 << (2 * m + 2)
                require(
                    x == (expected_power - 1) // 3,
                    "branch_a_eq_1",
                    f"x={x}, closed form mismatch",
                )
                require(
                    y == expected_power,
                    "branch_a_eq_1",
                    f"x={x}, y={y}, expected={expected_power}",
                )
                require(
                    valuation == 2 * m + 2,
                    "branch_a_eq_1",
                    f"x={x}, v={valuation}, m={m}",
                )
                require(
                    valuation != 2 * m + 1,
                    "branch_a_eq_1",
                    f"false unrestricted valuation holds at x={x}",
                )
                require(sx == 1, "branch_a_eq_1", f"x={x}, S(x)={sx}")

            reenters = is_nonboundary_saturated(sx)
            require(
                reenters == (a == 2),
                "reentry",
                f"x={x}, a={a}, S(x)={sx}, reenters={reenters}",
            )
            if a == 2:
                counts["reentries"] += 1
                require(sx == 5, "reentry", f"x={x}, a=2, S(x)={sx}")

            if reenters and sx > 1:
                s2x, _, _ = syracuse(sx)
                require(
                    s2x == 1,
                    "stretch",
                    f"x={x}, S(x)={sx}, S^2(x)={s2x}",
                )

        # Robustness rider: no three consecutive 00-free odd points > 1
        # may start at a grid point.  Images themselves need not lie in-grid.
        if sx > 1 and is_00_free(sx):
            s2x, _, _ = syracuse(sx)
            if s2x > 1 and is_00_free(s2x):
                fail("stretch_00_free", f"three-point run {x}, {sx}, {s2x}")
            max_free_run = max(max_free_run, 2)
        else:
            max_free_run = max(max_free_run, 1)

    return GridStats(max_00_free_run=max_free_run, **counts)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--quick",
        action="store_true",
        help="exhaust odd 00-free 3 <= x < 2^18",
    )
    mode.add_argument(
        "--full",
        action="store_true",
        help="exhaust odd 00-free 3 <= x < 2^22 (the default)",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    exponent = 18 if args.quick else 22
    limit = 1 << exponent
    expected = {
        18: GridStats(
            inputs=6763,
            surviving=89,
            branch_a_ge_2=81,
            branch_a_eq_1=8,
            reentries=9,
            max_00_free_run=2,
        ),
        22: GridStats(
            inputs=46366,
            surviving=131,
            branch_a_ge_2=121,
            branch_a_eq_1=10,
            reentries=11,
            max_00_free_run=2,
        ),
    }

    print(f"L562 exact evidence: mode={'quick' if args.quick else 'full'}")
    print(f"domain: odd 00-free x with 3 <= x < 2^{exponent}")

    try:
        check_seam_sharpness()
        print("[pass] seam: bit-for-bit grid identity; x=9 sharpness witness")

        check_sign_site_witnesses()
        print("[pass] branch_a_eq_1: 5,21,85,341 refute v=2m+1")

        check_tight_and_boundary_examples()
        print("[pass] stretch: tight pairs and 5,1,1,1 boundary")

        check_total_count_fences()
        print("[pass] fence_total_count: 7 and 1819 stretches")

        comparisons = check_image_independence(limit)
        print(
            "[pass] branch_a_ge_2: normalized-image m-independence "
            f"({comparisons} cross-m comparisons)"
        )

        stats = check_grid(limit)
        require(
            stats == expected[exponent],
            "counts",
            f"observed={stats}, expected={expected[exponent]}",
        )
        print("[pass] seam: every grid input")
        print("[pass] dichotomy: both directions on every grid input")
        print("[pass] branch_a_ge_2: formulas and image words on every survivor")
        print("[pass] branch_a_eq_1: power equality and false-formula refutation")
        print("[pass] reentry: non-boundary re-entry iff a=2, image 5")
        print("[pass] stretch: local two-consecutive and 00-free robustness")
        print(f"[pass] counts: {stats}")
    except CheckFailure as error:
        print(f"[FAIL] {error}")
        return 1

    print("L562 finite corroboration complete; universality rests on _proof.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
