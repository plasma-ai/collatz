"""Attack A3 (part 1): anchor the reviewer's own DP.

(a) Reviewer's truncation vs reviewer's brute force over all parity
    words at k <= 16, E <= 10, both m (independent of the evidence's
    brute force, and beyond its k <= 12).
(b) Reviewer's tables vs the evidence's truncated_levels at k <= 400,
    E in a ladder (cross-implementation agreement).
(c) Ledger identity, monotonicity in k and E, gate iff, at every row.
(d) Level-1 convention: Shed_E(1) = 0 in the DP; the word "0" is the
    one level-1 death; ledger identity holds for j >= 2 only, and the
    death ledger 1/2 + sum jump g_(j-1)(0)/2^j + N(k)/2^k = 1 at k = 400.
"""

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L115_bounded_excess_fragments/evidence'))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from util.fragments import truncated_levels, full_levels  # author's
from indep import trunc, full_cocycle, nu, driving_fast

ok_all = True


def brute(m, kmax, emax):
    """Direct enumeration: confined counts S, first-dip Shed (word
    reading, so Shed(1) = 1), first-escape Esc, and never-dip N."""
    nus = [nu(m, j) for j in range(0, kmax + 1)]
    S = {}
    shed = {}
    esc = {}
    N = {}
    for k in range(1, kmax + 1):
        for E in range(emax + 1):
            S[(E, k)] = shed[(E, k)] = esc[(E, k)] = 0
        N[k] = 0
        for bits in range(1 << k):
            a = 0
            path = []
            for j in range(1, k + 1):
                a += (bits >> (j - 1)) & 1
                path.append(a - nus[j])
            if min(path) >= 0:
                N[k] += 1
            pre = path[:-1]
            pre_ok = (not pre) or min(pre) >= 0
            pre_hi = max(pre) if pre else 0
            for E in range(emax + 1):
                if min(path) >= 0 and max(path) <= E:
                    S[(E, k)] += 1
                if pre_ok and pre_hi <= E:
                    if path[-1] == -1:
                        shed[(E, k)] += 1
                    elif path[-1] == E + 1:
                        esc[(E, k)] += 1
    return S, shed, esc, N


for m in (3, 5):
    kmax, emax = 16, 10
    S, shed, esc, N = brute(m, kmax, emax)
    full = full_cocycle(m, kmax)
    ok = all(full[k - 1][2] == N[k] for k in range(1, kmax + 1))
    for E in range(emax + 1):
        rows = trunc(m, kmax, E)
        for j, sj, Sv, sh, es in rows:
            ok &= Sv == S[(E, j)]
            ok &= es == esc[(E, j)]
            if j >= 2:
                ok &= sh == shed[(E, j)]
            else:
                ok &= sh == 0 and shed[(E, j)] == 1
    print(f'm={m}: reviewer DP == reviewer brute force at k<={kmax}, '
          f'E<={emax} (sheds j>=2; word-reading Shed(1)=1): {ok}')
    ok_all &= ok

# (b),(c) cross-implementation at k <= 400
for m in (3, 5):
    K = 400
    full_mine = full_cocycle(m, K)
    full_theirs = full_levels(m, K)
    ok = all(a[2] == b[2] and a[3] == b[3] for a, b in zip(full_mine, full_theirs))
    nus = [nu(m, j) for j in range(0, K + 1)]
    prev = None
    for E in (0, 1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 24, 32, 48):
        mine = trunc(m, K, E)
        theirs = truncated_levels(m, K, E)
        ok &= mine == theirs
        for i in range(1, len(mine)):
            j, sj, Sv, sh, es = mine[i]
            Sp = mine[i - 1][2]
            ok &= Sv == 2 * Sp - sh - es
            ok &= (sj == 0 and sh == 0) or (sj == 1 and es == 0)
            ok &= Sv >= Sp
            ok &= Sv <= full_mine[i][2]
            ok &= (Sv == full_mine[i][2]) == (E >= j - nus[j])
            if prev is not None:
                ok &= prev[i][2] <= Sv
        prev = mine
    # (d) death ledger at k = K
    total = Fraction(1, 2) + Fraction(full_mine[-1][2], 1 << K)
    for i in range(1, len(full_mine)):
        j, sj, Nj, g0 = full_mine[i]
        if sj == 1:
            total += Fraction(full_mine[i - 1][3], 1 << j)
    ok &= total == 1
    print(f'm={m}: reviewer tables == evidence tables at k<={K} on the '
          f'ladder; ledger/monotone/gate-iff every row; death ledger at '
          f'k={K} sums to 1: {ok}')
    ok_all &= ok

# level-1 convention against the (i) ledger: applying the identity at
# j = 1 with the empty word S(0) = 1 needs Shed(1) = 1 (word reading);
# with the convention Shed(1) = 0 it would read 2 = S(1), false.  So
# the identity is a j >= 2 statement, exactly as the conventions say.
print('level-1: 2*1 - 1 - 0 == S(1) == 1 under word reading:',
      2 * 1 - 1 - 0 == 1, '; under convention Shed(1)=0 it would give',
      2 * 1 - 0 - 0)
# is level 2 a jump for m = 3, non-jump for m = 5?
print('s_2(m=3) =', driving_fast(3, 2)[0], ' s_2(m=5) =', driving_fast(5, 2)[0])
print('ALL OK' if ok_all else 'SOME CHECK FAILED')
