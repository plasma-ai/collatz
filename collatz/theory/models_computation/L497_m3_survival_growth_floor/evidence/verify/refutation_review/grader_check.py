#!/usr/bin/env python3
"""Grader spot-check for the L497 review (fresh-context grader).

Re-derives, with the grader's own code, the two load-bearing steps of
L497's proof and the arithmetic the verdict rides on:

  step (i)   partition coverage: the set of distinct length-L windows
             occurring in the driving word at offsets j >= 1 has exactly
             L + 1 members and equals the set of interval blocks that the
             author's frozen rule produces (imported from the frozen
             worktree, read only);
  step (iii) chaining and threshold: colsum_0 by a plain excess walk with
             death, B = min over blocks, the two integer threshold
             inequalities, N_m(k) from the raw survival table (no word,
             no excess), and the exact floors N3(k) >= (19/10)^(k-512),
             N5(k) >= (99/50)^(k-256) for k = 1..700 together with
             N_m(k) >= B^floor((k-1)/L);
  finding 1  the proof's display conversion reverses for k < L;
  finding 4  the exact bracket of B(3,512)^(1/512) versus the card's
             '~1.907'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L497_m3_survival_growth_floor/evidence'))
import main as frozen  # noqa: E402  (author's frozen block rule, read only)

ok = True


def chk(name, cond):
    global ok
    ok &= bool(cond)
    print('  [%s] %s' % ('ok' if cond else 'FAIL', name))


def driving_word(m, n):
    """s_1..s_n with s_j = f(j) - f(j-1), f(j) = floor(j log_m 2), by
    the largest power of m not exceeding 2^j (exact integers)."""
    out = []
    f_prev = 0
    p = 1                                    # m^f_prev
    for j in range(1, n + 1):
        t = 1 << j
        f = f_prev
        while p * m <= t:
            p *= m
            f += 1
        out.append(f - f_prev)
        f_prev = f
    return out


def colsum0(w):
    """Surviving L-step paths from excess 0 over w: walk the excess
    distribution, drop mass that would go negative."""
    dist = {0: 1}
    for letter in w:
        nd = {}
        for e, c in dist.items():
            for v in (0, 1):
                e2 = e + v - letter
                if e2 >= 0:
                    nd[e2] = nd.get(e2, 0) + c
        dist = nd
    return sum(dist.values())


def raw_counts(m, K):
    """N_m(1..K) from the survival definition m^{a_i} > 2^i directly."""
    table = {0: 1}
    N = []
    for i in range(1, K + 1):
        t = 1 << i
        nt = {}
        for a, c in table.items():
            for a2 in (a, a + 1):
                if m ** a2 > t:
                    nt[a2] = nt.get(a2, 0) + c
        table = nt
        N.append(sum(table.values()))
    return N


K = 700
for m, L, (num, den), (cnum, cden) in [(3, 512, (19, 10), (191, 100)),
                                       (5, 256, (99, 50), (199, 100))]:
    print('rig m=%d L=%d' % (m, L))
    J = 3000
    s = driving_word(m, J + L)
    occurring = set(tuple(s[j:j + L]) for j in range(1, J + 1))
    blocks = frozen.interval_blocks(m, L)
    chk('exactly L+1 distinct windows occur at 1 <= j <= %d' % J,
        len(occurring) == L + 1)
    chk('occurring windows == frozen rule blocks (as sets)',
        occurring == set(blocks))
    chk('window at j = 0 (s_1..s_L) is also a block',
        tuple(s[0:L]) in set(blocks))
    sums = [colsum0(w) for w in blocks]
    B = min(sums)
    chk('B >= 1 and B < 2^L', 1 <= B < (1 << L))
    chk('threshold B * %d^%d > %d^%d' % (den, L, num, L),
        B * den ** L > num ** L)
    chk('control %d/%d fails' % (cnum, cden), not (B * cden ** L > cnum ** L))
    N = raw_counts(m, K)
    chk('N_m(1) == 1 and N_m nondecreasing to %d' % K,
        N[0] == 1 and all(N[i] <= N[i + 1] for i in range(K - 1)))
    chk('N_m(k) >= B^floor((k-1)/L), k = 1..%d' % K,
        all(N[k - 1] >= B ** ((k - 1) // L) for k in range(1, K + 1)))
    floors = True
    for k in range(1, K + 1):
        if k >= L:
            floors &= N[k - 1] * den ** (k - L) >= num ** (k - L)
        else:
            floors &= N[k - 1] * num ** (L - k) >= den ** (L - k)
    chk('N_m(k) >= (%d/%d)^(k-%d) exactly, k = 1..%d' % (num, den, L, K),
        floors)
    chk('chaining N_m(j+L) >= B N_m(j), j = 1..%d' % (K - L),
        all(N[j + L - 1] >= B * N[j - 1] for j in range(1, K - L + 1)))
    # finding 1: for k < L, (B^(1/L))^(k-L) < (num/den)^(k-L), i.e.
    # B^(L-k) * den^(L*(L-k)) ... simplest at k = L-1: B^(-1/L) < den/num
    # iff B * den^L > num^L, which is the certified inequality itself.
    chk('finding 1: at k = L-1 the conversion is reversed exactly when '
        'the threshold holds', B * den ** L > num ** L)
    if m == 3:
        chk('finding 4: 2^476 <= B(3,512) < 2^477', (1 << 476) <= B < (1 << 477))
        # bracket B^(1/512) to 6 decimals by integer comparison
        lo, hi = 10 ** 6, 4 * 10 ** 6
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid ** 512 <= B * (10 ** 6) ** 512:
                lo = mid
            else:
                hi = mid - 1
        print('  info: B(3,512)^(1/512) in [%d, %d) / 10^6' % (lo, lo + 1))
        chk('finding 4: bracket rounds to 1.905, not 1.907',
            1905000 <= lo < 1906000)
        chk('finding 4: bracket above 1.9 (certified) and below 1.91 (control)',
            1900000 < lo < 1910000)
print('ALL OK' if ok else 'SOME FAIL')
sys.exit(0 if ok else 1)
