#!/usr/bin/env python3
"""Refutation review 4 of L115, leg B: sampled checks that can fail on
either side of the claimed boundaries, outside the evidence program.

B1  Part (ii) bounds on the actual sequences. The truncated DP S_E(k)
    (own implementation, nu from bit lengths) is run to k = KMAX for
    every recorded certificate; at every k the exact integer forms
      lower: S * den^(k-L) >= num^(k-L)                 (k >= L)
      upper: S * num^L * den^k <= 2^L den^L num^k
    are tested, and the empirical rate S(k)/S(k-L) at k = KMAX is
    printed in the claim's units.
B2  Part (i) on negative representatives. For each rig (m, b) and
    k <= 11, the classes r in [-2^(k-1), 2^(k-1)) are walked under the
    shortcut map; the confined counts must equal the DP S_E(k) and the
    words must be pairwise distinct (Terras bijection on Z, not only
    on the positive representatives the evidence walks).
B3  Part (iii) integer chain from scratch: the L498 constant gives
    N_3(k)/2^k <= (483/500)^k (r3 < 1932/1000 with 1932/2000 = 483/500);
    the per-step factor 19 * 500^2 / (20 * 483^2) > 1; J1 = 18409 by
    an exact binary search over [1, 2^16] of the integer predicate as
    re-derived here.
B4  Part (iii) share algebra, exactly: for J in a sample and every
    j in (J, 2J], the bound obtained by dividing (ii)'s upper bound
    at k = j - 1 by (*) is <= the stated closed form
    (2 den/num)^512 (19/10)^512 J (10 num/(19 den))^J (Fractions).
B5  Part (iii) forced death, sampled (floating point, illustrative,
    NOT a certificate): the untruncated cocycle normalised to unit
    mass is run to level 2 J for J in {J1, J1 + 1000}; the largest
    jump term g_(j-1)(0)/2^j over (J, 2J] is compared in log scale
    with (c/2) u^J / J, and the realised shares Shed_E(j)/g_(j-1)(0)
    at that j are printed for E in {2, 4, 5, 6}.
B6  Literal-uniformity witness: for every jump level j <= 200 and
    E >= (j - 1) - nu(j - 1), Shed_E(j) = g_(j-1)(0) exactly (share 1),
    so no decay bound with E-independent constants can hold.

Rerun from the repository root:
    uv run --no-sync python \
      wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/r4_bounds.py
Exit 0 iff every check passes. Runtime under a minute (numpy needed
for B5 only).
"""

import math
import sys
from fractions import Fraction

FAIL = []
KMAX = 6000

CERTS = {
    3: (512, {2: ((5, 3), (7, 4)), 4: ((9, 5), (28, 15)),
              5: ((28, 15), (17, 9)), 6: ((15, 8), (243, 128)),
              7: ((15, 8), (39, 20)), 8: ((17, 9), (39, 20)),
              12: ((19, 10), (39, 20)), 16: ((19, 10), (39, 20)),
              24: ((19, 10), (63, 32)), 32: ((19, 10), (63, 32)),
              48: ((19, 10), (255, 128))}),
    5: (256, {2: ((7, 4), (9, 5)), 4: ((15, 8), (39, 20)),
              8: ((19, 10), (63, 32)), 16: ((19, 10), (255, 128)),
              32: ((19, 10), (2, 1))}),
}


def check(label, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + label)
    if not ok:
        FAIL.append(label)


def jumps(m, K):
    """s[j] for j = 0..K (s[0], s[1] unused = 0): 1 iff some m^a has
    bit length j."""
    s = [0] * (K + 1)
    p = m
    while p.bit_length() <= K:
        s[p.bit_length()] = 1
        p *= m
    return s


def nus(m, K):
    s = jumps(m, K)
    nu = [0, 1]
    for j in range(2, K + 1):
        nu.append(nu[-1] + s[j])
    return nu


