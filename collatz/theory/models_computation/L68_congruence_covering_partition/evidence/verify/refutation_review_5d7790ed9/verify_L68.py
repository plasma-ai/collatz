#!/usr/bin/env python3
"""Independent reviewer legs for L68 (fresh-context review, subject 5d7790ed9).

Structurally different from the author's evidence:
  * layer-1 classification by DIRECT per-residue orbit simulation of every
    residue mod 2^k (vectorised, no affine bookkeeping, no alive-trie
    expansion), with three representatives per class (c, c + 2^k, c - 2^k)
    to test class-invariance including negative members;
  * minimal complete-DFA sizes by (a) GLOBAL partition refinement over all
    trie states plus the dead sink (no depth-by-depth assumption) and (b)
    explicit residual (suffix) sets for small k;
  * lattice DP by BACKWARD memoised completion counting (not the author's
    forward sweep), plus a bit-mask brute force over parity words to k = 24;
  * layer 2 by direct orbit of representatives / members, exact integers.
Exact integer arithmetic throughout (numpy int64 where the bounds allow;
verified below to stay under 2^62).
"""
import sys
import time
from functools import lru_cache
from pathlib import Path

import numpy as np

# The author's evidence folder, located from this file's own place in the
# record folder <card>/evidence/verify/refutation_review_5d7790ed9/. At review
# time this constant named a frozen extraction of the same bytes in scratch;
# the folder it names now is byte-identical to `git show 5d7790ed9:<path>`
# for util/ndk.py at filing. Only the author-comparison legs import from it.
EXTRACTION = str(Path(__file__).resolve().parents[2])
sys.path.insert(0, EXTRACTION)
from util.ndk import expand as author_expand  # noqa: E402  (author output, compared against)
from util.ndk import minimal_sizes as author_minimal_sizes  # noqa: E402

FAILS = []
def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILS.append(name)
    return ok

# ---------------------------------------------------------------------------
# Layer 1: direct classification of every residue mod 2^k
# ---------------------------------------------------------------------------

