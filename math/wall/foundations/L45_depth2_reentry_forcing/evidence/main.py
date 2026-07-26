#!/usr/bin/env python3
"""Evidence for L45 (depth-2 re-entry forcing).

What this checks
----------------
1. Drop identity (i), EXHAUSTIVE over odd n below the bound plus
   structured instances n = 2^tau m - 1 (tau <= 64, large odd m):
   t(n) >= 2 forces v(n) = 1 with t(T(n)) = t(n) - 1 exactly, and
   t(n) = 1 forces v(n) >= 2.
2. Halving-budget identity and inequality (ii) at EVERY cut K of
   every sampled orbit: e_K equals the cut-relative initial run
   plus completed block valuations plus the open block's partial
   run, and e_K >= 2 O_K - O_K^{t>=2} - 2. Starters: an exhaustive
   sweep, Mersenne numbers 2^j - 1 (maximal trailing-ones runs),
   powers of two (cuts inside the initial even run, exercising the
   cut-relative reading of I_K), the path records, and
   deterministic 128-bit starters. The inequality's slack is
   reported to attain 0 (the -2 is not improvable).
3. Witness package (iv): the exact -5 cycle
   -5 -> -14 -> -7 -> -20 -> -10 -> -5 under the residue-branch
   formula with parity word 10100 and odd t-values {2, 1}; the
   positive shadow n = 27 = -5 mod 32 following one full period
   (27 -> 82 -> 41 -> 124 -> 62 -> 31); the prefix odd-count
   formula 2m + [r >= 1] + [r >= 3] verified at every prefix length
   to 800; and the v-alternation {1, 2} of the word's blocks.
4. Certificates, all integer arithmetic: 36 > 32 and 4 < 5 (the
   witness density 2/5 sits strictly inside the window), 9 >= 8
   (the witness depth-2 share 1/2 clears log2(4/3)); the rational
   comparison template p/q <= 2 - log2(3) iff 3^q 2^p <= 4^q at
   415/1000 (in) and 416/1000 (out); and the five-digit bracket
   log2(4/3) in (0.41503, 0.41504) via 2^158497 > 3^100000 >
   2^158496.
5. Negation conjugacy (v): N(C(x)) = C^-(N(x)) branch-by-branch on
   a two-sided integer sweep, the (v,t) transfer identities
   v_2(-x + 1) = v_2(x - 1) and v_2(-3x - 1) = v_2(3x + 1) on odd
   x, and the witness mapping to the positive 3n-1 cycle
   5 -> 14 -> 7 -> 20 -> 10 -> 5.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.3 s (--quick: drop identity to 2^18, budget sweep to
2000, 200 cuts), ~1.7 s (default = full: drop identity to 2^21,
budget sweep to 10000, 400 cuts).
"""

import sys

from tools import Checker, collatz_c, collatz_t, evidence_parser

PATH_RECORDS = [27, 703, 2463, 6171, 77671, 837799]


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def t_of(n):
    return v2(n + 1)


def v_of(n):
    return v2(3 * n + 1)


# ------------------------------------------------------------ checks

def check_drop_identity(checker, bound):
    ok = True
    for n in range(1, bound, 2):
        tau, v = t_of(n), v_of(n)
        if tau >= 2:
            ok = ok and v == 1 and t_of(collatz_t(n)) == tau - 1
        else:
            ok = ok and v >= 2
    structured = 0
    for tau in range(1, 65):
        for m in (1, 3, 5, 2**64 + 1, 2**64 + 3, 3**40 + 2, 3**40 + 4):
            if m % 2 == 0:
                continue
            n = 2**tau * m - 1
            tau_true = t_of(n)  # = tau unless m == 1 merges runs
            v = v_of(n)
            if tau_true >= 2:
                ok = ok and v == 1 and t_of(collatz_t(n)) == tau_true - 1
            else:
                ok = ok and v >= 2
            structured += 1
    checker.check(
        f'(i) drop identity: t >= 2 => v = 1 with t(T(n)) = t(n) - 1, '
        f't = 1 => v >= 2; exhaustive odd n < {bound} plus {structured} '
        f'structured instances (tau <= 64, large odd m)', ok)


def budget_slack(n0, cuts):
    """Verify the identity and inequality of (ii) at every cut; return
    (ok, min slack)."""
    ok = True
    min_slack = None
    n = n0
    e_count = odd_count = deep_count = 0
    initial = 0          # cut-relative initial even run
    completed_v = 0      # sum of completed blocks' valuations
    partial = 0          # open block's partial run
    in_initial = n0 % 2 == 0
    open_block = False
    for _ in range(cuts):
        # advance one step
        if n % 2 == 0:
            e_count += 1
            if in_initial:
                initial += 1
            elif open_block:
                partial += 1
        else:
            in_initial = False
            if open_block:
                completed_v += partial
            partial = 0
            open_block = True
            odd_count += 1
            if t_of(n) >= 2:
                deep_count += 1
        n = collatz_c(n)
        # the block containing the previous odd step completes when
        # the NEXT odd value is reached; at the cut, count it partial
        ok = ok and e_count == initial + completed_v + partial
        slack = e_count - (2 * odd_count - deep_count - 2)
        ok = ok and slack >= 0
        if min_slack is None or slack < min_slack:
            min_slack = slack
    return ok, min_slack


