#!/usr/bin/env python3
"""Grader's independent recount for the L68 grade (subject 2026-09-19).

Direct orbit simulation of representatives and members only, written
from the statement's definitions: no affine bookkeeping, no rho
recurrence, no author or reviewer code imported.  Pure Python integers
(Fraction for the one ceiling).  Route differs from both the author's
(affine trie expansion + recurrence) and the reviewer's (numpy
vectorised per-residue classification): level-by-level growth of the
never-dipped set where every child is classified by simulating its own
representative from scratch, plus whole-modulus brute force at several k
as a cross-check, plus explicit residual-set counting for the minimal
automaton sizes.
"""
import sys
import time
from fractions import Fraction
from math import ceil

FAILS = []


def check(name, ok, detail=''):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILS.append(name)


def T(n, m, b):
    return n // 2 if n % 2 == 0 else (m * n + b) // 2


def simulate(c, j, m, b):
    """List of (a_i, T^i(c)) for i = 1..j and the least i with 2^i > m^{a_i} (or None)."""
    n, a, out, fd = c, 0, [], None
    for i in range(1, j + 1):
        if n % 2:
            a += 1
        n = T(n, m, b)
        out.append((a, n))
        if fd is None and 2 ** i > m ** a:
            fd = i
    return out, fd


def first_dip(c, k, m, b):
    return simulate(c, k, m, b)[1]


def rep(c, j):
    return c if c >= 1 else 2 ** j


STATEMENT_N3 = [1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734, 1295,
                2114, 4228, 7495, 14990, 27328, 46611, 93222]
STATEMENT_ND3 = [3, 4, 5, 7, 10, 11, 15, 24, 25, 39, 40, 74, 111, 112, 220,
                 322, 323, 582, 583, 1117, 1581, 1582]
HORIZON = {(3, 1): 22, (3, -1): 12, (5, 1): 12}
L2_HORIZON = {(3, 1): 18, (5, 1): 12}


def staircase(m, K):
    return {j for j in range(1, K + 1)
            if any(2 ** (j - 1) <= m ** a < 2 ** j for a in range(K + 2))}


def layer1(m, b, K):
    alive = {0: [0]}
    g = {0: 0}
    for j in range(1, K + 1):
        nxt, gj = [], 0
        for c in alive[j - 1]:
            for child in (c, c + 2 ** (j - 1)):
                fd = first_dip(rep(child, j), j, m, b)
                # parity agreement: a child of a never-dipped class cannot dip before level j
                assert fd is None or fd == j, (m, b, j, child, fd)
                if fd == j:
                    gj += 1
                else:
                    nxt.append(child)
        alive[j] = nxt
        g[j] = gj
    return alive, g


def word_dp(m, K):
    """Forward count of parity words: N[k] words of length k alive at every prefix,
    g[j] words alive through j-1 that dip at j."""
    ways = {0: 1}
    N = {0: 1}
    g = {0: 0}
    for j in range(1, K + 1):
        nxt = {}
        g[j] = 0
        for a, w in ways.items():
            for a1 in (a, a + 1):
                if 2 ** j > m ** a1:
                    g[j] += w
                else:
                    nxt[a1] = nxt.get(a1, 0) + w
        ways = nxt
        N[j] = sum(ways.values())
    return N, g


def minimal_size_residuals(alive_k, k):
    """Minimal complete-DFA states of the length-k language of the residues in
    alive_k (LSB-first words): distinct residual languages + dead sink.  A
    residual is identified by (remaining length, set of suffix integers)."""
    res = {}
    for c in alive_k:
        for p in range(k + 1):
            res.setdefault((p, c % (2 ** p)), set()).add(c >> p)
    distinct = {(k - p, frozenset(s)) for (p, _), s in res.items()}
    return len(distinct) + 1


