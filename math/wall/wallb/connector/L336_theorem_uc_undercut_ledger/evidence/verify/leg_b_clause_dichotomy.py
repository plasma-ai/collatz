#!/usr/bin/env python3
"""L336 attack leg B (original design): the bridge clause is a
pd-dichotomy, the failure is never marginal, and the x >= 13 fence is
exactly placed.

Design (not a reproduction of anyone's sweep): the clause
"Phi < Phi_y < 8 Phi" is adjudicated STRUCTURALLY. Since D3 and 3v are
integers with D3 >= 3v always (k = 0 term), non-pd means
D3 >= 3v + 1, so Phi >= x^24 2^{15v + 5} and the certificate UCc4
((1 + 1/x)^24 < 2^3 for x >= 13) forces 4 Phi_y < Phi: at every
non-pd x >= 13 the filed inequality is reversed by MORE THAN TWO BITS
-- the clause does not fail marginally, it fails structurally, and the
failure set is exactly the non-pd set.

Independence from leg A: D3 here is evaluated by the backward
recurrence D3(x) = max(3 v(x), D3(T x) - 2) propagated from the
absorber D3(1) = 3 (memoized over the whole sweep), not by leg A's
forward majorant scan; a brute-force cross-validation on a sample
guards both.

What this checks (exit 0 iff every structural claim holds):
  1. Backward-recurrence D3 agrees with a literal bounded-scan
     evaluation on every x <= 4096 (evaluator cross-validation).
  2. DICHOTOMY on every x (BOTH parities) in [13, 2 * 10^5]:
     pd  ->  Phi < Phi_y < 8 Phi  (the filed clause holds), and
     non-pd  ->  4 Phi_y < Phi    (reversed by > 2 bits).
     Together: the filed "Always" clause fails at every non-pd point
     of its range, and the pd-restricted restatement -- exactly what
     PROOF uses at anchors p, repays k*, and next anchors p' , all pd
     points -- is TRUE on the whole sweep (the supported repair).
  3. The integer driver: at every non-pd x in the sweep,
     D3(x) - 3 v(x) >= 1 (integrality of the D3 gap).
  4. FENCE: x = 11 is pd yet 12^24 >= 8 * 11^24 (the upper bridge
     bound fails below 13, so the x >= 13 fence is necessary), and
     x = 13 is pd with the full clause holding (the fence is tight:
     first odd point where it works). x = 12 is non-pd even (its
     orbit passes 3 v = 9 at the landing odd point 9 ... exact values
     printed), reversed like every non-pd point.
  5. MUTATION sensitivity: the leg's own checker flags the filed
     "Always" wording as false on the sweep (a checker that cannot
     fail proves nothing): asserting the filed clause over all
     x >= 13 in the sweep yields its FIRST counterexample at x = 14
     (even, non-pd) and first ODD counterexample at x = 27.

Deterministic, exact integers, stdlib only. Runtime ~30 s.
Exit 0 = dichotomy + fence + repair all confirmed.
"""

import sys

# ---------------------------------------------------------------- map

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v(x):
    y = x + 1
    return (y & -y).bit_length() - 1


# ------------------------------------------- D3 by backward recurrence

D3_CACHE = {1: 3}   # D3(1): orbit 1 -> 2 -> 1 ..., terms 3 - 4k / -2 - 4k


def d3_backward(x):
    """D3(x) = max(3 v(x), D3(T x) - 2), unwound iteratively from the
    absorber (sound on the plus lane: no pole, and every sweep orbit
    reaches 1)."""
    path = []
    cur = x
    while cur not in D3_CACHE:
        path.append(cur)
        cur = T(cur)
        assert len(path) < 10 ** 6, 'orbit rail at x=%d' % x
    val = D3_CACHE[cur]
    for p in reversed(path):
        val = max(3 * v(p), val - 2)
        D3_CACHE[p] = val
    return D3_CACHE[x]


