#!/usr/bin/env python3
"""Machine evidence for L495 (truncated spectral ladder).

The claim: along the rung ladder of truncation heights E, the
CF-convergent block products Q(p/q, E) of L494 carry per-rung exact
Perron data with three strict per-rung certificates -- the strict
envelope r_E < R(p,q), strict rung monotonicity r_E < r_{E'} between
consecutive rungs, and the per-rung m = 3 vs m = 5 per-step gap
r_{3,E}^(1/65) < r_{5,E}^(1/7) -- plus exact placement of the
certified true-word window brackets against the periodic per-step
intervals (data rows, no aperiodic-vs-periodic rate inequality).

  leg A  family selection self-check: the CF digit machinery of
         L494 reproduces the hard-coded flagship and spot convergent
         lists (41/65 and spots for m = 3; 3/7 and 1/2 for m = 5);
  leg B  per rung: Beatty block, block product, char poly by two
         independent routes (Bareiss-interpolation vs
         Faddeev-LeVerrier), monic integer of degree E+1;
  leg C  per rung: Sturm-isolated dyadic interval [lo, hi] for the
         largest real root r_E (count exactly 1, none above hi);
  leg D  per rung: a primitivity exponent t with Q^t > 0 exists at
         EVERY rung (r_E is then the simple dominant eigenvalue by
         Perron-Frobenius), with a minimality guard Q^(t-1) not > 0
         on the first flagship rung of each rig;
  leg E  strict envelope per rung: hi < R(p,q) exactly, the char
         poly is nonzero at R, and the Sturm count on (R, hi0] is 0
         for the Cauchy bound hi0 = 1 + sum |coeffs| (no roots at or
         above R, so r_E < R strictly);
  leg F  strict rung monotonicity: for consecutive rungs E < E' of
         each ladder the isolating intervals refine until they
         separate, hi_E < lo_{E'} (the non-strict r_E <= r_{E'} is
         L494's compression domination; strictness is certified here
         at every consecutive pair), with the order guard that the
         reversed comparison hi_{E'} < lo_E fails everywhere;
  leg G  per-rung gap at the flagships: at every shared rung E,
         hi_{3,E}^7 < lo_{5,E}^65 exactly (equivalent to
         r_{3,E}^(1/65) < r_{5,E}^(1/7) for positive reals), with
         the exponent-swap guard that hi_{3,E}^65 < lo_{5,E}^7 is
         false (the comparison is not an artifact of mixed powers);
  leg H  slope-only dependence: the shared spot convergent 1/2 is
         computed once from (p, q, E) alone -- no m, no b enter the
         constructor -- so its rung data serve both rigs verbatim;
  leg I  true-word placement (data rows): at every rung E shared
         with the certified window-bracket family (carried as
         statement data), the per-step bracket endpoints place via
         65th powers strictly below / strictly above the periodic
         interval [lo, hi] of the 41/65 rung, and the swap guard
         confirms the classifier separates the two endpoints;
  leg J  ladder teeth guard: a non-rotation same-weight letter swap
         on the 41/65 block changes the char poly at a small rung
         (rotations are conjugate with identical char polys, so the
         mutation avoids them).

Usage:
    python3 main.py           # full mode: flagship rungs
                              # {1..10, 16, 20}, spot rungs
                              # {4, 8, 16, 20}, placement at
                              # E in {2, 4, 5, 6, 7, 8, 16}
    python3 main.py --quick   # quick mode: flagship rungs {1..6},
                              # spot rungs {2, 4}, placement at
                              # E in {2, 4, 5, 6}

Exit 0 = all legs green. Deterministic; exact integer/Fraction
arithmetic only, no floats. Measured runtime: --quick ~0.15 s,
full ~31 s (Python 3.13).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

from util.algebra import (block_product, charpoly_bareiss,
                          charpoly_faddeev, isolate_largest_root,
                          primitivity_exponent, mat_mul, poly_eval,
                          sturm_count)

# Flagship and spot convergents (p, q) of log_m 2 per rig; the
# selection is L494's leg-A theorem, re-checked here in leg A.
FLAGSHIP = {3: (41, 65), 5: (3, 7)}
SPOTS = {3: ((1, 2), (2, 3), (5, 8), (12, 19)), 5: ((1, 2),)}

FLAGSHIP_RUNGS_FULL = tuple(range(1, 11)) + (16, 20)
SPOT_RUNGS_FULL = (4, 8, 16, 20)
FLAGSHIP_RUNGS_QUICK = tuple(range(1, 7))
# Quick-mode spot rung 2 is a smoke value only -- the statement's spot
# rungs are the full-mode set (4, 8, 16, 20); rung 2 just exercises the
# spot-rung code path cheaply and certifies nothing beyond it.
SPOT_RUNGS_QUICK = (2, 4)

# Certified true-word per-step window brackets [lower, upper] for the
# m = 3 bounded-excess fragments at window length L = 512, carried as
# statement data (their derivation belongs to the fragment-family
# claim L115, not re-proved here); placement compares them against the
# 41/65 rung intervals via exact 65th powers.
BRACKETS = {
    2: (Fraction(5, 3), Fraction(7, 4)),
    4: (Fraction(9, 5), Fraction(28, 15)),
    5: (Fraction(28, 15), Fraction(17, 9)),
    6: (Fraction(15, 8), Fraction(243, 128)),
    7: (Fraction(15, 8), Fraction(39, 20)),
    8: (Fraction(17, 9), Fraction(39, 20)),
    16: (Fraction(19, 10), Fraction(39, 20)),
}

# Known CF digit prefixes of log_m 2 (leading 0 digit included).
CF_KNOWN_PREFIX = {3: (0, 1, 1, 1, 2, 2, 3, 1), 5: (0, 2, 3, 9)}


def cf_digits(m, qcap):
    """CF digits of log_m 2 = [0; a1, a2, ...] and convergents with
    denominator <= qcap, by exact power comparisons on rationals
    (L494's digit extraction, reproduced for the leg-A self-check)."""
    digits = [0]
    convergents = []
    h_prev, k_prev, h_cur, k_cur = 0, 1, 1, 0
    a_val, b_val = Fraction(m), Fraction(2)
    while True:
        f = 0
        power = Fraction(1)
        while power * b_val <= a_val:
            power *= b_val
            f += 1
        digits.append(f)
        h_prev, k_prev, h_cur, k_cur = (h_cur, k_cur,
                                        f * h_cur + h_prev,
                                        f * k_cur + k_prev)
        if h_cur > qcap:
            break
        if 0 < k_cur < h_cur:
            convergents.append((k_cur, h_cur))
        a_val, b_val = b_val, a_val / power
    return digits, convergents


def beatty_block(p, q):
    """w_i = floor(ip/q) - floor((i-1)p/q), i = 1..q."""
    return tuple((i * p) // q - ((i - 1) * p) // q for i in range(1, q + 1))


def envelope(p, q):
    """R(p,q) = q^q / (p^p (q-p)^(q-p)), exactly rational."""
    return Fraction(q ** q, p ** p * (q - p) ** (q - p))


def refine(chain, lo, hi):
    """One bisection step keeping the single root in (lo, hi]."""
    mid = (lo + hi) / 2
    if sturm_count(chain, mid, hi) == 1:
        return mid, hi
    return lo, mid


class Rung(object):
    """Exact per-rung spectral data for one (p/q, E)."""

    def __init__(self, block, e_max):
        self.e_max = e_max
        self.q_mat = block_product(block, e_max)
        self.chi = charpoly_bareiss(self.q_mat)
        self.chi2 = charpoly_faddeev(self.q_mat)
        self.lo, self.hi, self.chain = isolate_largest_root(
            self.chi, 1 + max(sum(row) for row in self.q_mat))
        self.prim = primitivity_exponent(self.q_mat)


def separate(low_rung, high_rung, max_steps=400):
    """Refine both isolating intervals until hi_low < lo_high;
    returns True on separation (strict monotonicity certified)."""
    for _ in range(max_steps):
        if low_rung.hi < high_rung.lo:
            return True
        low_rung.lo, low_rung.hi = refine(
            low_rung.chain, low_rung.lo, low_rung.hi)
        high_rung.lo, high_rung.hi = refine(
            high_rung.chain, high_rung.lo, high_rung.hi)
    return low_rung.hi < high_rung.lo


def place(value, q_period, lo, hi):
    """Placement of a per-step rational against a period interval:
    'below', 'inside', or 'above' via the exact q-th power."""
    powered = value ** q_period
    if powered < lo:
        return 'below'
    if powered > hi:
        return 'above'
    return 'inside'


def main():
    arguments = evidence_parser(
        'Verify L495: per-rung exact Perron data with strict '
        'envelope, strict rung monotonicity, and the per-rung '
        'm = 3 vs m = 5 gap along the truncated spectral ladder, '
        'plus exact true-word bracket placement rows.'
    ).parse_args()
    checker = Checker()
    quick = arguments.quick
    flagship_rungs = FLAGSHIP_RUNGS_QUICK if quick else FLAGSHIP_RUNGS_FULL
    spot_rungs = SPOT_RUNGS_QUICK if quick else SPOT_RUNGS_FULL

    # leg A -- family selection self-check against L494's machinery
    for m, qcap in ((3, 65), (5, 7)):
        digits, convergents = cf_digits(m, qcap)
        known = CF_KNOWN_PREFIX[m]
        checker.check(
            'A: m=%d CF digits match known prefix %s' % (m, list(known)),
            tuple(digits[:len(known)]) == known[:len(digits)])
        listed = (FLAGSHIP[m],) + SPOTS[m]
        checker.check(
            'A: m=%d flagship and spots are convergents' % m,
            all(pq in convergents for pq in listed))

    ladders = {}                          # (p, q) -> [Rung, ...]

    def build_ladder(p, q, rungs, tag):
        r_env = envelope(p, q)
        block = beatty_block(p, q)
        checker.check('B: %s block length q, ones-count p' % tag,
                      len(block) == q and sum(block) == p)
        rows = []
        for e_max in rungs:
            rtag = '%s E=%d' % (tag, e_max)
            rung = Rung(block, e_max)

            # leg B -- char poly two ways, monic integer, degree E+1
            checker.check('B: %s Bareiss == Faddeev-LeVerrier' % rtag,
                          rung.chi == rung.chi2)
            checker.check('B: %s monic integer, degree E+1' % rtag,
                          rung.chi[-1] == 1 and
                          len(rung.chi) == e_max + 2)

            # leg C -- isolation
            checker.check(
                'C: %s Sturm count == 1 on (lo, hi], none above' % rtag,
                sturm_count(rung.chain, rung.lo, rung.hi) == 1)

            # leg D -- primitivity at EVERY rung
            checker.check('D: %s primitivity exponent exists' % rtag,
                          rung.prim is not None)

            # leg E -- strict envelope
            cauchy = Fraction(1 + sum(abs(c) for c in rung.chi))
            checker.check(
                'E: %s hi < R, chi(R) != 0, no roots in (R, hi0]' % rtag,
                rung.hi < r_env and
                poly_eval(rung.chi, r_env) != 0 and
                (r_env >= cauchy or
                 sturm_count(rung.chain, r_env, cauchy) == 0))
            rows.append(rung)

        # leg D minimality guard on the first rung of this ladder
        first = rows[0]
        if first.prim is not None and first.prim > 1:
            power = first.q_mat
            for _ in range(first.prim - 2):
                power = mat_mul(power, first.q_mat)
            checker.check(
                'D: %s E=%d Q^(t-1) has a zero entry (t minimal)'
                % (tag, first.e_max),
                any(v == 0 for row in power for v in row))

        # leg F -- strict monotonicity between consecutive rungs
        for low_rung, high_rung in zip(rows, rows[1:]):
            pair = '%s E=%d -> E=%d' % (tag, low_rung.e_max,
                                        high_rung.e_max)
            checker.check('F: %s intervals separate, hi < lo' % pair,
                          separate(low_rung, high_rung))
            checker.check('F: %s reversed order fails (guard)' % pair,
                          not high_rung.hi < low_rung.lo)
        ladders[(p, q)] = rows
        return rows

    # flagship ladders (full rung lists)
    for m in (3, 5):
        p, q = FLAGSHIP[m]
        build_ladder(p, q, flagship_rungs, 'm=%d p/q=%d/%d' % (m, p, q))

    # spot ladders; the shared convergent 1/2 is built ONCE (leg H:
    # the constructor consumes (p, q, E) only -- no m, no b)
    built_half = None
    for m in (3, 5):
        for p, q in SPOTS[m]:
            if (p, q) == (1, 2) and built_half is not None:
                continue
            rows = build_ladder(p, q, spot_rungs,
                                'slope p/q=%d/%d' % (p, q))
            if (p, q) == (1, 2):
                built_half = rows
    checker.check(
        'H: shared slope 1/2 has one ladder serving both rigs '
        '(constructor consumes (p, q, E) only)',
        built_half is not None and ladders[(1, 2)] is built_half)

    # leg G -- per-rung gap at the flagships via interval powers
    rows3 = {r.e_max: r for r in ladders[FLAGSHIP[3]]}
    rows5 = {r.e_max: r for r in ladders[FLAGSHIP[5]]}
    for e_max in sorted(set(rows3) & set(rows5)):
        r3, r5 = rows3[e_max], rows5[e_max]
        for _ in range(400):
            if r3.hi ** 7 < r5.lo ** 65:
                break
            r3.lo, r3.hi = refine(r3.chain, r3.lo, r3.hi)
            r5.lo, r5.hi = refine(r5.chain, r5.lo, r5.hi)
        checker.check(
            'G: E=%d gap hi_3^7 < lo_5^65 (rate_3 < rate_5 per step)'
            % e_max, r3.hi ** 7 < r5.lo ** 65)
        checker.check(
            'G: E=%d exponent-swap guard hi_3^65 < lo_5^7 is false'
            % e_max, not r3.hi ** 65 < r5.lo ** 7)

    # leg I -- true-word placement rows at the shared rungs
    for e_max in sorted(set(rows3) & set(BRACKETS)):
        rung = rows3[e_max]
        lower, upper = BRACKETS[e_max]
        checker.check('I: E=%d bracket is an interval, lower < upper'
                      % e_max, lower < upper)
        checker.check(
            'I: E=%d true_lower places below the periodic interval'
            % e_max, place(lower, 65, rung.lo, rung.hi) == 'below')
        checker.check(
            'I: E=%d true_upper places above the periodic interval'
            % e_max, place(upper, 65, rung.lo, rung.hi) == 'above')
        checker.check(
            'I: E=%d swap guard: endpoints classify differently'
            % e_max, place(lower, 65, rung.lo, rung.hi) !=
            place(upper, 65, rung.lo, rung.hi))

    # leg J -- ladder teeth guard: non-rotation letter swap on the
    # 41/65 block changes the char poly at a small rung
    p, q = FLAGSHIP[3]
    block = list(beatty_block(p, q))
    mutated = block[:]
    swap_at = next(i for i in range(q - 1) if block[i] != block[i + 1])
    mutated[swap_at], mutated[swap_at + 1] = (mutated[swap_at + 1],
                                              mutated[swap_at])
    rotations = {tuple(block[r:] + block[:r]) for r in range(q)}
    checker.check('J: mutated 41/65 block is not a rotation',
                  tuple(mutated) not in rotations)
    e_guard = flagship_rungs[2]
    chi_true = charpoly_bareiss(block_product(tuple(block), e_guard))
    chi_mut = charpoly_bareiss(block_product(tuple(mutated), e_guard))
    checker.check('J: letter swap changes the char poly (E=%d)'
                  % e_guard, chi_true != chi_mut)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
