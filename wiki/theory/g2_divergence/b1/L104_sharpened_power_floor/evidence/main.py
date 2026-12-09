#!/usr/bin/env python3
"""Evidence for L104 (sharpened power-law size floor at 27/64).

What this checks
----------------
The claim is conditional on B nonempty, so its B-side inequality
N_B(x) >= P_{m'}(x) rests on a hypothetical witness and is NOT
machine-checkable; the consumed sharpened floor's certificate lives
with its own claim (L52). Everything this claim adds is checked
here, exactly:

1. The constant c_*: the exact rational is pinned
   (numerator/denominator), and its decimal parenthetical is
   certified as an enclosure by integer cross-multiplication:
   3.7371e-3 < c_* < 3.7373e-3, and c_* < 1/4 (the constant drops
   vs L81).
2. The exponent comparison 27/64 > 9/40 by integer
   cross-multiplication (27*40 > 64*9), and the crossover exponent
   27/64 - 9/40 = 63/320.
3. The exact integer crossover vs L81: c_* t^(27/64) >= (1/4)
   t^(9/40) iff t^63 (4a)^320 >= b^320 (c_* = a/b), pure integers.
   The least integer t satisfying it is computed by binary search
   and checked to lie in (1.86e9, 1.88e9) -- certifying the claimed
   ~1.87e9 -- with the comparison strictly failing at t* - 1 and
   holding at t*.
4. Bridge hygiene (shared with L81, re-checked so this claim's
   chain is green standalone): odd m gives 3m + 1 == 1 (mod 3) and
   even (exhaustively for m <= N); the forward C-orbit of 1 is the
   cycle 1 -> 4 -> 2 -> 1.
5. The theorem's inequality (iii), right half, end-to-end at real-x
   resolution: for a battery of odd m, with m' = 3m + 1, enumerate
   Pred(m') cap [1, X] by forward sweep and check
   P_{m'}(x) >= c_* (x/(3m+1))^(27/64) for ALL real x in [m', X]
   via the arrival-point reduction: on [p_i, p_{i+1}) the count is
   the constant i and the floor is increasing, so the pure-integer
   check i^64 b^64 (m')^27 >= a^64 p_{i+1}^27 at each consecutive
   arrival > m' (plus the tail at X) covers every real x.
   Membership uses forward orbits (an undercount only makes the
   check harder, so passing is a-fortiori valid). The battery
   exercises the even-root coverage (every m' is even).
6. Sterile control (the 3-does-not-divide hypothesis is
   load-bearing at this exponent too): for the sterile roots
   m = 3, 9 the exact logarithmic count P_m(m 2^60) = 61 of L40's
   Lemma B(ii) VIOLATES the claimed sharpened floor at x = m 2^60,
   as a pure integer comparison.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.3 s (--quick), ~9 s (default = full; the cost splits
between the forward-sweep enumeration of Pred(m') up to X = 2^18
per root and the exact big-integer floor comparisons at every
arrival, b^64 having ~1750 digits).
"""

from __future__ import annotations

import sys

from tools import Checker, c_step, evidence_parser

# c_* = A / B, the certified absolute constant of the consumed
# sharpened floor (L52), pinned exactly.
C_STAR_NUM = 8095023335726428583502783
C_STAR_DEN = 2166063406385685928716795904

# ------------------------------------------------------------- orbit


def reaches(n: int, target: int, cache: dict[int, bool], cap: int = 10**4) -> bool:
    """Return whether the C-orbit of n hits target (memoized on orbit values).

    Exhaustion counts as False (undercount: a-fortiori valid for
    lower-bound checks).
    """
    path = []
    v = n
    for _ in range(cap):
        if v == target:
            hit = True
            break
        if v in cache:
            hit = cache[v]
            break
        path.append(v)
        if v == 1 and target not in (1, 2, 4):
            hit = False
            break
        v = c_step(v)
    else:
        hit = False
    for u in path:
        cache[u] = hit
    return hit


def predecessor_arrivals(m: int, x_max: int) -> list[int]:
    """Return sorted list of Pred(m) cap [1, x_max] by forward sweep."""
    cache = {}
    return [n for n in range(1, x_max + 1) if reaches(n, m, cache)]


# ------------------------------------------------------------ checks


def check_constant(checker: Checker) -> None:
    """Check the c_* rational enclosure and comparison with L81."""
    a, b = C_STAR_NUM, C_STAR_DEN
    checker.check(
        'c_* enclosure: 3.7371e-3 < c_* < 3.7373e-3', 37371 * b < a * 10**7 < 37373 * b
    )
    checker.check('constant drops vs L81: c_* < 1/4', 4 * a < b)


def check_exponents(checker: Checker) -> None:
    """Check the exponent comparison and crossover exponent identity."""
    checker.check(
        'exponent rises: 27/64 > 9/40 (27*40 > 64*9)',
        27 * 40 > 64 * 9,
        f'{27 * 40} > {64 * 9}',
    )
    checker.check(
        'crossover exponent: 27/64 - 9/40 = 63/320',
        (27 * 40 - 9 * 64) * 320 == 63 * 64 * 40,
    )


