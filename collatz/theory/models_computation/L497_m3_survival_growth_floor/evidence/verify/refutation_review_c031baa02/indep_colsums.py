#!/usr/bin/env python3
"""Reviewer leg 2 (fresh context): column sums, B(3,512), B(5,256),
the threshold inequalities and the failing control, by routes
different from the author's excess-indexed forward DP / backward
covector.

Route D (dominance count): colsum_e(w) is, by the survival definition
alone, the number of v in {0,1}^L whose prefix ones-counts a_t satisfy
e + a_t >= W_t for all t, W_t the prefix ones-count of w.  DP over the
ABSOLUTE ones-count a (not the excess), with the boundary W_t read off
the block.  No M_0 / M_1 matrices appear.

Route X (explicit matrix products): build M_0, M_1 as (D x D) integer
matrices, multiply them out into the window transfer product W and
read the column sums of W directly (small L only; validates D).

Route F (brute force): enumerate all 2^L paths at L <= 14 for every
block and every e in 0..|w|+1.

Then: B by route D for both rigs, digit counts, thresholds
B(3,512) 10^512 > 19^512, B(5,256) 50^256 > 99^256, the failing
control 191/100 (and 199/100 for m = 5), equality with the author's B,
bit length of B(3,512) against the '2^(477/512)' display, and the (ii)
properties (monotone, saturation, strictness) at small L on all e.
"""

import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L497_m3_survival_growth_floor/evidence'))
import main as author  # noqa: E402

from indep_blocks import word  # noqa: E402
from indep_blocks import r, f_floor  # noqa: E402
import bisect  # noqa: E402


def blocks_by_visit(m, L, J):
    """Blocks as windows at each cell's first visiting index (leg 1 route)."""
    bps = sorted((r(m, -c), -c) for c in range(0, L + 1))
    keys = [b[0] for b in bps]
    s = word(m, J + L + 1)
    vb = {}
    for j in range(1, J + 1):
        x = r(m, j)
        k = bisect.bisect_right(keys, x) - 1
        assert x != keys[k]
        if k not in vb:
            vb[k] = tuple(s[j:j + L])
        if len(vb) == L + 1:
            break
    assert len(vb) == L + 1, 'not all cells visited'
    return [vb[k] for k in range(L + 1)]


def colsum_dominance(w, e):
    """Route D: # v with e + a_t(v) >= W_t(w) for all t, DP over a."""
    L = len(w)
    # c[a] = number of prefixes of current length with a ones surviving
    c = {0: 1}
    W = 0
    for t in range(1, L + 1):
        W += w[t - 1]
        nc = {}
        for a, cnt in c.items():
            for da in (0, 1):
                a2 = a + da
                if e + a2 >= W:
                    nc[a2] = nc.get(a2, 0) + cnt
        c = nc
    return sum(c.values())


def colsum_brute(w, e):
    """Route F: explicit enumeration of all 2^L v-words."""
    L = len(w)
    n = 0
    for v in itertools.product((0, 1), repeat=L):
        ex = e
        ok = True
        for i in range(L):
            ex += v[i] - w[i]
            if ex < 0:
                ok = False
                break
        n += ok
    return n


def matrix(letter, D):
    """M_0 or M_1 as D x D list-of-rows integer matrix: M[e'][e]."""
    M = [[0] * D for _ in range(D)]
    for e in range(D):
        if letter == 0:
            M[e][e] = 1
            if e + 1 < D:
                M[e + 1][e] = 1
        else:
            M[e][e] = 1
            if e - 1 >= 0:
                M[e - 1][e] = 1
    return M


def matmul(A, B):
    D = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(D)) for j in range(D)]
            for i in range(D)]


def colsums_matrix(w, emax):
    """Route X: window transfer product W = M_{w_L} ... M_{w_1}; column
    sums for e = 0..emax.  Dimension emax + L + 1 suffices (excess from
    e rises at most L)."""
    L = len(w)
    D = emax + L + 1
    W = None
    for ch in w:
        M = matrix(ch, D)
        W = M if W is None else matmul(M, W)
    return [sum(W[ep][e] for ep in range(D)) for e in range(emax + 1)]