def check_halving_budget(checker, sweep_bound, cuts):
    starters = (list(range(1, sweep_bound + 1))
                + [2**j - 1 for j in range(3, 40, 4)]
                + [2**j for j in range(3, 40, 6)]
                + PATH_RECORDS
                + [2**128 + 27 + 977 * i for i in range(5)])
    ok = True
    min_slack = None
    for n0 in starters:
        good, slack = budget_slack(n0, cuts)
        ok = ok and good
        if min_slack is None or slack < min_slack:
            min_slack = slack
    ok = ok and min_slack == 0
    checker.check(
        f'(ii) halving budget: identity exact and inequality '
        f'e_K >= 2 O_K - O_K^(t>=2) - 2 at every cut, {len(starters)} '
        f'starters x {cuts} cuts (incl. Mersenne, powers of two, '
        f'records, 128-bit); min slack = {min_slack} (the -2 is sharp)',
        ok)


def c_signed(n):
    """Charter map by the residue-branch formula (collatz_c refuses
    non-positive integers; the witness cycle is negative)."""
    return n // 2 if n % 2 == 0 else 3 * n + 1


def check_witness(checker, formula_length):
    # the -5 cycle, exactly
    cycle = [-5]
    for _ in range(5):
        cycle.append(c_signed(cycle[-1]))
    ok = cycle == [-5, -14, -7, -20, -10, -5]
    word = [x % 2 for x in cycle[:5]]
    ok = ok and word == [1, 0, 1, 0, 0]
    ok = ok and v2(-5 + 1) == 2 and v2(-7 + 1) == 1  # odd t-values {2, 1}
    # positive shadow: 27 = -5 mod 32 follows one full period
    ok = ok and (27 - (-5)) % 32 == 0
    shadow = [27]
    for _ in range(5):
        shadow.append(collatz_c(shadow[-1]))
    ok = ok and shadow == [27, 82, 41, 124, 62, 31]
    ok = ok and [x % 2 for x in shadow[:5]] == word
    # prefix odd-count formula 2m + [r >= 1] + [r >= 3] to length bound
    w = (1, 0, 1, 0, 0) * (formula_length // 5 + 1)
    count = 0
    for length in range(1, formula_length + 1):
        count += w[length - 1]
        m, r = divmod(length, 5)
        ok = ok and count == 2 * m + (1 if r >= 1 else 0) + (1 if r >= 3 else 0)
    # v-alternation: blocks "10" (v = 1) and "100" (v = 2)
    ok = ok and v2(3 * (-5) + 1) == 1 and v2(3 * (-7) + 1) == 2
    checker.check(
        f'(iv) witness: -5 cycle exact (word 10100, odd t-values '
        f'{{2, 1}}, v-alternation {{1, 2}}), shadow 27 = -5 mod 32 '
        f'follows one period to 31, prefix-count formula '
        f'2m + [r>=1] + [r>=3] exact to length {formula_length}', ok)


def check_certificates(checker):
    ok = 6**2 > 2**5 and 4 < 5      # 2/5 strictly inside the window
    ok = ok and 3**2 >= 2**3        # witness depth-2 share 1/2 >= log2(4/3)
    # template p/q <= 2 - log2(3) iff 3^q 2^p <= 4^q
    ok = ok and 3**1000 * 2**415 <= 4**1000
    ok = ok and 3**1000 * 2**416 > 4**1000
    # log2(4/3) in (0.41503, 0.41504): 2^158497 > 3^100000 > 2^158496
    ok = ok and 2**158497 > 3**100000 > 2**158496
    checker.check(
        'certificates: 36 > 32, 4 < 5, 9 >= 8; template 415/1000 in, '
        '416/1000 out; log2(4/3) in (0.41503, 0.41504) by integer '
        'powers', ok)


def check_negation_conjugacy(checker, sweep):
    def c_minus(n):
        return n // 2 if n % 2 == 0 else 3 * n - 1

    ok = True
    for x in range(-sweep, sweep + 1):
        ok = ok and -c_signed(x) == c_minus(-x)
        if x % 2 == 1 and x not in (1, -1):
            ok = ok and v2(-x + 1) == v2(x - 1)
            ok = ok and v2(-3 * x - 1) == v2(3 * x + 1)
    mirror = [5]
    for _ in range(5):
        mirror.append(c_minus(mirror[-1]))
    ok = ok and mirror == [5, 14, 7, 20, 10, 5]
    checker.check(
        f'(v) negation conjugacy: -C(x) = C^-(-x) on |x| <= {sweep}, '
        f'(v,t) transfer identities on odd x, witness maps to the '
        f'positive 3n-1 cycle 5 -> 14 -> 7 -> 20 -> 10 -> 5', ok)


def main():
    arguments = evidence_parser(
        'Verify L45 (depth-2 re-entry forcing): the drop identity '
        'exhaustively, the halving-budget identity and inequality at '
        'every cut, the (10100)^inf witness with its positive shadow, '
        'the integer certificates with the log2(4/3) bracket, and the '
        'negation-conjugacy transfer.').parse_args()
    checker = Checker()
    quick = arguments.quick
    check_drop_identity(checker, 2**18 if quick else 2**21)
    check_halving_budget(checker, 2000 if quick else 10000,
                         200 if quick else 400)
    check_witness(checker, 800)
    check_certificates(checker)
    check_negation_conjugacy(checker, 2000 if quick else 10000)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