def sharpened_beats_l81(t: int) -> bool:
    """Return whether c_* t^(27/64) >= (1/4) t^(9/40) via exact integers.

    Equivalent to t^63 (4a)^320 >= b^320 for positive integer t.
    """
    return t**63 * (4 * C_STAR_NUM) ** 320 >= C_STAR_DEN**320


def check_crossover(checker: Checker) -> None:
    """Check the exact integer crossover t* against L81."""
    lo, hi = 1, 4 * 10**9  # sharpened floor loses at 1, wins by 4e9
    bracket_ok = not sharpened_beats_l81(lo) and sharpened_beats_l81(hi)
    checker.check(
        'crossover bracket: sharpened floor loses at 1 and wins by 4e9',
        bracket_ok,
    )
    if not bracket_ok:
        raise RuntimeError('crossover binary-search bracket failed')
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if sharpened_beats_l81(mid):
            hi = mid
        else:
            lo = mid
    t_star = hi
    checker.check(
        'crossover: least integer t with c_* t^(27/64) >= '
        f'(1/4) t^(9/40) is t* = {t_star}, strictly failing '
        'at t* - 1',
        sharpened_beats_l81(t_star) and not sharpened_beats_l81(t_star - 1),
    )
    checker.check(
        'crossover certifies the claimed ~1.87e9: 1.86e9 < t* < 1.88e9',
        186 * 10**7 < t_star < 188 * 10**7,
    )


def check_bridge(checker: Checker, n_max: int) -> None:
    """Check bridge congruence hygiene and the forward C-orbit of 1."""
    ok = all(
        c_step(m) == 3 * m + 1 and (3 * m + 1) % 3 == 1 and (3 * m + 1) % 2 == 0
        for m in range(1, n_max + 1, 2)
    )
    checker.check(f'bridge: odd m has C(m) = 3m+1 == 1 (mod 3), even, m <= {n_max}', ok)
    orbit = [1, c_step(1), c_step(c_step(1)), c_step(c_step(c_step(1)))]
    checker.check(
        'bridge: forward C-orbit of 1 is the cycle 1 -> 4 -> 2 -> 1',
        orbit == [1, 4, 2, 1],
    )


def check_floor_at_shifted_roots(
    checker: Checker, witnesses: list[int], x_max: int
) -> None:
    """Check inequality (iii), right half, across real x in [m', X].

    Checks P_{m'}(x) >= c_* (x/(3m+1))^(27/64) for all real x in [m', X],
    m' = 3m + 1, via arrival points -- on [p_i, p_{i+1}) the count is
    the constant i and the floor is increasing, so it suffices that
    i^64 b^64 (m')^27 >= a^64 p_{i+1}^27 at every consecutive pair
    with p_{i+1} > m', plus the tail at X.
    """
    a64, b64 = C_STAR_NUM**64, C_STAR_DEN**64
    for m in witnesses:
        mp = 3 * m + 1
        arrivals = predecessor_arrivals(mp, x_max)
        ok = mp in arrivals  # P_{m'}(m') >= 1 and c_* < 1
        lhs_const = b64 * mp**27
        for i in range(1, len(arrivals)):
            if arrivals[i] <= mp:
                continue  # interval below the claim's range x >= m'
            if i**64 * lhs_const < a64 * arrivals[i] ** 27:
                ok = False
                break
        if len(arrivals) ** 64 * lhs_const < a64 * x_max**27:
            ok = False
        checker.check(
            f'floor (iii): all real x in [{mp}, {x_max}], '
            f"even root m' = {mp} (P = {len(arrivals)})",
            ok,
        )


def check_sterile_control(checker: Checker) -> None:
    """Check that sterile roots violate the sharpened floor."""
    a, b = C_STAR_NUM, C_STAR_DEN
    ok = True
    for m in (3, 9):
        count = 61  # P_m(m * 2^60) = floor(log2(2^60)) + 1 exactly
        x = m * 2**60
        if not (count * b) ** 64 * m**27 < a**64 * x**27:
            ok = False
    checker.check(
        'sterile control: sharpened floor VIOLATED at '
        'x = m 2^60 for m = 3, 9 (log count loses to the '
        'power)',
        ok,
    )


def main() -> int:
    """Run all L104 verification checks."""
    arguments = evidence_parser(
        'Verify L104: the machine-checkable chain of the sharpened '
        'power-law size floor (constant c_*, exponent and crossover '
        'arithmetic, bridge hygiene, end-to-end floor at shifted '
        'roots, sterile control). The B-side inequality N_B >= '
        "P_{m'} is conditional on a hypothetical bad element and is "
        "not machine-checkable; the consumed floor's certificate "
        'lives with L52.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    n_max = 10_000 if quick else 200_000
    witnesses = [1, 5, 7] if quick else [1, 5, 7, 11, 25, 995]
    x_max = 2**13 if quick else 2**18

    check_constant(checker)
    check_exponents(checker)
    check_crossover(checker)
    check_bridge(checker, n_max)
    check_floor_at_shifted_roots(checker, witnesses, x_max)
    check_sterile_control(checker)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
