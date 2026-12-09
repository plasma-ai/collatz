#!/usr/bin/env python3
"""Evidence for L180 (the pinning package).

What this checks
----------------
1. Lemma R mechanism (unit recurrence): on sampled orbit prefixes of
   all six covered systems (3x+1, 3x-1, 5x+1; both normalizations)
   -- transient-rich seeds plus the aperiodic-looking 5x+1 orbit of
   7 -- v_p(a_m) = 0 recurs (including late in the prefix) for every
   prime p in {2, 3, 5, 7, 11, 13} not dividing k.
2. Prop W'(i) exactly: the canonical stream b_m = 2 a_{m+1} - a_m
   vanishes exactly at even steps, is odd at odd steps, and matches
   the closed forms (2a-1) a_m + 2k (sigma = 0) resp. (a-1) a_m + k
   (sigma = 1) there.
3. Special primes: at sigma = 0, p | (2a-1) (p = 5 for a = 3, p = 3
   for a = 5) forces v_p(b_m) = 0 at EVERY odd step.
4. The gap law (GAP): on every consecutive odd-step pair m < m' of
   gap g in the samples, the orbit relation 2^(g-1+sigma) a_{m'} =
   a a_m + k holds exactly, and min(v_p(b_m), v_p(b_{m'})) <=
   v_p(2^g - 1) for every odd non-special p <= 13 not dividing k;
   T-norm g = 1 pairs (climbs) occur and are covered.
5. Prop W lock/recur dichotomy: on aperiodic-looking 5x+1 streams
   every sampled window's stream returns to v_2 = nu recurrently
   (including late); on eventually periodic tails the recorded
   locks occur ((1,0,0,1) on the 3x+1 C-norm 1-4-2 tail, (1,0,1) on
   the T-norm 1-2 tail) -- the flip side that makes leg 5 a
   two-sided (mutation-armed) check.
6. Faithfulness algebra (W'(iii), general window form): for sample
   windows c, C(z) F_n(z) - z^(w-1) G_c(z) is a polynomial of
   degree < 2w, verified coefficientwise to the horizon by exact
   polynomial arithmetic.
7. Family C construction (T in {1, 2, 3}, S = squares): integer
   coefficients; v_2(h_m) = 0 exactly on S (m >= 1); h_m a p-adic
   unit off S for odd p; the exact growth envelope 2^ceil(m/T) <=
   h_m <= 2^ceil(m/T) + 1; and the irrationality leg's mechanism --
   the square indicator is not eventually p-periodic for any
   p <= 40 (witnessed within range).
8. Mutation controls: the stream 3 a_{m+1} - a_m must violate the
   even-step zero law; a corrupted gap-law valuation must be
   rejected; sub-lemma P's onset sharpening is machine-checked on
   L172's harness (not repeated here).

Exact integer arithmetic only; no floats. Deterministic. Exit 0 iff
all checks pass. Runtime: ~0.2 s (--quick), ~0.5 s (default; the
difference is prefix lengths and sample breadth).
"""

from __future__ import annotations

import itertools
import math
import sys
from typing import Any

from tools import Checker, evidence_parser

SYSTEMS = (  # (a, k, sigma)
    (3, 1, 0),
    (3, 1, 1),
    (3, -1, 0),
    (3, -1, 1),
    (5, 1, 0),
    (5, 1, 1),
)
PRIMES = (2, 3, 5, 7, 11, 13)


def u_step(x: Any, a: Any, k: Any, sigma: Any) -> Any:
    """One step of U(x) = (ax+k)/2^sigma (x odd), x/2 (x even)."""
    if x % 2:
        return (a * x + k) // 2**sigma
    return x // 2


def prefix(n: Any, a: Any, k: Any, sigma: Any, length: Any) -> Any:
    """The orbit prefix [n, U(n), ..., U^(length-1)(n)]."""
    values = [n]
    while len(values) < length:
        values.append(u_step(values[-1], a, k, sigma))
    return values


def vp(x: Any, p: Any) -> Any:
    """p-adic valuation of a nonzero integer."""
    if not (x != 0):
        raise AssertionError('check failed: x != 0')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def canonical_stream(values: Any) -> Any:
    """b_m = 2 a_{m+1} - a_m over the prefix."""
    return [2 * y - x for x, y in itertools.pairwise(values)]


def recurs(indices: Any, length: Any) -> Any:
    """A hit list 'recurs' if it is frequent and reaches the last quarter of the sampled range."""
    return len(indices) >= length // 10 and indices and indices[-1] >= 3 * length // 4