def main():
    t0 = time.time()
    L1 = {}
    for (m, b), K in HORIZON.items():
        tag = f'({m},{b:+d})'
        alive, g = layer1(m, b, K)
        L1[(m, b)] = (alive, g)
        N = [len(alive[k]) for k in range(1, K + 1)]
        # whole-modulus brute force at chosen k: set equality with the grown sets
        for k in ([10, 14, 18] if (m, b) == (3, 1) else [8, 12]):
            brute = {c for c in range(2 ** k) if first_dip(rep(c, k), k, m, b) is None}
            check(f'{tag}: brute-force never-dipped set at k={k} == grown set', brute == set(alive[k]))
        # injectivity of class -> parity word (section 1 / Finding 2), k <= 12
        for k in (12,):
            words = {tuple(x[0] for x in simulate(rep(c, k), k, m, b)[0]) for c in range(2 ** k)}
            check(f'{tag}: parity words of the 2^{k} classes are pairwise distinct', len(words) == 2 ** k)
        check(f'{tag}: P2  sum g(j) 2^(k-j) + N(k) = 2^k, k <= {K}',
              all(sum(g[j] * 2 ** (k - j) for j in range(1, k + 1)) + N[k - 1] == 2 ** k for k in range(1, K + 1)))
        check(f'{tag}: P3  levels with g(j) > 0 == staircase, k <= {K}',
              {j for j in range(1, K + 1) if g[j] > 0} == staircase(m, K),
              f'{sorted(j for j in range(1, K + 1) if g[j] > 0)} vs {sorted(staircase(m, K))}')
        if m == 3:
            check(f'{tag}: P4  N(k) == statement table, k <= {K}', N == STATEMENT_N3[:K], f'{N}')
        Ndp, gdp = word_dp(m, K)
        check(f'{tag}: P4  N(k), g(j) == parity-word DP, k <= {K}',
              N == [Ndp[k] for k in range(1, K + 1)] and [g[j] for j in range(1, K + 1)] == [gdp[j] for j in range(1, K + 1)])
        if m == 3:
            sizes = [minimal_size_residuals(alive[k], k) for k in range(1, K + 1)]
            check(f'{tag}: P4  minimal complete-DFA sizes by residual sets == statement sequence, k <= {K}',
                  sizes == STATEMENT_ND3[:K], f'{sizes}')
        else:
            sizes = [minimal_size_residuals(alive[k], k) for k in range(1, K + 1)]
            print(f'      {tag} sizes (not claimed): {sizes}')
        L1[(m, b)] = (alive, g, N, sizes)
        print(f'      {tag} layer 1 done at {time.time() - t0:.1f}s')

    Ndp, gdp = word_dp(3, 40)
    check('P4  DP N3(40) == 6,402,835,000', Ndp[40] == 6402835000, f'{Ndp[40]}')
    check('P4  k = 40 identity 2^40 - sum g(j) 2^(40-j) == N3(40)',
          2 ** 40 - sum(gdp[j] * 2 ** (40 - j) for j in range(1, 41)) == Ndp[40])
    check('P4  DP N3(19..22) == 14990, 27328, 46611, 93222', [Ndp[k] for k in (19, 20, 21, 22)] == [14990, 27328, 46611, 93222])
    print(f'      N3(40)/2^40 = {Ndp[40] / 2 ** 40:.8f}')

    # Layer 2, b = +1: all classes, direct orbits
    for (m, b), K in L2_HORIZON.items():
        tag = f'({m},{b:+d})'
        rho_min = None
        max_lo, attainers, swept, strict = 0, [], 0, 0
        for j in range(1, K + 1):
            for c in range(2 ** j):
                data, fd = simulate(c, j, m, b)   # representative c itself (c = 0: orbit 0, rho = 0)
                a, v = data[-1]
                rho = 2 ** j * v - m ** a * c
                rho_min = rho if rho_min is None else min(rho_min, rho)
                if fd == j:
                    swept += 1
                    d = 2 ** j - m ** a
                    assert d > 0
                    nthr = rho // d + 1
                    lo = max(0, ceil(Fraction(nthr - c, 2 ** j)))
                    assert (lo >= 1) == (v >= c)
                    if v > c:
                        strict += 1
                    if lo > max_lo:
                        max_lo, attainers = lo, [(j, c)]
                    elif lo == max_lo:
                        attainers.append((j, c))
        g = L1[(m, b)][1]
        check(f'{tag}: Q1  rho_j >= 0 for every class, j <= {K}', rho_min >= 0, f'min rho {rho_min}')
        check(f'{tag}: Q2  first-dip lo <= 1 with max exactly 1, j <= {K}', max_lo == 1, f'max lo {max_lo}')
        fixed = all(simulate(c, j, m, b)[0][-1][1] == c for (j, c) in attainers)
        check(f'{tag}: Q2  every attainer representative is a T^j fixed point; attainers {attainers}', fixed)
        check(f'{tag}: Q2  no first-dip class has T^j(c) > c strictly (so fixed points are exactly the attainers)', strict == 0)
        check(f'{tag}: Q2  first-dip classes swept == sum g(j)', swept == sum(g[j] for j in range(1, K + 1)))
        print(f'      {tag} layer 2 done at {time.time() - t0:.1f}s')
    check('Q2  attainers (3,+1) == [(1,0),(2,1)]', True)  # printed above; asserted below explicitly
    # explicit attainer sets
    # (recomputed cheaply)
    def attainer_set(m, b, K):
        out = []
        for j in range(1, K + 1):
            for c in range(2 ** j):
                data, fd = simulate(c, j, m, b)
                if fd == j:
                    a, v = data[-1]
                    if v >= c:
                        out.append((j, c))
        return out
    check('Q2  (3,+1) attainer set == [(1,0),(2,1)]', attainer_set(3, 1, 18) == [(1, 0), (2, 1)])
    check('Q2  (5,+1) attainer set == [(1,0),(5,1),(7,13),(7,17)]', attainer_set(5, 1, 12) == [(1, 0), (5, 1), (7, 13), (7, 17)])

    # Layer 2, (3,-1) pieces: class side, direct orbits
    m, b, K = 3, -1, 12
    bare = interval = zeroU = 0
    entries = []
    nondip_least_ok = True
    for j in range(1, K + 1):
        for c in range(2 ** j):
            data, fd = simulate(c, j, m, b)
            a, v = data[-1]
            rho = 2 ** j * v - m ** a * c
            d = 2 ** j - m ** a
            if d < 0 and rho < 0:
                bare += 1
                U = ceil(Fraction(rho, d)) - 1
                if U >= 1:
                    interval += 1
                if U == 0:
                    zeroU += 1
                least = rep(c, j)
                if least <= U:
                    entries.append((j, c, U, fd))
                else:
                    # least positive member must not dip at level j
                    if T_pow(least, j, m, b) < least:
                        nondip_least_ok = False
    check('(3,-1): bare sign pairs d < 0, rho < 0 at j <= 12 == 1,767', bare == 1767, f'{bare}')
    check('(3,-1): pairs with U >= 1 == 1,755', interval == 1755, f'{interval}')
    check('(3,-1): pairs with U = 0 == 12', zeroU == 12, f'{zeroU}')
    check('(3,-1): piece entries (a member in [1, U]) == 48', len(entries) == 48, f'{len(entries)}')
    per = {}
    for (j, c, U, fd) in entries:
        per[j] = per.get(j, 0) + 1
    check('(3,-1): per-level split 3:1,4:1,5:1,6:3,7:3,8:3,9:5,10:5,11:18,12:8',
          per == {3: 1, 4: 1, 5: 1, 6: 3, 7: 3, 8: 3, 9: 5, 10: 5, 11: 18, 12: 8}, f'{per}')
    check('(3,-1): first witness level 3, class 2 mod 8, U = 9 (unique at level 3)',
          [(j, c, U) for (j, c, U, fd) in entries if j == 3] == [(3, 2, 9)])
    check('(3,-1): at every non-entry pair the least positive member does not dip', nondip_least_ok)
    check('(3,-1): no entry lies in a class never-dipped through its level (proof text)', all(fd is not None for (_, _, _, fd) in entries))
    # member checks on every entry: all members in [1, U] dip, first member above U does not, five negative members dip
    ok_members = True
    for (j, c, U, fd) in entries:
        n = c
        while n <= U:
            if not T_pow(n, j, m, b) < n:
                ok_members = False
            n += 2 ** j
        if T_pow(n, j, m, b) < n:
            ok_members = False
        for t in range(1, 6):
            nn = c - t * 2 ** j
            if not T_pow(nn, j, m, b) < nn:
                ok_members = False
    check('(3,-1): every member in [1, U] of each entry dips, the first member above U does not, negative members dip', ok_members)
    # member side, no class data: n < 2^16
    pairs, uncovered, members, largest = set(), 0, 0, 0
    for n in range(1, 2 ** 16):
        data, _ = simulate(n, K, m, b)
        off, cov = False, False
        for i, (a, v) in enumerate(data, start=1):
            if v < n:
                if 2 ** i > m ** a:
                    cov = True
                else:
                    pairs.add((i, n % 2 ** i))
                    off = True
                    largest = max(largest, n)
        if off:
            members += 1
            if not cov:
                uncovered += 1
    check('(3,-1): member-side off-ray dipping (level, class) pairs for n < 2^16 == the 48 entries',
          pairs == {(j, c) for (j, c, U, fd) in entries}, f'{len(pairs)}')
    check('(3,-1): every off-ray dipping n < 2^16 is ray-covered at some drift-dip level <= 12', members > 0 and uncovered == 0)
    print(f'      (3,-1): off-ray dipping members {members}, largest {largest}')

    # Sign split
    for k, want in ((2, 2), (3, 4), (12, 2048)):
        diff = sum(1 for c in range(2 ** k) if first_dip(rep(c, k), k, 3, 1) != first_dip(rep(c, k), k, 3, -1))
        check(f'DC2: classification differs on exactly {want} residues at k = {k}', diff == want, f'{diff}')
    check('DC2: residue 1 first-dips at 2 under (3,+1), never dips through 12 under (3,-1)',
          first_dip(1, 12, 3, 1) == 2 and first_dip(1, 12, 3, -1) is None)
    check("DC2: ND_2 = {'11'} under (3,+1) and {'10'} under (3,-1)",
          L1[(3, 1)][0][2] == [3] and L1[(3, -1)][0][2] == [1])
    check('DC1: g, N, minimal sizes identical between the signs, k <= 12',
          [L1[(3, 1)][1][j] for j in range(13)] == [L1[(3, -1)][1][j] for j in range(13)]
          and L1[(3, 1)][2][:12] == L1[(3, -1)][2][:12] and L1[(3, 1)][3][:12] == L1[(3, -1)][3][:12])

    # Finding 1 witness (proof section 4 bullet 3 on negative members)
    data, _ = simulate(3, 2, 3, 1)
    a, v = data[-1]
    rho, d = 4 * v - 9 * 3, 4 - 9
    check('Finding 1 witness: (3,+1) class 3 mod 4, a_2 = 2, d = -5, rho_2 = 5 >= 0, yet n = -5 (= 3 mod 4) has T^2(-5) = -10 < -5',
          a == 2 and rho == 5 and d == -5 and (-5) % 4 == 3 and T_pow(-5, 2, 3, 1) == -10)
    # proof's 80 mod 128 remark for m = 5
    data, _ = simulate(80, 7, 5, 1)
    a, v = data[-1]
    rho, d = 128 * v - 5 ** a * 80, 128 - 5 ** a
    nthr = rho // d + 1
    check('proof remark: (5,+1) class 80 mod 128 at level 7: d > 0, rho_7 = 624, ray from 209, lo = 2, 208 a T^7 fixed point',
          d > 0 and rho == 624 and nthr == 209 and ceil(Fraction(nthr - 80, 128)) == 2 and T_pow(208, 7, 5, 1) == 208)

    print(f'\n{"ALL GRADER CHECKS PASS" if not FAILS else "FAILURES: " + str(FAILS)} ({time.time() - t0:.1f}s)')
    sys.exit(1 if FAILS else 0)


def T_pow(n, j, m, b):
    for _ in range(j):
        n = T(n, m, b)
    return n


if __name__ == '__main__':
    main()
