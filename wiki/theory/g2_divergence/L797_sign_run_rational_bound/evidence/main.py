#!/usr/bin/env python3
"""Evidence for L797 (relation-run bound for rational values at 128/243).

What this checks
----------------
The statement concerns a sign sequence a_j in {-1, 1}, alpha = 128/243 and the
2-adic value F_2 = sum a_j alpha^j.  If F_2 = u/v, the peel integers
w_j = v T_{sigma^j}(alpha) obey 128 w_(j+1) = 243 (w_j - v a_j), and every
right-maximal relation run of 2-adic leading valuation at most 6 obeys

    115 * 2^(7R + v_2(c_R)) * 128^(i_T) < W * 243^(i_T) * (115|u| + 243|v|).

Eventually periodic sequences have rational F_2, computed exactly here, so
they are the instances on which the implication can be tested:

1. Exact rational value.  For seeded heads and periods, u/v is computed with
   Fractions, and the 2-adic expansion of u/v modulo 2^(7N+7) is compared with
   the sum of a_j alpha^j for j < N+1.
2. Peel integrality.  The recursion is run exactly for N steps from w_0 = u;
   every division by 128 is exact (the integrality lemma of the proof).
3. Two-term runs.  For each sign and shift, maximal positive intervals
   with a breaking letter inside the range are enumerated. Proper suffix
   starts and R=0 are omitted. For each enumerated interval, the
   exact valuation v_2(w_i0 - sigma w_(i0+k)) = 7R + 1 + v_2(v) and the
   displayed bound with W = 2, v_2(c_R) = 1 are checked for each.
4. Multi-term runs.  Seeded weight vectors of weight at most 127 at seeded
   positions: their right-maximal relation runs are measured and the same
   valuation identity and bound are checked whenever v_2(c_R) <= 6.
5. Slack proxy and a mutation. The minimum difference of the two sides'
   integer bit lengths is reported and must be below 16. This proxy differs
   from logarithmic slack by less than one bit. A corrupted value
   u + 1 must break peel integrality on every instance.

Arithmetic: exact integers and Fractions in every verdict path.  Deterministic
(seeded).  The finite check tests the stated implication on rational instances;
the universal statement is the proof in _proof.md.

Usage: uv run --no-sync python <this file> [--quick]
Runtime: about 10 s (--quick about 2 s).
"""

import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

ALPHA = Fraction(128, 243)
DESCRIPTION = 'Evidence for L797 (relation-run bound for rational values at 128/243).'


def v2(x):
    return (x & -x).bit_length() - 1 if x else None


def rational_value(head, period):
    """Exact F_2 for the eventually periodic sequence head + period^infinity."""
    h, p = len(head), len(period)
    s_head = sum(a * ALPHA ** j for j, a in enumerate(head))
    s_per = sum(a * ALPHA ** j for j, a in enumerate(period))
    return s_head + ALPHA ** h * s_per / (1 - ALPHA ** p)


def sequence(head, period, length):
    seq = list(head)
    while len(seq) < length:
        seq.append(period[(len(seq) - len(head)) % len(period)])
    return seq[:length]


