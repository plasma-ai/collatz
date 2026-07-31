#!/usr/bin/env python3
"""Independent audit of the norm theorem and crossover consequences."""

from __future__ import annotations

import argparse
import math
from fractions import Fraction
from itertools import combinations

from exact_common import matrix_mul, matrix_pow, perron_data, word_matrix


def mixed_lt(a: int, t: int) -> bool:
    """Certify (1+sqrt(2))^a phi^(t-a) < 2^t by rational intervals."""

    scale = 10**45
    lo2 = math.isqrt(2 * scale * scale)
    lo5 = math.isqrt(5 * scale * scale)
    s_lo = Fraction(scale + lo2, scale)
    s_hi = Fraction(scale + lo2 + 1, scale)
    p_lo = Fraction(scale + lo5, 2 * scale)
    p_hi = Fraction(scale + lo5 + 1, 2 * scale)
    target = Fraction(2) ** t
    if s_hi**a * p_hi ** (t - a) < target:
        return True
    if s_lo**a * p_lo ** (t - a) > target:
        return False
    raise AssertionError("algebraic brackets are too coarse")


def word_from_positions(t: int, positions: tuple[int, ...]) -> tuple[int, ...]:
    chosen = set(positions)
    return tuple(2 if i in chosen else 1 for i in range(t))


def survives(word: tuple[int, ...] | list[int]) -> bool:
    return perron_data(word)[2] < 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--control",
        choices=["certificate_6_8", "reverse_sigma", "density_decides_order"],
    )
    args = ap.parse_args()

    scale = 10**6
    uppers = [math.isqrt(n * scale * scale) + 1 for n in (2, 5, 10)]
    bound = 68 * scale // 10 if args.control == "certificate_6_8" else 7 * scale
    if sum(uppers) >= bound:
        raise AssertionError(
            f"integer square-root certificate fails: {sum(uppers)}/{scale} "
            f"is not below {bound}/{scale}"
        )

    # The endpoint cases in the strict inequality need separate sentences:
    # a=0 gives 1 < (2/phi)^t for t>0; a=t/2 uses the strict base
    # inequality with equal exponents.  No claim is made for the empty word.
    if args.control == "reverse_sigma":
        if mixed_lt(5297, 10000):
            raise AssertionError("planted reversed sigma inequality")
        raise AssertionError("5297/10000 is above, not below, sigma*")
    if not mixed_lt(5296, 10000) or mixed_lt(5297, 10000):
        raise AssertionError("sigma bracket direction failed")

    period = (2, 2, 1, 2, 1, 2, 1)
    pm = word_matrix(tuple(reversed(period)))
    ptr, pdet, pf = perron_data(period)
    if (pm, ptr, pdet, pf) != ((97, 41, 71, 30), 127, -1, 127):
        raise AssertionError(f"period certificate moved: {pm, ptr, pdet, pf}")

    blocked = tuple([2] * 7 + [1] * 6)
    btr, bdet, bf = perron_data(blocked)
    if (word_matrix(blocked)[0], btr, bdet, bf) != (
        6656,
        8358,
        -1,
        -1359873,
    ):
        raise AssertionError("blocked-word K/trace certificate moved")

    survivors_13: list[tuple[int, ...]] = []
    for pos in combinations(range(13), 7):
        word = word_from_positions(13, pos)
        if survives(word):
            survivors_13.append(word)
    rotations = {
        blocked[i:] + blocked[:i] for i in range(len(blocked))
    }
    if len(survivors_13) != 13 or set(survivors_13) != rotations:
        raise AssertionError("(13,7) survivor classification moved")

    half_failures = 0
    for t in range(2, 13):
        if t % 2:
            continue
        for pos in combinations(range(t), t // 2):
            half_failures += int(survives(word_from_positions(t, pos)))
    if half_failures:
        raise AssertionError(f"density-1/2 survivor found: {half_failures}")

    surv_1810: list[tuple[int, ...]] = []
    fail_1810: list[tuple[int, ...]] = []
    for pos in combinations(range(18), 10):
        word = word_from_positions(18, pos)
        (surv_1810 if survives(word) else fail_1810).append(word)
    fails_1811 = sum(
        not survives(word_from_positions(18, pos))
        for pos in combinations(range(18), 11)
    )
    if (len(surv_1810), len(fail_1810), fails_1811) != (33201, 10557, 0):
        raise AssertionError(
            "t=18 band moved: "
            f"{len(surv_1810)}/{len(fail_1810)}/{fails_1811}"
        )
    if args.control == "density_decides_order":
        if surv_1810 and fail_1810:
            raise AssertionError(
                "same density 10/18 has both Perron outcomes; density does not decide"
            )
        raise AssertionError("planted density-only classification unexpectedly held")

    explicit_fail = tuple(map(int, "222222121212121111"))
    trf, detf, ff = perron_data(explicit_fail)
    if (sum(x == 2 for x in explicit_fail), trf, detf, ff) != (
        10,
        257579,
        1,
        1196687361,
    ):
        raise AssertionError(f"explicit order counter-witness moved: {trf, detf, ff}")
    if not ((1 << 18) * 2 > trf and ff > 0):
        raise AssertionError("vertex/sign conditions do not prove lambda < 2^18")

    # A blocked family already improves the finite upper witness.  More
    # importantly, diagonalizing M(2)^a M(1)^b gives
    # log(lambda)/t -> sigma log(1+sqrt2)+(1-sigma)log(phi), with a
    # positive eigenvector-overlap coefficient.  Hence survivors exist for
    # every fixed sigma > sigma* at sufficiently large scale.  Combined with
    # the norm lower exclusion, the infimum crossover equals sigma*, rather
    # than lying strictly above it.
    block98 = tuple([2] * 52 + [1] * 46)
    tr98, det98, f98 = perron_data(block98)
    if f98 >= 0:
        raise AssertionError("52/98 blocked witness should survive")

    print(
        "PASS norm_certificate "
        f"sqrt_sum_upper={sum(uppers)}/{scale} "
        "phi(1+sqrt2)<4; endpoint a=0 separated; a=t/2 strict"
    )
    print(
        "PASS sigma_bracket "
        "(1+sqrt2)^5296*phi^4704 < 2^10000 < "
        "(1+sqrt2)^5297*phi^4703"
    )
    print(
        "PASS finite_census "
        "period_trace=127 period_det=-1 f128=127 "
        "survivors_13_7=13 failures_18_11=0 "
        f"band_18_10={len(surv_1810)}_survive/{len(fail_1810)}_fail"
    )
    print(
        "FINDING density_consequence_false "
        f"word={''.join(map(str, explicit_fail))} density=10/18=5/9 "
        f"trace={trf} det={detf} f(2^18)={ff}>0, so lambda<2^18; "
        "5/9>7/13, refuting page line 330 under either crossover reading"
    )
    print(
        "FINDING crossover_lower_endpoint "
        "natural infimum definition gives crossover=sigma*: "
        "norm bound excludes below; positive eigenvector overlap for "
        "M(2)^a M(1)^b supplies survivors at every fixed density above; "
        f"finite witness 52/98 survives with trace={tr98} det={det98} f={f98}"
    )


if __name__ == "__main__":
    main()