def main():
    ok = True

    def chk(name, cond):
        nonlocal ok
        ok &= bool(cond)
        print('  [%s] %s' % ('ok' if cond else 'FAIL', name))

    # --- small-L cross validation of the three routes and (ii) ---
    for m, L in [(3, 6), (5, 6), (3, 10), (5, 10), (3, 14), (5, 14)]:
        print('small L cross-validation m=%d L=%d' % (m, L))
        bl = blocks_by_visit(m, L, 5000)
        allok_d_f = allok_d_x = mono = sat = strict = True
        for w in bl:
            ones = sum(w)
            dv = [colsum_dominance(w, e) for e in range(ones + 2)]
            fv = [colsum_brute(w, e) for e in range(ones + 2)]
            xv = colsums_matrix(w, ones + 1)
            allok_d_f &= dv == fv
            allok_d_x &= dv == xv
            mono &= all(dv[e] <= dv[e + 1] for e in range(ones + 1))
            sat &= dv[ones] == 2 ** L and dv[ones + 1] == 2 ** L
            strict &= (ones == 0) or dv[ones - 1] < 2 ** L
        chk('route D == brute force for all blocks, e <= |w|+1', allok_d_f)
        chk('route D == explicit matrix products', allok_d_x)
        chk('(ii) monotone colsum_e <= colsum_{e+1}, e <= |w|', mono)
        chk('(ii) saturation colsum_e == 2^L at e = |w|, |w|+1', sat)
        chk('(ii) strictness colsum_{|w|-1} < 2^L', strict)
        # also on arbitrary (non-block) words: (ii) is a statement about
        # any w, check on all words of length L for L = 6
        if L == 6:
            m2 = s2 = True
            for w in itertools.product((0, 1), repeat=L):
                ones = sum(w)
                dv = [colsum_dominance(w, e) for e in range(ones + 2)]
                m2 &= all(dv[e] <= dv[e + 1] for e in range(ones + 1))
                s2 &= dv[ones] == 2 ** L and (ones == 0 or dv[ones - 1] < 2 ** L)
            chk('(ii) on ALL words of length %d' % L, m2 and s2)

    # --- certificate constants by route D on visiting-index blocks ---
    results = {}
    for m, L, (num, den), (mnum, mden) in [(3, 512, (19, 10), (191, 100)),
                                           (5, 256, (99, 50), (199, 100))]:
        print('certificate m=%d L=%d' % (m, L))
        bl = blocks_by_visit(m, L, 6000)
        sums = [colsum_dominance(w, 0) for w in bl]
        B = min(sums)
        results[m] = B
        print('  info: B has %d decimal digits, bit_length %d' %
              (len(str(B)), B.bit_length()))
        print('  info: argmin cell index = %s, multiplicity = %d' %
              (sums.index(B), sums.count(B)))
        aB = min(author.colsum_from_zero(w) for w in author.interval_blocks(m, L))
        chk('B (route D, visiting blocks) == author B', B == aB)
        chk('threshold B * %d^%d > %d^%d' % (den, L, num, L),
            B * den ** L > num ** L)
        chk('control %d/%d FAILS' % (mnum, mden),
            not (B * mden ** L > mnum ** L))
        chk('B >= 1', B >= 1)
        chk('B < 2^L', B < 2 ** L)
        # all-ones path survives from e=0 on every block: colsum_0 >= 1
        chk('every block colsum_0 >= 1', all(s >= 1 for s in sums))
        if m == 3:
            chk('B(3,512) has 144 digits', len(str(B)) == 144)
            # exact bracket of B^(1/512) to six decimals (binary search
            # on x^512 <= B 10^(6*512)); the card's Scope display says
            # 'near 2^(477/512) (display approximation ~1.907)'
            lo, hi = 1, 4 * 10 ** 6
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if mid ** 512 <= B * (10 ** 6) ** 512:
                    lo = mid
                else:
                    hi = mid - 1
            print('  info: %d/10^6 <= B(3,512)^(1/512) < %d/10^6' % (lo, lo + 1))
            chk('2^476 <= B(3,512) < 2^477 (so B^(1/512) < 2^(477/512))',
                (1 << 476) <= B < (1 << 477))
            disp_ok = 1906500 <= lo < 1907500
            print('  [%s] FINDING PROBE (not exit-determining): card display '
                  '~1.907 agrees with the exact bracket to three decimals'
                  % ('ok' if disp_ok else 'MISMATCH'))
        else:
            chk('B(5,256) has 77 digits', len(str(B)) == 77)
    print('ALL OK' if ok else 'SOME FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