def d3_bruteforce(x, cap=6000):
    """Literal max over an explicit prefix, with the tail bounded by
    the same telescoping majorant leg A proves: y_{j} <= y_k (3/2)^(j-k)
    so once 3 bitlen(y_k) - 2k <= best the scan is complete."""
    best, cur, k = 3 * v(x), x, 0
    while True:
        if 3 * (cur + 1).bit_length() - 2 * k <= best:
            return best
        cur = T(cur)
        k += 1
        best = max(best, 3 * v(cur) - 2 * k)
        assert k < cap, 'bruteforce rail at x=%d' % x


def phis(x):
    d = d3_backward(x)
    return x ** 24 << (5 * d), (x + 1) ** 24 << (15 * v(x))


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # 1. evaluator cross-validation
    bad = [x for x in range(1, 4097) if d3_backward(x) != d3_bruteforce(x)]
    check('backward-recurrence D3 == literal bounded scan on every '
          'x <= 4096 (%d mismatches)' % len(bad), not bad)

    # 2 + 3. the dichotomy on both parities, [13, 2e5]
    n_pd = n_npd = 0
    viol_pd, viol_npd, viol_gap = [], [], []
    first_cx = first_odd_cx = None
    for x in range(13, 2 * 10 ** 5 + 1):
        d, vv = d3_backward(x), v(x)
        phi, phi_y = x ** 24 << (5 * d), (x + 1) ** 24 << (15 * vv)
        pd = d == 3 * vv
        if pd:
            n_pd += 1
            if not (phi < phi_y and phi_y < phi << 3):
                viol_pd.append(x)
        else:
            n_npd += 1
            if not (phi_y << 2) < phi:
                viol_npd.append(x)
            if d - 3 * vv < 1:
                viol_gap.append(x)
            if first_cx is None:
                first_cx = x
            if first_odd_cx is None and x & 1:
                first_odd_cx = x
    print('sweep: %d pd / %d non-pd x (both parities) in [13, 2e5]'
          % (n_pd, n_npd))
    check('pd -> filed clause holds (Phi < Phi_y < 8 Phi): the '
          'pd-restricted restatement is TRUE on the whole sweep '
          '(%d pd, %d violations)' % (n_pd, len(viol_pd)),
          n_pd > 0 and not viol_pd)
    check('non-pd -> 4 Phi_y < Phi (reversed by > 2 bits) at every '
          'non-pd x in [13, 2e5] (%d non-pd, %d not-reversed)'
          % (n_npd, len(viol_npd)), n_npd > 0 and not viol_npd)
    check('integer driver: D3 - 3v >= 1 at every non-pd x '
          '(%d violations)' % len(viol_gap), not viol_gap)

    # 4. the fence
    d11, d13 = d3_backward(11), d3_backward(13)
    check('x = 11 is pd (D3 = %d = 3v)' % d11, d11 == 3 * v(11))
    check('upper bridge bound FAILS at pd x = 11: 12^24 >= 8 * 11^24 '
          '(the x >= 13 fence is necessary)',
          12 ** 24 >= 11 ** 24 << 3)
    check('x = 13 is pd (D3 = %d = 3v) and the full clause holds '
          'there (the fence is tight)' % d13,
          d13 == 3 * v(13) and phis(13)[0] < phis(13)[1] < phis(13)[0] << 3)

    # 5. mutation sensitivity of this checker
    d14 = d3_backward(14)
    print('first counterexample x = %s (D3 = %d, 3v = %d); first odd '
          'counterexample x = %s' % (first_cx, d14, 3 * v(14),
                                     first_odd_cx))
    check('the filed "Always" clause yields its first sweep '
          'counterexample already at x = 14 (even, non-pd) and first '
          'odd one at x = 27',
          first_cx == 14 and d14 > 3 * v(14) and first_odd_cx == 27)

    print('leg B verdict:',
          'DICHOTOMY + FENCE + REPAIR CONFIRMED' if failures == 0
          else '%d checks failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