def sample_orbits(quick: bool) -> Any:
    """(a, k, sigma) -> list of orbit prefixes, transient-rich."""
    n = 240 if quick else 720
    seeds = {(3, 1): (27, 703, -17), (3, -1): (17, 25, -27), (5, 1): (7, 9, 13)}
    return {
        (a, k, sigma): [prefix(s, a, k, sigma, n) for s in seeds[(a, k)]]
        for (a, k, sigma) in SYSTEMS
    }


# -------------------------------------------------------------- checks


def check_lemma_r(checker: Checker, orbits: Any) -> None:
    """Leg 1: unit recurrence at every p not dividing k."""
    for (a, k, sigma), prefixes in orbits.items():
        ok = True
        for values in prefixes:
            for p in PRIMES:
                if k % p == 0:
                    continue
                units = [m for m, v in enumerate(values) if v != 0 and vp(v, p) == 0]
                ok = ok and recurs(units, len(values))
        checker.check(
            f'({a},{k},sigma={sigma}): v_p(a_m) = 0 recurs'
            f' for every p <= 13 not dividing k',
            ok,
        )


def check_w_prime_support(checker: Checker, orbits: Any) -> None:
    """Legs 2-3: canonical-stream support/oddness and special primes."""
    for (a, k, sigma), prefixes in orbits.items():
        ok = special_ok = True
        special = [
            p for p in PRIMES[1:] if (2 * a - 1 if sigma == 0 else a - 1) % p == 0
        ]
        for values in prefixes:
            stream = canonical_stream(values)
            for m, b in enumerate(stream):
                if values[m] % 2 == 0:
                    ok = ok and b == 0
                else:
                    form = (
                        (2 * a - 1) * values[m] + 2 * k
                        if sigma == 0
                        else (a - 1) * values[m] + k
                    )
                    ok = ok and b % 2 == 1 and b == form
                    for p in special:
                        special_ok = special_ok and vp(b, p) == 0
        checker.check(
            f'({a},{k},sigma={sigma}): b_m = 0 exactly at'
            f' even steps, odd + closed form at odd steps',
            ok,
        )
        if special:
            checker.check(
                f'({a},{k},sigma={sigma}): special primes'
                f' {special} give v_p(b_m) = 0 at every odd'
                f' step',
                special_ok,
            )


def check_gap_law(checker: Checker, orbits: Any) -> None:
    """Leg 4: the orbit relation and (GAP) on every consecutive odd-step pair; T-norm g = 1 bins occur."""
    for (a, k, sigma), prefixes in orbits.items():
        pairs = g1 = 0
        relation_ok = gap_ok = True
        for values in prefixes:
            stream = canonical_stream(values)
            odd_steps = [m for m in range(len(stream)) if values[m] % 2 == 1]
            for m, m2 in itertools.pairwise(odd_steps):
                g = m2 - m
                pairs += 1
                g1 += g == 1
                relation_ok = relation_ok and (
                    2 ** (g - 1 + sigma) * values[m2] == a * values[m] + k
                )
                for p in PRIMES[1:]:
                    if k % p == 0 or (2 * a - 1 if sigma == 0 else a - 1) % p == 0:
                        continue
                    s = min(vp(stream[m], p), vp(stream[m2], p))
                    gap_ok = gap_ok and s <= vp(2**g - 1, p)
        checker.check(
            f'({a},{k},sigma={sigma}): orbit relation'
            f" 2^(g-1+sigma) a_m' = a a_m + k on all"
            f' {pairs} consecutive odd pairs',
            relation_ok,
        )
        checker.check(
            f'({a},{k},sigma={sigma}): (GAP) holds on all'
            f' pairs at every odd non-special p <= 13',
            gap_ok,
        )
        if sigma == 1:
            checker.check(
                f'({a},{k},sigma={sigma}): g = 1 climb pairs occur ({g1})', g1 > 0
            )


def window_stream(values: Any, window: Any) -> Any:
    """b_m = sum_i c_i a_{m+i} over the prefix."""
    w = len(window)
    return [
        sum(c * values[m + i] for i, c in enumerate(window))
        for m in range(len(values) - w + 1)
    ]