def peel(u, v, a, steps):
    """Exact peel integers w_0..w_steps, or None when a division is inexact."""
    w = [u]
    for j in range(steps):
        num = 243 * (w[-1] - v * a[j])
        if num % 128:
            return None
        w.append(num // 128)
    return w


def two_adic_series(a, bits):
    mod = 1 << bits
    alpha = (128 * pow(243, -1, mod)) % mod
    total, power = 0, 1
    for j in range(bits // 7 + 1):
        total = (total + a[j] * power) % mod
        power = (power * alpha) % mod
    return total


def runs(a, limit, sign):
    """Maximal positive intervals (k, i0, R) with i0 + k + R < limit."""
    out = []
    for k in range(1, limit):
        i = 0
        while i + k < limit:
            if a[i + k] == sign * a[i]:
                start = i
                while i + k < limit and a[i + k] == sign * a[i]:
                    i += 1
                if i + k < limit:  # the run ends inside the range: right-maximal
                    out.append((k, start, i - start))
            i += 1
    return out


def bound_holds(R, extra, iT, weight, u, v):
    lhs = 115 * 2 ** (7 * R + extra) * 128 ** iT
    rhs = weight * 243 ** iT * (115 * abs(u) + 243 * abs(v))
    return lhs < rhs, rhs.bit_length() - lhs.bit_length()


def main():
    args = evidence_parser(DESCRIPTION).parse_args()
    checker = Checker()
    rng = random.Random(0x797)
    cases = 6 if args.quick else 24
    limit = 60 if args.quick else 110
    exact_ok = integral_ok = True
    run_count = multi_count = 0
    val_fail = bound_fail = multi_fail = 0
    min_slack = None
    corrupted_detected = 0
    for _ in range(cases):
        head = [rng.choice((-1, 1)) for _ in range(rng.randrange(0, 30))]
        period = [rng.choice((-1, 1)) for _ in range(rng.randrange(2, 9))]
        a = sequence(head, period, limit + 2)
        value = rational_value(head, period)
        u, v = value.numerator, value.denominator
        bits = 7 * (limit + 1)
        mod = 1 << bits
        if (u * pow(v, -1, mod) - two_adic_series(a, bits)) % mod:
            exact_ok = False
        w = peel(u, v, a, limit + 1)
        if w is None:
            integral_ok = False
            continue
        if peel(u + 1, v, a, limit + 1) is None:
            corrupted_detected += 1
        for sign in (1, -1):
            for k, i0, R in runs(a, limit, sign):
                run_count += 1
                diff = w[i0] - sign * w[i0 + k]
                if diff == 0 or v2(diff) != 7 * R + 1 + (v2(v) or 0):
                    val_fail += 1
                ok, slack = bound_holds(R, 1, i0 + k, 2, u, v)
                if not ok:
                    bound_fail += 1
                min_slack = slack if min_slack is None else min(min_slack, slack)
        # multi-term relation runs with seeded weights and positions
        for _ in range(40):
            T = rng.randrange(3, 6)
            positions = sorted(rng.sample(range(0, limit // 2), T))
            eps = [rng.choice((-3, -2, -1, 1, 2, 3)) for _ in range(T)]
            R = 0
            while positions[-1] + R < limit and sum(e * a[p + R] for e, p in zip(eps, positions)) == 0:
                R += 1
            if positions[-1] + R >= limit:
                continue
            cR = sum(e * a[p + R] for e, p in zip(eps, positions))
            if cR == 0 or v2(abs(cR)) > 6:
                continue
            multi_count += 1
            combo = sum(e * w[p] for e, p in zip(eps, positions))
            if combo == 0 or v2(combo) != 7 * R + (v2(abs(cR)) or 0) + (v2(v) or 0):
                multi_fail += 1
            weight = sum(abs(e) for e in eps)
            if not bound_holds(R, v2(abs(cR)) or 0, positions[-1], weight, u, v)[0]:
                multi_fail += 1
    checker.check(f'exact rational value agrees with the 2-adic series on {cases} instances', exact_ok)
    checker.check('peel recursion is exactly integral from w_0 = u', integral_ok)
    checker.check(f'maximal positive two-term intervals enumerated ({run_count})', run_count > 1000 if not args.quick else run_count > 100,
                  str(run_count))
    checker.check('two-term runs: v_2(w_i0 - sigma w_(i0+k)) = 7R + 1 + v_2(v)', val_fail == 0, str(val_fail))
    checker.check('two-term runs: displayed bound holds', bound_fail == 0, str(bound_fail))
    checker.check(f'multi-term runs ({multi_count}): valuation identity and bound', multi_count > 20 and multi_fail == 0,
                  f'{multi_count} runs, {multi_fail} failures')
    checker.check('sample bit-length slack proxy is below 16',
                  min_slack is not None and min_slack < 16, str(min_slack))
    checker.check('mutation: corrupted value u+1 breaks peel integrality', corrupted_detected == cases,
                  f'{corrupted_detected}/{cases}')
    print(f'least bit-length slack proxy {min_slack} over {run_count} maximal positive two-term intervals; {multi_count} multi-term runs')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
