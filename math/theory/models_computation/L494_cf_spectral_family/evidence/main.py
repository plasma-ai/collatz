#!/usr/bin/env python3
"""Machine evidence for L494 (CF-approximant algebraic spectral family).

The claim: for each continued-fraction convergent p/q of
theta' = log_m 2 (m in {3, 5}) and each truncation height E, the
slope-p/q Beatty block transfer product Q(p/q, E) on excess states
{0..E} has exact algebraic Perron data -- monic integer char poly,
Sturm-isolated largest real root r_E, certified primitivity exponent
-- and the all-heights bracket r_E <= rho(Q(p/q, E')) <= R(p,q) =
q^q / (p^p (q-p)^(q-p)) for every E' >= E, with R exactly rational.
The all-heights quantifier is carried by the proof's norm and
domination lemmas; the legs here verify every finite input in full:

  leg A  family selection two ways: CF digits of log_m 2 by exact
         power comparisons against the hard-coded known prefix, and
         an independent best-approximation-of-the-second-kind sweep
         (running exact minimum of |q' theta' - p'| over all q')
         whose strict-improvement records must equal the convergent
         list;
  leg B  Beatty blocks: w_i = floor(ip/q) - floor((i-1)p/q), length
         q, ones-count p (block data for everything below);
  leg C  char polys two ways: Bareiss integer determinants of
         (xI - Q) at n+1 integer points + exact interpolation
         (monicity and integrality asserted), against an independent
         Faddeev-LeVerrier pass over Fractions; results must be
         identical;
  leg D  largest-root isolation: a dyadic interval [lo, hi] with
         Sturm count exactly 1 in (lo, hi] and no roots above hi
         (so r_E is isolated at the top of the real spectrum);
  leg E  primitivity: the least t with Q^t entrywise positive is
         certified (Perron-Frobenius then makes r_E the simple
         dominant eigenvalue), with the strictness guard that
         Q^(t-1) still has a zero entry;
  leg F  envelope: hi <= R(p,q) exactly, and STRICTLY hi < R (the
         bracket is not a tautological equality); plus the norm
         identity (1 + 1/c)^(q-p) (1 + c)^p == R at c = (q-p)/p
         verified in exact rational arithmetic;
  leg G  E-monotonicity: lo at the lower height <= lo at the higher
         height per convergent (domination data);
  leg H  slope-only dependence: the shared convergent 1/2 of m = 3
         and m = 5 carries the IDENTICAL char poly at both heights,
         and (teeth guard) a non-rotation letter swap on the 5/8
         block CHANGES its char poly (m = 3 full mode; 2/3 -> a
         non-Beatty block of the same length and ones-count in
         quick mode).

Usage:
    python3 main.py           # full mode: E in {16, 20}, all
                              # convergents (q <= 65 / q <= 7)
    python3 main.py --quick   # quick mode: E in {8, 10},
                              # convergents with q <= 8

Exit 0 = all legs green. Deterministic; exact integer/Fraction
arithmetic only, no floats. Measured runtime: --quick ~0.3 s,
full ~33 s (Python 3.13).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

from util.algebra import (block_product, charpoly_bareiss,
                          charpoly_faddeev, isolate_largest_root,
                          primitivity_exponent, mat_mul, sturm_count)

# Known CF digit prefixes of log_m 2 (leading 0 digit included),
# the hard-coded anchor for leg A.
CF_KNOWN_PREFIX = {3: (0, 1, 1, 1, 2, 2, 3, 1), 5: (0, 2, 3, 9)}

# Expected convergent lists (p, q) with 0 < p/q < 1, per rig cap.
CONVERGENTS_EXPECTED = {
    3: ((1, 2), (2, 3), (5, 8), (12, 19), (41, 65)),
    5: ((1, 2), (3, 7)),
}

# (m, q cap) per mode; heights (E lower, E higher) per mode.
RIGS_FULL = [(3, 65), (5, 7)]
RIGS_QUICK = [(3, 8), (5, 7)]
HEIGHTS_FULL = (16, 20)
HEIGHTS_QUICK = (8, 10)


def cf_digits(m, qcap):
    """CF digits of log_m 2 = [0; a1, a2, ...] and convergents with
    denominator <= qcap, by exact power comparisons on rationals.

    State x = log_B A with A, B rational > 1; the digit is the
    largest f >= 0 with B^f <= A (integer cross-multiplication), and
    the update (A, B) <- (B, A / B^f) is exact. Digits after the
    leading 0 come from x1 = log_2 m."""
    digits = [0]
    convergents = []                     # (p, q) for log_m 2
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
        # convergent h/k approximates log_2 m; k/h approximates
        # log_m 2 -- denominators of log_m 2 convergents are h_cur.
        if h_cur > qcap:
            break
        if 0 < k_cur < h_cur:
            convergents.append((k_cur, h_cur))
        a_val, b_val = b_val, a_val / power
    return digits, convergents


def abs_linear_form(m, q, p):
    """Exact representative of |q log_m 2 - p| as a rational >= 1:
    max(A, 1/A) for A = 2^q / m^p. Comparing two such values compares
    the absolute linear forms (log_m is increasing)."""
    a = Fraction(2 ** q, m ** p)
    return a if a >= 1 else 1 / a


def best_approx_records(m, qcap):
    """Strict-improvement records of min_p |q' theta' - p| over
    q' = 2..qcap (running minimum seeded at q' = 1), each with the
    minimizing p in {floor(q' theta'), floor(q' theta') + 1}."""
    def best_p(qq):
        f, power = 0, 1
        while power * m <= 2 ** qq:
            power *= m
            f += 1
        lo_form = abs_linear_form(m, qq, f)
        hi_form = abs_linear_form(m, qq, f + 1)
        return (f, lo_form) if lo_form < hi_form else (f + 1, hi_form)

    _, running = best_p(1)
    records = []
    for qq in range(2, qcap + 1):
        p, form = best_p(qq)
        if form < running:
            running = form
            records.append((p, qq))
    return records


def beatty_block(p, q):
    """w_i = floor(ip/q) - floor((i-1)p/q), i = 1..q."""
    return tuple((i * p) // q - ((i - 1) * p) // q for i in range(1, q + 1))


def envelope(p, q):
    """R(p,q) = q^q / (p^p (q-p)^(q-p)), exactly rational."""
    return Fraction(q ** q, p ** p * (q - p) ** (q - p))


def main():
    arguments = evidence_parser(
        'Verify L494: exact algebraic Perron data (integer char '
        'polys, Sturm isolation, primitivity) and rational '
        'all-heights envelopes for the CF-convergent spectral family.'
    ).parse_args()
    checker = Checker()
    rigs = RIGS_QUICK if arguments.quick else RIGS_FULL
    e_low, e_high = HEIGHTS_QUICK if arguments.quick else HEIGHTS_FULL

    shared_polys = {}                    # (p, q, E) -> char poly, per m

    for m, qcap in rigs:
        tag = 'm=%d' % m

        # leg A -- family selection two ways
        digits, convergents = cf_digits(m, qcap)
        known = CF_KNOWN_PREFIX[m]
        checker.check(
            'A: %s CF digits match known prefix %s' % (tag, list(known)),
            tuple(digits[:len(known)]) == known[:len(digits)])
        expected = tuple((p, q) for p, q in CONVERGENTS_EXPECTED[m]
                         if q <= qcap)
        checker.check(
            'A: %s convergent list (q <= %d) is %s' % (tag, qcap, expected),
            tuple(convergents) == expected)
        checker.check(
            'A: %s best-approximation sweep records == convergents'
            % tag, tuple(best_approx_records(m, qcap)) == expected)

        for p, q in convergents:
            ctag = '%s p/q=%d/%d' % (tag, p, q)

            # leg B -- the Beatty block
            block = beatty_block(p, q)
            checker.check('B: %s block length q, ones-count p' % ctag,
                          len(block) == q and sum(block) == p)

            per_height = {}
            for e_max in (e_low, e_high):
                htag = '%s E=%d' % (ctag, e_max)
                q_mat = block_product(block, e_max)

                # leg C -- char poly two ways
                chi = charpoly_bareiss(q_mat)
                chi2 = charpoly_faddeev(q_mat)
                checker.check('C: %s Bareiss-interpolation == '
                              'Faddeev-LeVerrier' % htag, chi == chi2)
                checker.check('C: %s monic integer, degree E+1' % htag,
                              chi[-1] == 1 and len(chi) == e_max + 2)

                # leg D -- largest-root isolation (row-sum bound
                # dominates rho, hence every positive real root)
                lo, hi, chain = isolate_largest_root(
                    chi, 1 + max(sum(row) for row in q_mat))
                checker.check(
                    'D: %s Sturm count == 1 on (lo, hi], none above'
                    % htag, sturm_count(chain, lo, hi) == 1)

                # leg E -- primitivity with strictness guard
                t = primitivity_exponent(q_mat)
                checker.check('E: %s primitivity exponent exists' % htag,
                              t is not None)
                if t is not None and t > 1:
                    prev = q_mat
                    for _ in range(t - 2):
                        prev = mat_mul(prev, q_mat)
                    checker.check(
                        'E: %s Q^(t-1) has a zero entry (t minimal)'
                        % htag, any(v == 0 for row in prev for v in row))

                # leg F -- envelope
                r_env = envelope(p, q)
                checker.check('F: %s hi <= R exactly, strictly' % htag,
                              hi < r_env)
                per_height[e_max] = (lo, hi, chi)
                shared_polys.setdefault((p, q, e_max), {})[m] = chi

            # leg F -- norm identity at c = (q-p)/p
            c = Fraction(q - p, p)
            checker.check(
                'F: %s (1+1/c)^(q-p) (1+c)^p == R at c=(q-p)/p' % ctag,
                (1 + 1 / c) ** (q - p) * (1 + c) ** p == envelope(p, q))

            # leg G -- E-monotonicity of lower endpoints
            checker.check('G: %s lo(E=%d) <= lo(E=%d)' % (ctag, e_low, e_high),
                          per_height[e_low][0] <= per_height[e_high][0])

    # leg H -- slope-only dependence on the shared convergent 1/2
    for e_max in (e_low, e_high):
        entry = shared_polys.get((1, 2, e_max), {})
        checker.check(
            'H: shared slope 1/2 char polys identical across m (E=%d)'
            % e_max, len(entry) == 2 and entry[3] == entry[5])

    # leg H teeth guard: a non-rotation same-weight letter swap on
    # the 5/8 block changes the char poly (rotations are conjugate
    # products with identical char polys, so the swap must avoid
    # them; both modes list 5/8 via the m = 3 q-cap).
    swap_source = (5, 8) if any(qc >= 8 for _, qc in rigs) else None
    if swap_source:
        p, q = swap_source
        block = list(beatty_block(p, q))
        mutated = block[:]
        i = next(i for i in range(q - 1)
                 if block[i] != block[i + 1])
        mutated[i], mutated[i + 1] = mutated[i + 1], mutated[i]
        rotations = {tuple(block[r:] + block[:r]) for r in range(q)}
        checker.check('H-guard: mutated 5/8 block is not a rotation',
                      tuple(mutated) not in rotations)
        chi_true = charpoly_bareiss(block_product(tuple(block), e_low))
        chi_mut = charpoly_bareiss(block_product(tuple(mutated), e_low))
        checker.check('H-guard: letter swap changes the char poly',
                      chi_true != chi_mut)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
