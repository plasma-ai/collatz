#!/usr/bin/env python3
"""Evidence for L83 (asymptotic size floor at 0.84).

What this checks
----------------
Everything on this side of the literature interface is
machine-checkable and is checked here:

1. Step 1 witness arithmetic, exhaustively for odd m <= N:
   m'' = (3m + 1)/2 is an integer, m'' == 2 (mod 3) (so 3 does not
   divide m''), m'' = T(m) = C(C(m)), and m'' > m. Parity coverage:
   m'' is even exactly when m == 1 (mod 4), and both classes occur
   -- so even-target coverage of the literature input is
   load-bearing, not incidental.
2. Oddness forcing, exhaustively for even m <= N: T(m) = m/2 < m
   (sigma_T(m) = 1), so an even number can never lie in S_V.
3. The bridge law's local form, exhaustively for n <= N: for even
   n, T(n) = C(n); for odd n, T(n) = C(C(n)). (The subsequence law
   "every T-iterate is a C-iterate" follows by induction on the
   orbit; the induction step is exactly this local law.)
4. Step 3's load-bearing computation: the forward C-orbit of 1 is
   the 3-cycle 1 -> 4 -> 2 -> 1.
5. Exact-integer brackets for the constants of part (c), with
   lambda = 1.7922310 as the exact rational 17922310/10^7:
   0.84175 < gamma_11 = log2(lambda) < 0.84176 via cross-powered
   pure-integer comparisons (a/b < log2(p/q) iff 2^a q^b < p^b),
   and the ladder ordering gamma_11 > 0.84 > 27/64 > 9/40 (the L104
   and L81 exponents) the same way.
6. The display constant of part (c): with C_max = 98.4009647 as the
   exact rational 984009647/10^7, the bracket
   1/394 < 1/(4 C_max) < 1/393 by pure integers.

NOT machine-checkable, documented as such:

- Part (b) rests on K-L 2003 Thm 6.1, whose threshold x_0(m'') is
  ineffective as published -- there is nothing finite to check even
  in principle at fixed x.
- The k = 11 LP feasible point behind part (c)'s constants is
  consumed at numeric-LP grade exactly as flagged in the statement;
  this script does NOT reconstruct or re-solve the mod-3^11
  inequality system (see the exact_lp_certification door).
- The B-side inequality N_B(x) >= pi_{m''}(x) is conditional on a
  hypothetical bad element and is not machine-checkable.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.4 s (default = full; exhaustive
sweeps to n_max = 500000).
"""

import sys

from tools import Checker, c_step, evidence_parser, t_step

LAMBDA_NUM, LAMBDA_DEN = 17922310, 10**7  # lambda_11 = 1.7922310
CMAX_NUM, CMAX_DEN = 984009647, 10**7  # C_max = 98.4009647


def log2_gt(a, b, p, q):
    """log2(p/q) > a/b, by pure integers: p^b > 2^a q^b."""
    return p**b > 2**a * q**b


# ------------------------------------------------------------ checks


def check_witness_arithmetic(checker, n_max):
    ok = True
    parities = set()
    for m in range(1, n_max + 1, 2):
        mpp2 = 3 * m + 1  # 2 m''
        mpp = mpp2 // 2
        if (mpp2 % 2 != 0 or mpp % 3 != 2 or t_step(m) != mpp
                or c_step(c_step(m)) != mpp or mpp <= m):
            ok = False
            break
        parities.add((m % 4, mpp % 2))
    checker.check(f'Step 1: odd m has m\'\' = (3m+1)/2 in Z, == 2 (mod 3), '
                  f'= T(m) = C^2(m), > m, m <= {n_max}', ok)
    checker.check('Step 1 parity coverage: m\'\' even iff m == 1 (mod 4), '
                  'both classes realized',
                  parities == {(1, 0), (3, 1)})


def check_oddness_forcing(checker, n_max):
    ok = all(t_step(m) == m // 2 and t_step(m) < m
             for m in range(2, n_max + 1, 2))
    checker.check(f'oddness forcing: even m has T(m) = m/2 < m '
                  f'(sigma_T = 1), m <= {n_max}', ok)


def check_bridge_law(checker, n_max):
    ok = all(t_step(n) == (c_step(n) if n % 2 == 0 else c_step(c_step(n)))
             for n in range(1, n_max + 1))
    checker.check(f'bridge law: T(n) = C(n) (even n) / C(C(n)) (odd n), '
                  f'n <= {n_max}', ok)


def check_trivial_cycle(checker):
    orbit = [1, c_step(1), c_step(c_step(1)), c_step(c_step(c_step(1)))]
    checker.check('Step 3: forward C-orbit of 1 is the cycle '
                  '1 -> 4 -> 2 -> 1',
                  orbit == [1, 4, 2, 1])


def check_gamma_bracket(checker):
    """0.84175 < gamma_11 < 0.84176 via the reduced fractions
    3367/4000 = 0.84175 and 5261/6250 = 0.84176 -- integer powers at
    exponents 4000 and 6250, exact and fast. This certifies the
    statement's 'gamma_11 ~ 0.84175' to the stated precision."""
    p, q = LAMBDA_NUM, LAMBDA_DEN
    checker.check('gamma_11 > 3367/4000 = 0.84175 exactly',
                  log2_gt(3367, 4000, p, q))
    checker.check('gamma_11 < 5261/6250 = 0.84176 exactly',
                  not log2_gt(5261, 6250, p, q))


def check_ladder_ordering(checker):
    checker.check('ladder: gamma_11 > 0.84 (= 21/25)',
                  log2_gt(21, 25, LAMBDA_NUM, LAMBDA_DEN))
    checker.check('ladder: 0.84 > 27/64 (L104 exponent)',
                  21 * 64 > 27 * 25, f'{21 * 64} > {27 * 25}')
    checker.check('ladder: 27/64 > 9/40 (L81 exponent)',
                  27 * 40 > 9 * 64, f'{27 * 40} > {9 * 64}')


def check_display_constant(checker):
    # 4 C_max = 393.6038588 exactly (as a rational with denominator
    # 10^7); bracket the display constant 1/(4 C_max) in
    # (1/394, 1/393) by pure integers.
    four_cmax = 4 * CMAX_NUM  # numerator of 4 C_max over CMAX_DEN
    checker.check('display constant: 393 < 4 C_max < 394, so '
                  '1/(4 C_max) in (1/394, 1/393)',
                  393 * CMAX_DEN < four_cmax < 394 * CMAX_DEN,
                  f'{393 * CMAX_DEN} < {four_cmax} < {394 * CMAX_DEN}')


def main():
    arguments = evidence_parser(
        'Verify L83: the machine-checkable side of the 0.84 asymptotic '
        'size floor (witness arithmetic, bridge law, constant brackets, '
        'ladder ordering, display constant). The literature theorems '
        '(K-L 2003 Thm 6.1 ineffective floor; Thm 2.2 with the k = 11 '
        'numeric-LP feasible point) and the conditional B-side '
        'inequality are consumed as flagged, not re-proved.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    n_max = 10_000 if quick else 500_000

    check_witness_arithmetic(checker, n_max)
    check_oddness_forcing(checker, n_max)
    check_bridge_law(checker, n_max)
    check_trivial_cycle(checker)
    check_gamma_bracket(checker)
    check_ladder_ordering(checker)
    check_display_constant(checker)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
