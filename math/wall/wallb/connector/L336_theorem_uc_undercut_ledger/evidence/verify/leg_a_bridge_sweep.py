#!/usr/bin/env python3
"""L336 attack leg A: independent reproduction of the bridge-clause kill.

Target clause (L336 statement, the y/x BRIDGE): "Always Phi < Phi_y,
and 0 < Lambda - log2 Phi < 3 for x >= 13 (certificate UCc4)."

With Lambda = log2 Phi_y, the clause is exactly the two integer
compares  Phi(x) < Phi_y(x) < 2^3 Phi(x).  Definitions consumed from
L332 as filed: v(x) = v_2(x + 1); D3(x) = max_{k>=0} (3 v(T^k x) - 2k);
x pd iff D3(x) = 3 v(x); Phi(x) = x^24 2^{5 D3(x)};
Phi_y(x) = (x + 1)^24 2^{15 v(x)}.

This leg is an independent implementation (not derived from the
evidence estate): D3 is evaluated by a forward scan with a
bit-length majorant stopping rule proved in-line, not the evidence's
cube-certificate rule.

What this checks (exit 0 iff the REFUTATION reproduces exactly):
  1. x = 27 is a non-pd odd point >= 13 and the clause FAILS there
     (Phi_y(27) < Phi(27), so both "Phi < Phi_y" and the lower bridge
     bound fail) -- the manager's spot witness, reproduced.
  2. Sweep of every odd x in [13, 10^5]: the clause HOLDS at every pd
     point and FAILS at EVERY non-pd point; the non-pd count is
     printed and pinned (manager reported 6635 with 6635/6635
     failing).
  3. At every non-pd odd x in the sweep the failing part is exactly
     the lower bound (Phi_y <= Phi); the upper bound Phi_y < 8 Phi
     never fails anywhere in the sweep.

Deterministic, exact integer arithmetic, no imports beyond stdlib.
Runtime ~20 s. Exit 0 = the refutation of the clause as worded is
confirmed; exit 1 = the clause survived this leg (or counts drifted).
"""

import sys

# ---------------------------------------------------------------- map

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v(x):
    """v(x) = v_2(x + 1) (0 at even x)."""
    y = x + 1
    return (y & -y).bit_length() - 1


def d3(x):
    """D3(x) = max_{k>=0} (3 v(T^k x) - 2k), all orbit points scored.

    Stopping rule (proved): y_{j+1} <= (3/2) y_j along T for y = x + 1
    (odd step: exactly 3y/2; even step: (y + 1)/2 <= (3/2) y). Hence
    for j >= k:  term_j = 3 v(x_j) - 2j <= 3 log2 y_j - 2j
    <= (3 log2 y_k - 2k) - (j - k)(2 - 3 log2(3/2)), and
    2 - 3 log2(3/2) > 0, so every term at index >= k is
    < M_k := 3 bitlen(y_k) - 2k.  Once M_k <= best, no later term can
    win. Terminates on every orbit reaching the 1 <-> 2 cycle.
    """
    best = 3 * v(x)
    cur, k = x, 0
    while True:
        m = 3 * (cur + 1).bit_length() - 2 * k
        if m <= best:
            return best
        cur = T(cur)
        k += 1
        term = 3 * v(cur) - 2 * k
        if term > best:
            best = term
        assert k < 10 ** 6, 'd3 scan railed at x=%d' % x


def clause(x):
    """The filed bridge at x: (lower, upper) = (Phi < Phi_y, Phi_y < 8 Phi)."""
    phi = x ** 24 << (5 * d3(x))
    phi_y = (x + 1) ** 24 << (15 * v(x))
    return phi < phi_y, phi_y < phi << 3


def main():
    failures = 0

    def check(label, ok):
        nonlocal failures
        print(('PASS' if ok else 'FAIL'), label)
        if not ok:
            failures += 1

    # 1. the manager's spot witness x = 27
    d27, v27 = d3(27), v(27)
    lo27, up27 = clause(27)
    check('x = 27 is odd, >= 13, non-pd (D3 = %d > 3v = %d)'
          % (d27, 3 * v27), 27 & 1 and d27 > 3 * v27)
    check('the clause FAILS at x = 27: Phi_y <= Phi (lower bound and '
          '"Always Phi < Phi_y" both false)', not lo27)
    check('the upper bound alone holds at x = 27 (failure is exactly '
          'the lower side)', up27)

    # 2 + 3. full sweep, odd x in [13, 1e5]
    n_pd = n_npd = 0
    pd_viol = []          # pd points where the filed clause fails
    npd_ok = []           # non-pd points where the filed clause holds
    upper_viol = []       # any point failing the upper bound
    for x in range(13, 10 ** 5 + 1, 2):
        pd = d3(x) == 3 * v(x)
        lo, up = clause(x)
        if not up:
            upper_viol.append(x)
        if pd:
            n_pd += 1
            if not (lo and up):
                pd_viol.append(x)
        else:
            n_npd += 1
            if lo and up:
                npd_ok.append(x)
    print('sweep: %d pd / %d non-pd odd x in [13, 1e5]' % (n_pd, n_npd))
    check('clause HOLDS at every pd odd x in [13, 1e5] '
          '(%d points, %d violations)' % (n_pd, len(pd_viol)),
          n_pd > 0 and not pd_viol)
    check('clause FAILS at EVERY non-pd odd x in [13, 1e5] '
          '(%d points, %d survivors)' % (n_npd, len(npd_ok)),
          n_npd > 0 and not npd_ok)
    check('non-pd count matches the manager figure 6635', n_npd == 6635)
    check('the upper bound Phi_y < 8 Phi never fails in the sweep '
          '(the kill is exactly the lower side)', not upper_viol)

    print('leg A verdict:',
          'REFUTATION REPRODUCED' if failures == 0 else
          '%d checks failed' % failures)
    return 0 if failures == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
