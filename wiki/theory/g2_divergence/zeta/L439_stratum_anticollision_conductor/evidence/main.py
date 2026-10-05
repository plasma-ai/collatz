#!/usr/bin/env python3
"""Evidence for L439 (within-stratum anti-collision, linear conductor).

What this checks
----------------
1. Exhaustively over every (A, k)-stratum (quick A <= 9, full
   A <= 12) and every pair V != W in the stratum:
   v2(C(V) - C(W)) == first index where V and W differ (the
   agreement length of the periodizations), and <= A - 2.
2. Attainment, twice: the constructive pair P|01 vs P|10
   (P = 1^{k-1} 0^{A-1-k}) realizes v2 == A - 2 in every stratum
   with 1 <= k <= A - 1, and the sweep's per-stratum maximum is
   exactly A - 2.
3. The conductor: the sweep witnesses injectivity of C mod 2^{A-1}
   on every stratum (no pair with v2 >= A - 1) and its failure mod
   2^{A-2} (the attainment pair), i.e. t*(A) = A - 1 exactly.
4. Cross-stratum scope fence: at A = 2, words 10 vs 11 give
   C = 1 vs 5, v2 = 2 != 1 = ell -- the equality does not
   transport across strata.
5. Falsifiability: corrupting one C(V) by +1 must break the
   valuation-agreement equality on some same-stratum pair -- the
   harness has teeth.

Exact integer arithmetic only; deterministic. Exit 0 iff all pass.
Runtime: ~0.1 s (--quick, A <= 9), ~0.4 s (full; dominated by the
~1.3M same-stratum pairs at A = 12).
"""

import sys

from tools import Checker, evidence_parser, v2


def branch_constants(A):
    """strata[k] = list of (mask, C(mask)) for words with k ones
    (bit i of mask = letter i)."""
    strata = [[] for _ in range(A + 1)]
    for mask in range(1 << A):
        C, ones_above = 0, 0
        for i in range(A - 1, -1, -1):
            if (mask >> i) & 1:
                C += 3 ** ones_above << i
                ones_above += 1
        strata[ones_above].append((mask, C))
    return strata


def first_diff(x, y):
    """First index where two masks (words) differ."""
    return v2(x ^ y)


def main():
    args = evidence_parser('Verify L439: within-stratum '
                           'v2(C(V) - C(W)) equals the first '
                           'differing index, is <= A - 2 and '
                           'attained, and the conductor is '
                           't*(A) = A - 1.').parse_args()
    ck = Checker()
    A_max = 9 if args.quick else 12

    ok_eq = ok_bound = ok_attain = ok_cond = True
    for A in range(2, A_max + 1):
        strata = branch_constants(A)
        for k in range(1, A):
            words = strata[k]
            stratum_max = -1
            for a in range(len(words)):
                mask_a, C_a = words[a]
                for b in range(a + 1, len(words)):
                    mask_b, C_b = words[b]
                    s = v2(C_a - C_b)
                    ok_eq &= s == first_diff(mask_a, mask_b)
                    ok_bound &= s <= A - 2
                    if s > stratum_max:
                        stratum_max = s
            # sweep attainment: the per-stratum max is exactly A - 2
            ok_attain &= stratum_max == A - 2
            # constructive pair: P = 1^{k-1} 0^{A-1-k}, V = P|01,
            # W = P|10 (letter i = bit i; the swap sits at positions
            # A-2, A-1)
            P = (1 << (k - 1)) - 1
            V = P | (1 << (A - 1))
            W = P | (1 << (A - 2))
            C_V = next(C for m, C in words if m == V)
            C_W = next(C for m, C in words if m == W)
            ok_attain &= v2(C_V - C_W) == A - 2
            # conductor: injective mod 2^{A-1} (bound), broken mod
            # 2^{A-2} (the pair)
            ok_cond &= (C_V - C_W) % (1 << (A - 1)) != 0
            ok_cond &= (C_V - C_W) % (1 << max(A - 2, 0)) == 0
    ck.check(f'v2(C(V) - C(W)) == first differing index, all '
             f'same-stratum pairs, A <= {A_max}', ok_eq)
    ck.check(f'bound v2 <= A - 2 on every same-stratum pair, '
             f'A <= {A_max}', ok_bound)
    ck.check('attainment: constructive pair P|01 vs P|10 hits A - 2 '
             'and equals the per-stratum sweep max, every stratum',
             ok_attain)
    ck.check('conductor t*(A) = A - 1: injective mod 2^{A-1}, broken '
             'mod 2^{A-2}, every stratum', ok_cond)

    # cross-stratum fence: A = 2, words 10 vs 11 (masks 1 and 3)
    strata2 = branch_constants(2)
    C_10 = next(C for m, C in strata2[1] if m == 1)
    C_11 = next(C for m, C in strata2[2] if m == 3)
    ck.check('cross-stratum witness: C(10) = 1, C(11) = 5, '
             'v2 = 2 != 1 = ell',
             C_10 == 1 and C_11 == 5
             and v2(C_10 - C_11) == 2 and first_diff(1, 3) == 1)

    # falsifiability: corrupt one C by +1; the corrupted word's
    # first-diff-0 pairs get an even difference where an odd one is
    # demanded, so the equality must break somewhere
    A = 6
    words = branch_constants(A)[3]
    broken = False
    victim_mask = words[0][0]
    corrupted = [(m, C + 1 if m == victim_mask else C)
                 for m, C in words]
    for a in range(len(corrupted)):
        for b in range(a + 1, len(corrupted)):
            s = v2(corrupted[a][1] - corrupted[b][1])
            if (s > A - 2
                    or s != first_diff(corrupted[a][0],
                                       corrupted[b][0])):
                broken = True
    ck.check('corrupted-C probe breaks the sweep', broken)

    return ck.finish()


if __name__ == '__main__':
    sys.exit(main())