def trunc_dp(m, K, E):
    """S[k], shed[k] for k = 1..K of the ceiling-E fragment."""
    s = jumps(m, K)
    g = [1] + [0] * E
    S, shed = [0, 1], [0, 0]
    for j in range(2, K + 1):
        if s[j]:
            shed.append(g[0])
            g = [g[e] + (g[e + 1] if e < E else 0) for e in range(E + 1)]
        else:
            shed.append(0)
            g = [g[0]] + [g[e] + g[e - 1] for e in range(1, E + 1)]
        S.append(sum(g))
    return S, shed


def full_g0(m, K):
    s = jumps(m, K)
    g = [1]
    g0 = [0, 1]
    for j in range(2, K + 1):
        if s[j]:
            g = [g[e] + (g[e + 1] if e + 1 < len(g) else 0)
                 for e in range(len(g))]
        else:
            g = [g[0]] + [g[e] + g[e - 1] for e in range(1, len(g))] + [g[-1]]
        g0.append(g[0])
    return g0


def b1():
    for m, (L, certs) in CERTS.items():
        for E, ((ln, ld), (un, ud)) in sorted(certs.items()):
            S, _ = trunc_dp(m, KMAX, E)
            ok = True
            lo_l, lo_r = 1, 1               # den^(k-L), num^(k-L)
            up_l = un ** L                   # num^L den^k
            up_r = 2 ** L * ud ** L          # 2^L den^L num^k
            for k in range(1, KMAX + 1):
                up_l *= ud
                up_r *= un
                if k > L:
                    lo_l *= ld
                    lo_r *= ln
                ok &= S[k] * lo_l >= lo_r
                ok &= S[k] * up_l <= up_r
            r = math.exp((math.log(S[KMAX]) - math.log(S[KMAX - L])) / L)
            check(f'B1 m = {m}, E = {E}: lower {ln}/{ld} and upper '
                  f'{un}/{ud} bounds hold at every k <= {KMAX} '
                  f'(empirical rate {r:.6f})', ok)


def orbit_word(m, b, n, k):
    w = []
    for _ in range(k):
        w.append(n & 1)
        n = (m * n + b) // 2 if n & 1 else n // 2
    return tuple(w)


def b2():
    for m, b in ((3, 1), (3, -1), (5, 1), (5, -1)):
        nu = nus(m, 12)
        ok = True
        for k in range(1, 12):
            words = [orbit_word(m, b, r, k)
                     for r in range(-(1 << (k - 1)), 1 << (k - 1))]
            ok &= len(set(words)) == 1 << k
            for E in (0, 1, 2, 3, 5, 8):
                cnt = 0
                for w in words:
                    a, conf = 0, True
                    for j in range(1, k + 1):
                        a += w[j - 1]
                        e = a - nu[j]
                        conf &= 0 <= e <= E
                    cnt += conf
                ok &= cnt == trunc_dp(m, k, E)[0][k]
        check(f'B2 ({m}, {b:+d}): negative-representative classes give '
              f'distinct words and confined counts = DP, k <= 11', ok)


def P(J):
    # (10/19)^512 (19/20)^J >= 2 (483/500)^(2J), cleared of denominators
    return (10 ** 512 * 19 ** J * 500 ** (2 * J)
            >= 2 * 19 ** 512 * 20 ** J * 483 ** (2 * J))


def b3():
    check('B3 L498 constant: 65^65 * 1000^65 < 1932^65 * 24^24 * 41^41',
          65 ** 65 * 1000 ** 65 < 1932 ** 65 * 24 ** 24 * 41 ** 41)
    check('B3 1932/2000 = 483/500', Fraction(1932, 2000) == Fraction(483, 500))
    check('B3 step factor 19 * 500^2 > 20 * 483^2',
          19 * 500 ** 2 > 20 * 483 ** 2)
    lo, hi = 1, 1 << 16
    assert not P(lo) and P(hi)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if P(mid):
            hi = mid
        else:
            lo = mid
    check(f'B3 least J with P(J) is {hi} (= 18409)', hi == 18409)


