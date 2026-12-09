#!/usr/bin/env python3
"""Evidence for L172 (rational genfun periodicity, Lemma A).

What this checks
----------------
1. Realization table (the expanding-cycle branch): for the three
   3x-1 C-norm cycles (seeds 1, 5, 17), the trivial 3x+1 cycle, the
   k = +1 negative-seed mirrors (-1, -5, -17), the 3x-1 T-norm fixed
   point 1, and 5x+1 cycles under both normalizations: exact
   return-map data -- period P, odd count o, halving count e with
   e = sigma*o + (P - o) >= 1, the composite affine map
   (a^o x + c)/2^e by exact composition, multiplier q = a^o/2^e != 1
   with v_2(q) = -e <= -1, fixed point x* = c/(2^e - a^o) with odd
   denominator, equal to the cycle member the composite starts from;
   the expected multipliers 3/2, 9/8, 2187/2048 (expanding) and 3/4
   (contracting); both branches realized; the full period-18 member
   list of the 17-cycle as displayed in _proof.md; and the k = -1 to
   k = +1 negative-seed mirror identity, membershipwise.
2. C1 easy half as an exact formal identity: for every eventually
   periodic sample orbit (all six covered systems (a, k, sigma) in
   {3x+1, 3x-1, 5x+1} x {C, T}, positive and negative seeds), with
   preperiod s and minimal period p, the coefficients of
   (1 - z^p) F_n vanish from degree s + p on (checked to a horizon):
   a_{m+p} = a_m for all m >= s.
3. Onset sharpening (the Step-5 by-product in _proof.md): the parity
   word's eventual minimal period equals the orbit's, and the
   minimal onsets agree (word-periodicity onset = orbit preperiod),
   on every sample.
4. Structure: under sigma = 0 no two consecutive odd values occur;
   under sigma = 1 an odd-to-odd step occurs (non-vacuity witness);
   e >= 1 on every sampled cycle word.
5. Divergent-side control (C2 consistency; exhaustion is data): the
   5x+1 C-norm orbit of 7 revisits no value within the horizon, so
   no eventually-periodic shape with preperiod + period below the
   horizon fits it -- consistent with, never a proof of, C2.
6. Mutation controls (the harness can fail): shifting the onset
   below the minimum or perturbing the period must break the leg-2
   identity; a wrong fixed point must fail the return-map equation.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass. Runtime: ~0.05 s (--quick), ~0.1 s
(default; the difference is sample breadth and horizons).
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction
from typing import Any

from tools import Checker, evidence_parser

# ------------------------------------------------------------- the map

SYSTEMS = (  # (a, k, sigma) covering 3x+1, 3x-1, 5x+1, both norms
    (3, 1, 0),
    (3, 1, 1),
    (3, -1, 0),
    (3, -1, 1),
    (5, 1, 0),
    (5, 1, 1),
)


def u_step(x: Any, a: Any, k: Any, sigma: Any) -> Any:
    """One step of U(x) = (ax+k)/2^sigma (x odd), x/2 (x even)."""
    if x % 2:
        return (a * x + k) // 2**sigma
    return x // 2


def orbit_data(n: Any, a: Any, k: Any, sigma: Any, max_steps: Any) -> Any:
    """Iterate U from n until a value repeats; return (values, preperiod, period) with values covering the full rho shape, or (values, None, None) at horizon exhaustion."""
    values, seen = [], {}
    x = n
    for m in range(max_steps + 1):
        if x in seen:
            return values, seen[x], m - seen[x]
        seen[x] = m
        values.append(x)
        x = u_step(x, a, k, sigma)
    return values, None, None


def extend(values: Any, a: Any, k: Any, sigma: Any, upto: Any) -> Any:
    """Extend an orbit prefix in place to length upto."""
    while len(values) < upto:
        values.append(u_step(values[-1], a, k, sigma))
    return values


def composite(word: Any, a: Any, k: Any, sigma: Any) -> Any:
    """Exact composition of the steps selected by the parity word: returns (A, c, e) with the composite map x -> (A x + c)/2^e."""
    A, c, e = 1, 0, 0
    for w in word:
        if w:  # odd step: (a x + k)/2^sigma after the current map
            A, c, e = a * A, a * c + k * 2**e, e + sigma
        else:  # even step: x/2
            e += 1
    return A, c, e


# ------------------------------------------------------------- helpers


def minimal_word_onset_period(values: Any, s: Any, p: Any) -> Any:
    """Eventual minimal period and onset of the parity word of an (s, p) eventually periodic orbit given as a full rho prefix."""
    word = [v % 2 for v in values]
    cycle = word[s : s + p]
    p_w = next(
        d
        for d in range(1, p + 1)
        if p % d == 0 and all(cycle[i] == cycle[i % d] for i in range(p))
    )
    k_w = s
    while k_w > 0 and word[(k_w - 1) + p_w] == word[k_w - 1]:
        k_w -= 1
    return k_w, p_w


# -------------------------------------------------------------- checks


def check_realization(checker: Checker) -> None:
    """Leg 1: the realization table plus its 5x+1 companions."""
    # (a, k, sigma, seed, expected q or None)
    table = (
        (3, -1, 0, 1, Fraction(3, 2)),
        (3, -1, 0, 5, Fraction(9, 8)),
        (3, -1, 0, 17, Fraction(2187, 2048)),
        (3, 1, 0, 1, Fraction(3, 4)),
        (3, 1, 0, -1, Fraction(3, 2)),
        (3, 1, 0, -5, Fraction(9, 8)),
        (3, 1, 0, -17, Fraction(2187, 2048)),
        (3, -1, 1, 1, Fraction(3, 2)),
        (5, 1, 0, 13, None),
        (5, 1, 1, 13, None),
        (5, 1, 0, -1, None),
    )
    expanding = contracting = 0
    for a, k, sigma, seed, q_expected in table:
        values, s, p = orbit_data(seed, a, k, sigma, 200)
        checker.check(
            f'({a},{k},sigma={sigma}) seed {seed} lies on a cycle',
            s == 0 and p is not None,
        )
        cycle = values[:p]
        word = [v % 2 for v in cycle]
        o, e_direct = sum(word), 0
        for v in cycle:  # count halvings step by step
            e_direct += sigma if v % 2 else 1
        A, c, e = composite(word, a, k, sigma)
        q = Fraction(A, 2**e)
        x_star = Fraction(c, 2**e - A)
        checker.check(
            f'({a},{k},sigma={sigma}) seed {seed}: e = sigma*o + (P-o)'
            f' >= 1, composite exact, q != 1, x* = seed with odd'
            f' denominator',
            a**o == A
            and e == e_direct == sigma * o + (p - o)
            and e >= 1
            and q != 1
            and x_star == seed
            and x_star.denominator % 2 == 1,
        )
        if q_expected is not None:
            checker.check(
                f'({a},{k},sigma={sigma}) seed {seed}: q = {q_expected}',
                q == q_expected,
            )
        if q > 1:
            expanding += 1
        else:
            contracting += 1
    checker.check(
        'both return-map branches realized (expanding and contracting cycles exist)',
        expanding >= 4 and contracting >= 1,
    )

    # the 17-cycle member list as displayed in _proof.md
    seventeen, _, p17 = orbit_data(17, 3, -1, 0, 40)
    checker.check(
        '3x-1 C-norm 17-cycle: full period-18 member list matches _proof.md',
        p17 == 18
        and seventeen[:18]
        == [
            17,
            50,
            25,
            74,
            37,
            110,
            55,
            164,
            82,
            41,
            122,
            61,
            182,
            91,
            272,
            136,
            68,
            34,
        ],
    )

    # mirror identity: the k=-1 cycles are the negated k=+1 cycles
    # of the negated seeds
    for seed in (1, 5, 17):
        minus, _, p_minus = orbit_data(-seed, 3, 1, 0, 200)
        plus, _, p_plus = orbit_data(seed, 3, -1, 0, 200)
        checker.check(
            f'mirror: (3,+1) cycle of {-seed} = negated (3,-1) cycle of {seed}',
            p_minus == p_plus and minus[:p_minus] == [-v for v in plus[:p_plus]],
        )


def sample_seeds(quick: bool) -> Any:
    """Per-system eventually periodic sample seeds."""
    bound = 20 if quick else 40
    both = [n for n in range(-bound, bound + 1) if n != 0]
    resolving_5 = [1, 2, 3, 4, 5, 6, 8, 13, 16, 26, 32, 52, 64, -1, -2, -3, -4]
    return {
        (3, 1, 0): [*both, 27, 703],
        (3, 1, 1): [*both, 27, 703],
        (3, -1, 0): both,
        (3, -1, 1): both,
        (5, 1, 0): resolving_5,
        (5, 1, 1): resolving_5,
    }


def check_periodic_samples(checker: Checker, quick: bool) -> Any:
    """Legs 2-4 over the battery; returns the sample count."""
    horizon = 500 if quick else 2000
    margin = 32
    samples = 0
    odd_to_odd_witness = False
    for (a, k, sigma), seeds in sample_seeds(quick).items():
        mutations = 0
        for n in seeds:
            values, s, p = orbit_data(n, a, k, sigma, horizon)
            if not (p is not None):  # battery resolves
                raise AssertionError((a, k, sigma, n))
            samples += 1
            extend(values, a, k, sigma, s + 2 * p + margin)
            # leg 2: (1 - z^p) F_n is a polynomial of degree < s + p
            if not all(values[m + p] == values[m] for m in range(s, s + p + margin)):
                checker.check(f'({a},{k},sigma={sigma}) seed {n}: C1 identity', False)
            # leg 3: word onset/period = orbit onset/period
            k_w, p_w = minimal_word_onset_period(values, s, p)
            if not (k_w == s and p_w == p):
                checker.check(
                    f'({a},{k},sigma={sigma}) seed {n}: onset sharpening', False
                )
            # leg 4: parity structure along the whole sample
            pairs = list(itertools.pairwise(values))
            if sigma == 0 and any(x % 2 and y % 2 for x, y in pairs):
                checker.check(
                    f'({a},{k},sigma={sigma}) seed {n}: no consecutive odds', False
                )
            if sigma == 1 and any(x % 2 and y % 2 for x, y in pairs):
                odd_to_odd_witness = True
            # leg 6: mutation controls where meaningful
            if s >= 1 and values[s - 1 + p] != values[s - 1]:
                mutations += 1  # onset below minimum breaks leg 2
            if p > 1 and any(
                values[m + p + 1] != values[m] for m in range(s, s + p + margin)
            ):
                mutations += 1  # period p+1 (never a multiple of p)
        checker.check(
            f'({a},{k},sigma={sigma}): legs 2-4 hold on all'
            f' {len(seeds)} samples; {mutations} mutation controls'
            f' fired',
            mutations > 0,
        )
    checker.check(
        'sigma = 1 odd-to-odd step witnessed (leg-4 non-vacuity)', odd_to_odd_witness
    )
    return samples


def check_divergent_control(checker: Checker, quick: bool) -> None:
    """Leg 5: the 5x+1 orbit of 7 -- exhaustion is data."""
    horizon = 300 if quick else 720
    values, _s, p = orbit_data(7, 5, 1, 0, horizon)
    checker.check(
        f'5x+1 C-norm orbit of 7: no repeated value in {horizon}'
        f' steps (no eventually-periodic shape with preperiod +'
        f' period below the horizon fits)',
        p is None and len(set(values)) == len(values),
    )


def check_fixed_point_mutation(checker: Checker) -> None:
    """Leg 6 (return-map side): a wrong fixed point must fail."""
    values, _, p = orbit_data(5, 3, -1, 0, 20)
    word = [v % 2 for v in values[:p]]
    A, c, e = composite(word, 3, -1, 0)
    x_star = Fraction(c, 2**e - A)
    psi = lambda x: Fraction(A * x + c, 2**e)
    checker.check(
        'return-map mutation: psi fixes x* and moves x*+1',
        psi(x_star) == x_star and psi(x_star + 1) != x_star + 1,
    )


# ----------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L172: return-map realization table, the C1 exact'
        ' identity, onset sharpening, parity structure, the divergent'
        ' control, and mutation controls.'
    ).parse_args()
    checker = Checker()
    check_realization(checker)
    samples = check_periodic_samples(checker, arguments.quick)
    print(f'[info] eventually periodic samples checked: {samples}')
    check_divergent_control(checker, arguments.quick)
    check_fixed_point_mutation(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