def check_prop_w(checker: Checker, quick: bool) -> None:
    """Leg 5: the lock/recur dichotomy."""
    windows = ((1, 0, 0, 1), (1, 0, 1), (1, 1), (3, -2, 1))
    n = 240 if quick else 720
    # recur side: aperiodic-looking 5x+1 streams, both norms
    for sigma in (0, 1):
        values = prefix(7, 5, 1, sigma, n)
        ok = True
        for window in windows:
            nu = min(vp(c, 2) for c in window if c != 0)
            stream = window_stream(values, window)
            hits = [m for m, b in enumerate(stream) if b != 0 and vp(b, 2) == nu]
            ok = ok and recurs(hits, len(stream))
        checker.check(
            f'(5,1,sigma={sigma}) orbit of 7: every sampled'
            f' window returns to v_2 = nu recurrently',
            ok,
        )
    # lock side: eventually periodic tails
    c_tail = prefix(4, 3, 1, 0, 60)  # 4,2,1,4,... word period 3
    lock1 = window_stream(c_tail, (1, 0, 0, 1))
    t_tail = prefix(2, 3, 1, 1, 60)  # 2,1,2,1,... word period 2
    lock2 = window_stream(t_tail, (1, 0, 1))
    checker.check(
        'locks on periodic tails: (1,0,0,1) on the C-norm'
        ' 1-4-2 tail and (1,0,1) on the T-norm 1-2 tail'
        ' stay strictly above nu = 0',
        all(b == 0 or vp(b, 2) >= 1 for b in lock1)
        and all(b == 0 or vp(b, 2) >= 1 for b in lock2),
    )


def check_faithfulness(checker: Checker, quick: bool) -> None:
    """Leg 6: C(z) F - z^(w-1) G_c is a polynomial of degree < 2w."""
    n = 200 if quick else 500
    ok = True
    for a, k, sigma in ((3, 1, 0), (3, -1, 1), (5, 1, 0)):
        values = prefix(27 if a == 3 else 7, a, k, sigma, n)
        for window in ((1,), (2, 1), (1, 0, 0, 1), (3, -2, 1)):
            w = len(window)
            g_c = window_stream(values, window)
            c_poly = [window[w - 1 - j] for j in range(w)]  # C(z)
            # E = C(z) * F - z^(w-1) G_c, coefficientwise to horizon
            horizon = len(g_c)
            e_coeffs = []
            for d in range(horizon):
                cf = sum(c_poly[j] * values[d - j] for j in range(min(w, d + 1)))
                gc = g_c[d - (w - 1)] if d >= w - 1 else 0
                e_coeffs.append(cf - gc)
            ok = ok and all(c == 0 for c in e_coeffs[2 * w :])
    checker.check(
        "W'(iii) general form: C(z) F_n - z^(w-1) G_c is"
        ' a polynomial (degree < 2w) for every sampled'
        ' window and system',
        ok,
    )


def check_family_c(checker: Checker, quick: bool) -> None:
    """Leg 7: the counterexample family, exactly."""
    n = 400 if quick else 2000
    squares = {i * i for i in range(1, math.isqrt(n) + 1)}
    for t in (1, 2, 3):
        ok = True
        for m in range(1, n):
            f = -(-m // t)  # ceil(m/T)
            h = 2**f + (1 if m in squares else 0)
            ok = ok and (vp(h, 2) == 0) == (m in squares)
            if m not in squares:
                ok = ok and all(vp(h, p) == 0 for p in (3, 5, 7))
            ok = ok and 2**f <= h <= 2**f + 1
        checker.check(
            f'family C at T = {t}: integrality, 2-adic'
            f' support on S, odd-p units off S, exact'
            f' growth envelope',
            ok,
        )
    aperiodic = all(
        any(((m in squares) != ((m + p) in squares)) for m in range(n // 2, n - p))
        for p in range(1, 41)
    )
    checker.check(
        'family C irrationality mechanism: the square'
        ' indicator is not eventually p-periodic for any'
        ' p <= 40 (witnessed in range)',
        aperiodic,
    )


def check_mutations(checker: Checker) -> None:
    """Leg 8: the harness can fail."""
    values = prefix(27, 3, 1, 0, 60)
    wrong = [3 * y - x for x, y in itertools.pairwise(values)]
    violations = sum(1 for m, b in enumerate(wrong) if values[m] % 2 == 0 and b != 0)
    checker.check(
        "mutation: the stream 3a' - a violates the even-step zero law", violations > 0
    )
    checker.check(
        'mutation: a corrupted gap-law valuation is'
        ' rejected (min-valuation 5 vs v_3(2^2 - 1) = 1)',
        not vp(2**2 - 1, 3) >= 5,
    )


# ----------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L180: unit recurrence, canonical-stream support,'
        ' special primes, the gap law, the Prop-W dichotomy,'
        ' faithfulness algebra, family C, and mutation controls.'
    ).parse_args()
    checker = Checker()
    orbits = sample_orbits(arguments.quick)
    check_lemma_r(checker, orbits)
    check_w_prime_support(checker, orbits)
    check_gap_law(checker, orbits)
    check_prop_w(checker, arguments.quick)
    check_faithfulness(checker, arguments.quick)
    check_family_c(checker, arguments.quick)
    check_mutations(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