def direct_orbit_levels(m, b, k, shift=0):
    """For every residue c in [0, 2^k): first-dip level (0 = never dipped
    through k), the odd-step count a_k and T^k(rep) of the representative
    rep = c + shift*2^k (with rep = 2^k when c == 0 and shift == 0, i.e. a
    positive representative; negative shift gives negative reps).
    Direct orbit simulation; the drift test 2^j > m^{a_j} at every j."""
    size = 1 << k
    c = np.arange(size, dtype=np.int64)
    rep = c + np.int64(shift) * size
    if shift == 0:
        rep = rep.copy()
        rep[0] = size
    n = rep.copy()
    a = np.zeros(size, dtype=np.int64)
    level = np.zeros(size, dtype=np.int64)
    for j in range(1, k + 1):
        odd = (n & 1).astype(bool)
        # exact: m*n+b is even for odd n; n even in the other branch
        n = np.where(odd, (m * n + b) // 2, n // 2)
        a += odd
        dips = (np.int64(1) << j) > (np.int64(m) ** a)
        level = np.where((level == 0) & dips, j, level)
    return level, a, n, rep

def value_bound_ok(m, k):
    # |T^k(rep)| <= (max(|rep|) * m^k) roughly; check int64 headroom
    return (3 * (1 << k)) * (m ** k) < (1 << 62)

# ---------------------------------------------------------------------------
# DFA minimisation, my own two routes
# ---------------------------------------------------------------------------

def alive_by_depth(m, b, K):
    """alive[j] = set of residues c mod 2^j never dipped through j, from the
    direct level arrays (level_j == 0 at horizon k = j)."""
    alive = [{0}]
    for j in range(1, K + 1):
        lev, _, _, _ = direct_orbit_levels(m, b, j)
        alive.append(set(np.nonzero(lev == 0)[0].tolist()))
    return alive

def minimal_size_global_refinement(alive, k):
    """Minimal complete DFA size for the fixed-length language ND_k by
    Moore-style partition refinement over ALL states (every alive trie node
    (j, c), j <= k, plus one dead sink), iterated to a fixed point."""
    states = [(j, c) for j in range(k + 1) for c in alive[j]]
    DEAD = ('dead',)
    states.append(DEAD)
    def delta(s, letter):
        if s == DEAD:
            return DEAD
        j, c = s
        if j == k:
            return DEAD
        cc = c + (letter << j)
        return (j + 1, cc) if cc in alive[j + 1] else DEAD
    block = {s: (1 if (s != DEAD and s[0] == k) else 0) for s in states}
    while True:
        sig = {s: (block[s], block[delta(s, 0)], block[delta(s, 1)]) for s in states}
        ids = {}
        new = {}
        for s in states:
            new[s] = ids.setdefault(sig[s], len(ids))
        if len(ids) == len(set(block.values())):
            return len(ids)
        block = new

def minimal_size_residuals(alive, k):
    """Count distinct residual languages: for each alive prefix (j, c) the
    exact set of accepted suffixes as a frozenset of tuples; plus the empty
    residual (dead sink, always reachable for k >= 1)."""
    suffixes = {(k, c): frozenset({()}) for c in alive[k]}
    for j in range(k - 1, -1, -1):
        for c in alive[j]:
            s = set()
            for letter in (0, 1):
                cc = c + (letter << j)
                if cc in alive[j + 1]:
                    s.update((letter,) + w for w in suffixes[(j + 1, cc)])
            suffixes[(j, c)] = frozenset(s)
    distinct = set(suffixes.values())
    assert frozenset() not in distinct
    return len(distinct) + 1

# ---------------------------------------------------------------------------
# Lattice DP, backward memoised; brute force over parity words
# ---------------------------------------------------------------------------

def dp_backward(m, K):
    """N[k] = number of length-k parity words whose every prefix of length j
    satisfies 2^j <= m^{a_j}; computed as completions from state (j, a)."""
    @lru_cache(maxsize=None)
    def completions(j, a, k):
        # number of ways to extend an alive prefix of length j with a ones
        # to an alive word of length k
        if j == k:
            return 1
        total = 0
        for a1 in (a, a + 1):
            if (1 << (j + 1)) <= m ** a1:
                total += completions(j + 1, a1, k)
        return total
    N = [completions(0, 0, k) for k in range(K + 1)]
    # g(j) = alive words of length j-1 whose 0-extension dips (1-extension
    # never dips: 2^j <= 2 m^a < m^{a+1}); count alive (j-1)-words by a.
    g = [0] * (K + 1)
    for j in range(1, K + 1):
        # count alive words of length j-1 with a ones
        cnt = {}
        # forward count restricted to length j-1 via completions trick:
        # number of alive words of length j-1 ending in state a =
        # number of paths from (0,0) to (j-1,a) staying alive; compute by
        # a tiny forward table (different code path from the author's but
        # same math); used only for g.
        ways = {0: 1}
        for i in range(1, j):
            nxt = {}
            for a, w in ways.items():
                for a1 in (a, a + 1):
                    if (1 << i) <= m ** a1:
                        nxt[a1] = nxt.get(a1, 0) + w
            ways = nxt
        for a, w in ways.items():
            if (1 << j) > m ** a:          # appending 0 dips
                g[j] += w
            assert (1 << j) <= m ** (a + 1)  # appending 1 never dips
    return N, g

def brute_force_words(m, K):
    """N(k) for k <= K by exhaustive parity-word enumeration with bit tricks
    (a third route, independent of both DPs): word w in [0, 2^k), a_j =
    popcount of low j bits."""
    N = [1]
    for k in range(1, K + 1):
        w = np.arange(1 << k, dtype=np.int64)
        alive = np.ones(1 << k, dtype=bool)
        a = np.zeros(1 << k, dtype=np.int64)
        for j in range(1, k + 1):
            a += (w >> (j - 1)) & 1
            alive &= (np.int64(1) << j) <= (np.int64(m) ** a)
        N.append(int(alive.sum()))
    return N

def staircase_set(m, K):
    return {j for j in range(1, K + 1)
            if any((1 << (j - 1)) <= m ** a < (1 << j) for a in range(0, 64))}

# ---------------------------------------------------------------------------
# exact scalar orbit helpers (Python ints, any sign)
# ---------------------------------------------------------------------------

def T(x, m, b):
    return (m * x + b) // 2 if x & 1 else x // 2

def orbit_data(n, j, m, b):
    """(T^j(n), a_j) by direct simulation on Python ints (any sign)."""
    a = 0
    v = n
    for _ in range(j):
        if v & 1:
            a += 1
            v = (m * v + b) // 2
        else:
            v //= 2
    return v, a

def ceil_div(p, q):
    return -((-p) // q)

# ---------------------------------------------------------------------------
def main():
    t0 = time.time()
    N3_RECORDED = (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734,
                   1295, 2114, 4228, 7495, 14990, 27328, 46611, 93222)
    N5_RECORDED = (1, 2, 3, 6, 10, 20, 35, 70, 140, 266, 532, 1008)
    ND3_MIN = (3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40, 74, 111, 112, 220,
               322, 323, 582, 583, 1117, 1581, 1582)
    HORIZON = {(3, 1): 22, (3, -1): 12, (5, 1): 12}

    print('== A. int64 headroom')
    for (m, b), K in HORIZON.items():
        check(f'int64 headroom for m={m}, k<={K}', value_bound_ok(m, K))

    print('== B. Layer 1 by direct orbit classification; class invariance')
    levels = {}
    orbit = {}
    for (m, b), K in HORIZON.items():
        tag = f'({m},{b:+d})'
        inv_ok = True
        for k in range(1, K + 1):
            lev, a, v, rep = direct_orbit_levels(m, b, k)
            levels[(m, b, k)] = lev
            orbit[(m, b, k)] = (a, v, rep)
            if k <= 16:
                # class invariance of the classification across three reps
                lev_p, a_p, _, _ = direct_orbit_levels(m, b, k, shift=+1)
                lev_n, a_n, _, _ = direct_orbit_levels(m, b, k, shift=-1)
                if not (np.array_equal(lev, lev_p) and np.array_equal(lev, lev_n)
                        and np.array_equal(a, a_p) and np.array_equal(a, a_n)):
                    inv_ok = False
        check(f'{tag}: first-dip level and a_k invariant across reps c, c+2^k, '
              f'c-2^k (negative), all residues, k <= {min(K,16)}', inv_ok)
        # N(k), g(j) from the direct arrays
        N = [int((levels[(m, b, k)] == 0).sum()) for k in range(1, K + 1)]
        g = [0] + [int((levels[(m, b, j)] == j).sum()) for j in range(1, K + 1)]
        rec = N3_RECORDED if m == 3 else N5_RECORDED
        check(f'{tag}: direct N(k) == recorded table, k <= {K}',
              tuple(N) == rec[:K], f'{N} vs {rec[:K]}')
        # P2 with g from modulus 2^j and N from modulus 2^k (separate arrays)
        p2 = all(sum(g[j] << (k - j) for j in range(1, k + 1)) + N[k - 1] == (1 << k)
                 for k in range(1, K + 1))
        check(f'{tag}: P2 identity with g(j) at modulus 2^j and N(k) at 2^k', p2)
        # per-k consistency: residues of level j at horizon k number g(j) 2^(k-j)
        cons = all(int((levels[(m, b, k)] == j).sum()) == (g[j] << (k - j))
                   for k in range(1, K + 1) for j in range(1, k + 1))
        check(f'{tag}: level-j residue counts at horizon k equal g(j) 2^(k-j)', cons)
        # P3 staircase
        fd = {j for j in range(1, K + 1) if g[j] > 0}
        check(f'{tag}: first-dip levels == staircase, k <= {K}: {sorted(fd)}',
              fd == staircase_set(m, K), f'{sorted(fd)} vs {sorted(staircase_set(m, K))}')
        # P1 set-level: author's alive sets vs direct classification, ALL k
        alive_auth, g_auth, _ = author_expand(m, b, K, 0)
        set_ok = all(set(alive_auth[k].keys()) == set(np.nonzero(levels[(m, b, k)] == 0)[0].tolist())
                     for k in range(1, K + 1))
        check(f'{tag}: author alive_k SET == direct never-dipped set, every k <= {K}', set_ok)
        check(f'{tag}: author g == direct g', list(g_auth[:K + 1]) == g)
        # the author's T^j(c) values vs direct orbit values (positive rep)
        val_ok = True
        for k in range(1, K + 1):
            a_arr, v_arr, rep_arr = orbit[(m, b, k)]
            for c, (val, ak) in alive_auth[k].items():
                if c == 0:
                    continue
                if val != int(v_arr[c]) or ak != int(a_arr[c]):
                    val_ok = False
        check(f'{tag}: author (T^k(c), a_k) on alive classes == direct orbit', val_ok)
        levels[(m, b, 'N')] = N
        levels[(m, b, 'g')] = g

    print('== C. Minimal automaton sizes (own routes)')
    for (m, b), K in HORIZON.items():
        tag = f'({m},{b:+d})'
        alive = alive_by_depth(m, b, K)
        sizes_ref = [minimal_size_global_refinement(alive, k) for k in range(1, K + 1)]
        kres = min(K, 14)
        sizes_res = [minimal_size_residuals(alive, k) for k in range(1, kres + 1)]
        check(f'{tag}: global-refinement sizes == residual-set sizes, k <= {kres}',
              sizes_ref[:kres] == sizes_res, f'{sizes_ref[:kres]} vs {sizes_res}')
        if m == 3:
            check(f'{tag}: own minimal sizes == statement sequence, k <= {K}',
                  tuple(sizes_ref) == ND3_MIN[:K], f'{sizes_ref}')
        alive_auth, _, _ = author_expand(m, b, K, 0)
        check(f'{tag}: author minimal_sizes == own sizes, k <= {K}',
              author_minimal_sizes(alive_auth, K) == sizes_ref)
        print(f'      {tag} sizes: {sizes_ref}')
        levels[(m, b, 'sizes')] = sizes_ref

    print('== D. DP routes (backward memo, brute-force words) and N3(40)')
    for m, K in ((3, 22), (5, 12)):
        Nb, gb = dp_backward(m, K)
        Nw = brute_force_words(m, min(K, 24))
        rec = N3_RECORDED if m == 3 else N5_RECORDED
        check(f'm={m}: backward DP N(k) == recorded, k <= {K}', tuple(Nb[1:K + 1]) == rec[:K])
        check(f'm={m}: brute-force parity words N(k) == recorded, k <= {K}', tuple(Nw[1:K + 1]) == rec[:K])
        check(f'm={m}: backward DP g(j) == direct g(j), j <= {K}', gb[:K + 1] == levels[(m, 1, 'g')])
    Nb40, gb40 = dp_backward(3, 40)
    check('m=3: backward DP N3(40) == 6,402,835,000', Nb40[40] == 6402835000, f'{Nb40[40]}')
    check('m=3: k=40 identity 2^40 - sum g(j) 2^(40-j) == N3(40)',
          (1 << 40) - sum(gb40[j] << (40 - j) for j in range(1, 41)) == Nb40[40])
    Nb24 = brute_force_words(3, 24)
    check('m=3: brute-force words N(23), N(24) == backward DP', Nb24[23:25] == Nb40[23:25])
    print(f'      N3(23..26) = {Nb40[23:27]}; L21 fraction N3(40)/2^40 = {Nb40[40] / 2**40:.8f}')

    print('== E. Layer 2, b = +1 (direct orbit)')
    for m, K2 in ((3, 18), (5, 12)):
        tag = f'({m},+1)'
        rho_neg = 0
        max_lo = 0
        attainers = []
        strict_greater = []
        total = 0
        for j in range(1, K2 + 1):
            lev = levels[(m, 1, j)]
            a_arr, v_arr, rep_arr = orbit[(m, 1, j)]
            size = 1 << j
            # rho for ALL classes at this level (rep positive; rho is class-invariant)
            rho_all = (np.int64(size) * v_arr - (np.int64(m) ** a_arr) * rep_arr)
            rho_neg += int((rho_all < 0).sum())
            fd = np.nonzero(lev == j)[0]
            total += len(fd)
            for c in fd.tolist():
                a = int(a_arr[c]); rho = int(rho_all[c]); d = size - m ** a
                assert d > 0
                nthr = rho // d + 1
                lo = max(0, ceil_div(nthr - c, size))
                Tjc = (m ** a * c + rho) // size          # T^j(c) for rep c itself
                assert (m ** a * c + rho) % size == 0
                if lo > max_lo:
                    max_lo, attainers = lo, [(j, c)]
                elif lo == max_lo:
                    attainers.append((j, c))
                if Tjc > c:
                    strict_greater.append((j, c, Tjc))
                # lo >= 1 iff T^j(c) >= c
                assert (lo >= 1) == (Tjc >= c), (j, c, lo, Tjc)
        check(f'{tag}: rho_j >= 0 for ALL classes, j <= {K2}', rho_neg == 0, f'{rho_neg} negative')
        check(f'{tag}: per-first-dip-class max lo == 1, j <= {K2}', max_lo == 1, f'max_lo={max_lo}')
        exp = {3: [(1, 0), (2, 1)], 5: [(1, 0), (5, 1), (7, 13), (7, 17)]}[m]
        check(f'{tag}: lo = 1 attainers == {exp}', sorted(attainers) == sorted(exp), f'{attainers}')
        check(f'{tag}: no first-dip class has T^j(c) > c strictly at its first-dip level',
              not strict_greater, f'{strict_greater[:5]}')
        fixed = [(j, c) for (j, c) in attainers if orbit_data(c, j, m, 1)[0] == c]
        check(f'{tag}: every attainer representative is a T^j fixed point', sorted(fixed) == sorted(attainers))
        check(f'{tag}: first-dip classes swept == sum g(j), j <= {K2}',
              total == sum(levels[(m, 1, 'g')][1:K2 + 1]))
    # m = 5 cycle witnesses
    def cyc(n, L, m, b):
        seq = [n]
        for _ in range(L):
            seq.append(T(seq[-1], m, b))
        return seq
    check('5x+1 cycles: 1->3->8->4->2->1', cyc(1, 5, 5, 1) == [1, 3, 8, 4, 2, 1])
    check('5x+1 cycles: 17->43->108->54->27->68->34->17', cyc(17, 7, 5, 1) == [17, 43, 108, 54, 27, 68, 34, 17])
    check('5x+1 cycles: 13->33->83->208->104->52->26->13', cyc(13, 7, 5, 1) == [13, 33, 83, 208, 104, 52, 26, 13])
    # the proof's 80 mod 128 remark
    v, a = orbit_data(80, 7, 5, 1); d = 128 - 5 ** a; rho = 128 * v - 5 ** a * 80
    nthr = rho // d + 1; lo80 = max(0, ceil_div(nthr - 80, 128))
    check(f'proof remark: 80 mod 128 (m=5) drift-dips at 7 with lo = 2, rho_7 = 624, ray from 208+',
          d > 0 and lo80 == 2 and rho == 624 and nthr == 209 and orbit_data(208, 7, 5, 1)[0] == 208,
          f'a={a} d={d} rho={rho} nthr={nthr} lo={lo80}')

    print('== F. Layer 2, (3,-1) pieces by direct orbit')
    m, b, K2 = 3, -1, 12
    # all-class affine data at every level j <= 12, rho by direct orbit of rep
    bare = interval = 0
    u_zero = 0
    entries_affine = []
    for j in range(1, K2 + 1):
        size = 1 << j
        a_arr, v_arr, rep_arr = orbit[(m, b, j)]
        rho_all = np.int64(size) * v_arr - (np.int64(m) ** a_arr) * rep_arr
        d_all = np.int64(size) - np.int64(m) ** a_arr
        sel = np.nonzero((d_all < 0) & (rho_all < 0))[0]
        bare += len(sel)
        for c in sel.tolist():
            rho = int(rho_all[c]); d = int(d_all[c])
            U = ceil_div(rho, d) - 1
            assert U == -(rho // (-d)) - 1           # author's formula
            if U >= 1:
                interval += 1
            else:
                u_zero += 1
                assert d <= rho < 0
            least = c if c >= 1 else size
            if least <= U:
                entries_affine.append((j, c, U))
    check('(3,-1): bare sign-condition pairs == 1,767, j <= 12', bare == 1767, f'{bare}')
    check('(3,-1): U >= 1 pairs == 1,755, j <= 12', interval == 1755, f'{interval}')
    check('(3,-1): U = 0 pairs == 12 (d <= rho < 0)', u_zero == 12, f'{u_zero}')
    check('(3,-1): affine-route piece entries == 48', len(entries_affine) == 48, f'{len(entries_affine)}')
    # member-side, direct orbit, no affine data, n < 2^12 suffices; run to 2^17
    LIMIT = 1 << 17
    pairs = {}
    uncovered = []
    for n in range(1, LIMIT):
        v = n; a = 0; hit = []; covered = False
        for j in range(1, K2 + 1):
            if v & 1:
                a += 1; v = (m * v + b) // 2
            else:
                v //= 2
            if v < n:
                if (1 << j) > m ** a:
                    covered = True
                else:
                    hit.append((j, n % (1 << j)))
        for p in hit:
            pairs.setdefault(p, []).append(n)
        if hit and not covered:
            uncovered.append(n)
    check('(3,-1): member-side off-ray dip pairs (n < 2^17) == affine entries as sets',
          set(pairs) == {(j, c) for (j, c, _) in entries_affine})
    per_level = {}
    for (j, c, U) in entries_affine:
        per_level[j] = per_level.get(j, 0) + 1
    check('(3,-1): per-level split 3:1,4:1,5:1,6:3,7:3,8:3,9:5,10:5,11:18,12:8',
          per_level == {3: 1, 4: 1, 5: 1, 6: 3, 7: 3, 8: 3, 9: 5, 10: 5, 11: 18, 12: 8}, f'{per_level}')
    check('(3,-1): first (lowest level) entry is (3, 2, U=9), unique at level 3',
          sorted(entries_affine)[0] == (3, 2, 9) and per_level.get(3) == 1)
    check('(3,-1): no off-ray dipping n < 2^17 is uncovered by every drift-dip level <= 12',
          not uncovered, f'{uncovered[:10]}')
    # every positive member in [1, U] of each entry dips at j; members > U do not (sample);
    # and coverage of ALL members in [1, U] (beyond 2^16)
    all_members_ok = True
    beyond = 0
    uncovered_members = []
    max_member = 0
    for (j, c, U) in entries_affine:
        size = 1 << j
        n = c if c >= 1 else size
        while n <= U:
            v, a = orbit_data(n, j, m, b)
            if not v < n:
                all_members_ok = False
            max_member = max(max_member, n)
            if n >= (1 << 16):
                beyond += 1
            # ray-covered at some drift-dip level i <= 12?
            cov = False
            vv = n; aa = 0
            for i in range(1, K2 + 1):
                if vv & 1:
                    aa += 1; vv = (m * vv + b) // 2
                else:
                    vv //= 2
                if vv < n and (1 << i) > m ** aa:
                    cov = True; break
            if not cov:
                uncovered_members.append((j, c, n))
            n += size
        # the next member above U must not dip at level j
        v, a = orbit_data(n, j, m, b)
        if v < n:
            all_members_ok = False
    check('(3,-1): every member in [1, U] of each entry dips at its level; the first member above U does not',
          all_members_ok)
    print(f'      largest piece member = {max_member}; members >= 2^16: {beyond}')
    check(f'(3,-1): ALL members of all 48 entries (incl. {beyond} members >= 2^16) are ray-covered at some drift-dip level <= 12',
          not uncovered_members, f'{uncovered_members[:10]}')
    # no entry in a never-dipped class through its level
    nd_entries = [(j, c) for (j, c, U) in entries_affine if int(levels[(m, b, j)][c]) == 0]
    check('(3,-1): no entry lies in a class never-dipped through its level', not nd_entries, f'{nd_entries}')
    # negative members dip (d<0, rho<0): n<0 => n d > 0 > rho; direct check on a sample
    neg_ok = all(orbit_data(c - t * (1 << j), j, m, b)[0] < c - t * (1 << j)
                 for (j, c, U) in entries_affine for t in range(1, 6))
    check('(3,-1): negative members of entries dip at their level (direct orbit, 5 per entry)', neg_ok)
    # hand witness
    check('(3,-1) witness: 2 -> 1 -> 1 -> 1, a_3 = 2, rho_3 = -10, d = -1, U = 9; 10,18,26 do not dip',
          cyc(2, 3, 3, -1) == [2, 1, 1, 1] and orbit_data(2, 3, 3, -1) == (1, 2)
          and 8 * 1 - 9 * 2 == -10 and all(orbit_data(n, 3, 3, -1)[0] >= n for n in (10, 18, 26)))

    print('== G. Sign comparison (3,+1) vs (3,-1)')
    # negation identity T_{3,-1}(n) = -T_{3,+1}(-n) on a range including negatives
    check('identity T_{3,-1}(n) = -T_{3,+1}(-n), |n| <= 10^5',
          all(T(n, 3, -1) == -T(-n, 3, 1) for n in range(-100000, 100001)))
    for k in (2, 3, 12, 16):
        lp = levels[(3, 1, k)] if (3, 1, k) in levels else direct_orbit_levels(3, 1, k)[0]
        lm = levels[(3, -1, k)] if (3, -1, k) in levels else direct_orbit_levels(3, -1, k)[0]
        neg = (-np.arange(1 << k, dtype=np.int64)) % (1 << k)
        check(f'k={k}: level_-(c) == level_+(-c mod 2^k) for all c', np.array_equal(lm, lp[neg]))
        diff = int((lp != lm).sum())
        if k in (2, 3, 12):
            check(f'k={k}: classification diff count == {{2:2,3:4,12:2048}}[k]', diff == {2: 2, 3: 4, 12: 2048}[k], f'{diff}')
        else:
            print(f'      k={k}: diff count {diff} (not claimed)')
    check('ND_2: alive_2 = {3} under (3,+1) and {1} under (3,-1)',
          set(np.nonzero(levels[(3, 1, 2)] == 0)[0].tolist()) == {3}
          and set(np.nonzero(levels[(3, -1, 2)] == 0)[0].tolist()) == {1})
    check('residue 1: first-dips at 2 under (3,+1); never dips through 12 under (3,-1)',
          int(levels[(3, 1, 2)][1]) == 2 and int(levels[(3, -1, 12)][1]) == 0)
    check('R1: g, N identical between signs, k <= 12',
          levels[(3, 1, 'g')][:13] == levels[(3, -1, 'g')][:13] and levels[(3, 1, 'N')][:12] == levels[(3, -1, 'N')][:12])
    check('R1: minimal sizes identical between signs, k <= 12',
          levels[(3, 1, 'sizes')][:12] == levels[(3, -1, 'sizes')][:12])
    # beyond the horizon (observation only): sizes for (3,-1) to 22
    alive_m = alive_by_depth(3, -1, 22)
    sizes_m22 = [minimal_size_global_refinement(alive_m, k) for k in range(1, 23)]
    print(f'      (3,-1) sizes k<=22 (not claimed): {sizes_m22}; equal to (3,+1): {sizes_m22 == list(ND3_MIN)}')

    print('== H. Proof-text probes')
    # bullet 3 of section 4: "If d < 0 and rho_j >= 0, no member dips at level j" -- negative members
    v, a = orbit_data(3, 2, 3, 1); d = 4 - 3 ** a; rho = 4 * v - 3 ** a * 3
    n = -5
    check('proof s.4 bullet 3 counterexample: (3,+1) class 3 mod 4, d=-5, rho=5, member n=-5 has T^2(-5) = -10 < -5',
          d == -5 and rho == 5 and orbit_data(-5, 2, 3, 1)[0] == -10 and (-5 - 4) % 4 == 3 % 4)
    # section 2 aliveness extension: 2^{j+1} <= 2 m^{a} < m^{a+1} whenever 2^j <= m^a, m >= 3
    check('s.2: alive class always has an alive odd child (2^{j+1} <= 2 m^a < m^{a+1}), j <= 40, m in {3,5}',
          all((1 << (j + 1)) <= 2 * m ** a < m ** (a + 1) for m in (3, 5) for j in range(0, 41) for a in range(0, 60) if (1 << j) <= m ** a))
    # boundary 2^{j-1} = m^a only at (a, j) = (0, 1)
    check('P3 boundary: 2^{j-1} = m^a only at (a,j) = (0,1), m in {3,5}, j <= 60',
          [(m, a, j) for m in (3, 5) for j in range(1, 61) for a in range(0, 40) if (1 << (j - 1)) == m ** a] == [(3, 0, 1), (5, 0, 1)])
    # (3,-1): does lo(c) <= 1 also hold per first-dip class? (statement's b=+1 sentence; informational)
    max_lo_m = 0; att_m = []
    for j in range(1, 13):
        lev = levels[(3, -1, j)]; a_arr, v_arr, rep_arr = orbit[(3, -1, j)]; size = 1 << j
        rho_all = np.int64(size) * v_arr - (np.int64(3) ** a_arr) * rep_arr
        for c in np.nonzero(lev == j)[0].tolist():
            a = int(a_arr[c]); rho = int(rho_all[c]); d = size - 3 ** a
            nthr = rho // d + 1; lo = max(0, ceil_div(nthr - c, size))
            if lo > max_lo_m:
                max_lo_m, att_m = lo, [(j, c)]
            elif lo == max_lo_m:
                att_m.append((j, c))
    print(f'      (3,-1) per-first-dip-class max lo = {max_lo_m}, attainers {att_m[:6]} (not claimed by the statement)')

    print(f'\n{"ALL REVIEWER CHECKS PASS" if not FAILS else "REVIEWER FAILURES: " + str(FAILS)} '
          f'({time.time() - t0:.1f} s)')
    return 0 if not FAILS else 1

if __name__ == '__main__':
    sys.exit(main())