def b4():
    c = Fraction(10, 19) ** 512
    u = Fraction(19, 20)
    ok = True
    for (num, den) in ((7, 4), (28, 15), (17, 9), (243, 128)):
        q = Fraction(num, den)
        for J in (1, 2, 7, 40, 133):
            stated = ((2 / q) ** 512 * Fraction(19, 10) ** 512 * J
                      * (10 * q / 19) ** J)
            for j in range(J + 1, 2 * J + 1):
                derived = ((2 / q) ** 512 * q ** (j - 1)
                           / (2 ** j * (c / 2) * u ** J / J))
                ok &= derived <= stated
    check('B4 share algebra: (ii)-upper / (*) <= stated closed form for '
          'all j in (J, 2J], sampled J, every certified-set rate', ok)


def b5():
    try:
        import numpy as np
    except ImportError:
        print('  [skip] B5 needs numpy')
        return
    J1 = 18409
    lc = 512 * math.log(10 / 19)
    for J in (J1, J1 + 1000):
        K = 2 * J
        s = jumps(3, K)
        v = np.zeros(K + 2)
        v[0] = 1.0
        n = 1                        # active length
        logN = 0.0                   # log N(j)
        best, bestj = -math.inf, None
        rec = {}
        for j in range(2, K + 1):
            if s[j]:
                if j > J:
                    t = math.log(v[0]) + logN - j * math.log(2) if v[0] > 0 else -math.inf
                    if t > best:
                        best, bestj = t, j
                lost = v[0]
                v[:n] = v[:n] + np.concatenate((v[1:n], [0.0]))
                v[n - 1] = v[n - 1]  # top entry kept
                tot = 2.0 - lost
            else:
                w = v[:n + 1].copy()
                w[1:n + 1] = v[1:n + 1] + v[0:n]
                v[:n + 1] = w
                n += 1
                tot = 2.0
            logN += math.log(tot)
            v[:n] /= tot
        target = lc - math.log(2) + J * math.log(19 / 20) - math.log(J)
        check(f'B5 (float, illustrative) J = {J}: max jump term '
              f'log = {best:.1f} at j = {bestj} >= log (c/2) u^J / J '
              f'= {target:.1f}', best >= target)
        for E in (2, 4, 5, 6):
            # truncated share at j = bestj, normalised the same way
            g = np.zeros(E + 1)
            g[0] = 1.0
            logS = 0.0
            for i in range(2, bestj):
                if s[i]:
                    g = g + np.concatenate((g[1:], [0.0]))
                else:
                    g = g + np.concatenate(([0.0], g[:-1]))
                t = g.sum()
                logS += math.log(t)
                g /= t
            logshed = math.log(g[0]) + logS          # Shed_E(bestj)
            # g_(bestj-1)(0) = exp(best) * 2^bestj
            share = logshed - (best + bestj * math.log(2))
            print(f'    E = {E}: log share Shed_E(j)/g_(j-1)(0) = '
                  f'{share:.1f}')


def b6():
    K = 200
    for m in (3, 5):
        s = jumps(m, K)
        nu = nus(m, K)
        g0 = full_g0(m, K)
        ok = True
        for j in range(3, K + 1):
            if not s[j]:
                continue
            E = (j - 1) - nu[j - 1]
            _, shed = trunc_dp(m, j, E)
            ok &= shed[j] == g0[j - 1] > 0
        check(f'B6 m = {m}: at every jump j <= {K}, the height '
              f'E = (j-1) - nu(j-1) sheds all first dips (share 1)', ok)


def main():
    b3()
    b4()
    b6()
    b2()
    b1()
    b5()
    print('ALL PASS' if not FAIL else f'{len(FAIL)} FAILED')
    return 1 if FAIL else 0


if __name__ == '__main__':
    sys.exit(main())
