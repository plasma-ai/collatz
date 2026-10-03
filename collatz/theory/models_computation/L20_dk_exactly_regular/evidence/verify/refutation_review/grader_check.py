#!/usr/bin/env python3
"""Grader spot-check for L20 as of 2026-09-18 -- own code, no imports from
the subject or the reviewer.

Checks
------
1. Step 1 (threshold form): for n <= 2^12, j <= 12, along n's own
   orbit, T^j(n) 2^j == 3^a n + rho and
   T^j(n) < n  <=>  (2^j > 3^a and n >= rho // (2^j - 3^a) + 1).
2. Step 3 (per-class collapse) at every even k <= 18: for every class
   c mod 2^k, my own affine recursion gives (dip?, N_c, M_c); a direct
   orbit scan over m = 0..5 gives the least member; they agree
   (dead classes have no member m <= 5). Census of M_c over dip
   classes is exactly {0, 1}; the M_c = 1 classes are listed.
3. D_2 = evens u {n = 1 mod 4, n >= 5} for n <= 10^5.
4. Minimal complete-DFA counts by my own machine (trie + boolean
   geq/last tail, valid because M_c <= 1 is established in 2) and my
   own partition refinement; the minimized machine is checked against
   the orbit oracle exhaustively (n <= 2^16) and on 3000 seeded random
   n < 2^64 per k; a pairwise distinguishability certificate is
   computed for every pair of minimized states (backward BFS), which
   proves no smaller complete DFA recognizes the machine's language.
5. k = 2 residual identification: the five states are L_2, B, 0B, A,
   dead, by membership probes.
Exit 0 iff everything passes.
"""

import random
import sys
import time
from collections import deque

TABLE = {2: 5, 4: 7, 6: 10, 8: 25, 10: 38, 12: 75, 14: 118, 16: 352,
         18: 645}
EVEN = sorted(TABLE)
FAILS = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f'  -- {detail}' if detail else ''))
    if not ok:
        FAILS.append(name)


def T(n):
    return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1


def in_dk(n, k):
    x = n
    for _ in range(k):
        x = T(x)
        if x < n:
            return True
    return False


# ---------------------------------------------------------------- 1
def step1_threshold_form(nmax, jmax):
    ok_aff = ok_thr = True
    for n in range(1, nmax + 1):
        x = n
        a = rho = 0
        for i in range(jmax):
            v = x & 1
            if v:
                a += 1
                rho = 3 * rho + (1 << i)
            x = T(x)
            j = i + 1
            if x << j != 3 ** a * n + rho:
                ok_aff = False
            d = (1 << j) - 3 ** a
            assert d != 0
            desc = x < n
            pred = d > 0 and n >= rho // d + 1
            if desc != pred:
                ok_thr = False
    check(f'affine identity T^j(n) 2^j = 3^a n + rho, n <= {nmax}, '
          f'j <= {jmax}', ok_aff)
    check(f'threshold form T^j(n) < n <=> d > 0 and n >= rho//d + 1, '
          f'n <= {nmax}, j <= {jmax}', ok_thr)


# ---------------------------------------------------------------- 2
def class_table(k):
    """(dip, N_c, M_c) per class c mod 2^k from my own recursion, using
    the representative c + 2^k for the k parities."""
    size = 1 << k
    out = []
    for c in range(size):
        x = c + size
        a = rho = 0
        best = None
        for i in range(k):
            if x & 1:
                a += 1
                rho = 3 * rho + (1 << i)
            x = T(x)
            d = (1 << (i + 1)) - 3 ** a
            if d > 0:
                N = rho // d + 1
                if best is None or N < best:
                    best = N
        if best is None:
            out.append((False, None, None))
        else:
            M = max(0, -((c - best) // size))   # ceil((N - c) / 2^k)
            out.append((True, best, M))
    return out


def step3_collapse(k, rows, mmax=5):
    size = 1 << k
    ok = True
    ones = []
    census = set()
    for c in range(size):
        dip, N, M = rows[c]
        least = None
        for m in range(mmax + 1):
            n = c + m * size
            if n >= 1 and in_dk(n, k):
                least = m
                break
        if dip:
            census.add(M)
            if M == 1:
                ones.append((c, N))
            if least != M:
                ok = False
            # every member at m >= M is in D_k, none below (m <= mmax)
            for m in range(mmax + 1):
                n = c + m * size
                if n >= 1 and in_dk(n, k) != (m >= M):
                    ok = False
        elif least is not None:
            ok = False
    check(f'k={k}: M_c by my recursion == least member by orbit scan, '
          f'every class (dead classes: no member m <= {mmax})', ok)
    check(f'k={k}: census of M_c over dip classes == {{0, 1}}',
          census == {0, 1}, f'M_c = 1 classes (c, N_c): {ones}')
    return ones


# ---------------------------------------------------------------- 3
def d2_shape(nmax):
    ok = all(in_dk(n, 2) == (n % 2 == 0 or (n % 4 == 1 and n >= 5))
             for n in range(1, nmax + 1))
    check(f'D_2 = evens u {{n = 1 mod 4, n >= 5}}, n <= {nmax}', ok)


# ---------------------------------------------------------------- 4
def my_dfa(k, rows):
    """Trie states (i, c) for i < k; tail states (geq, last) per the
    boolean law valid for M_c <= 1; one dead state.  Returns
    (d0, d1, acc, start)."""
    ids = {}
    d0, d1, acc = [], [], []

    def sid(key):
        if key in ids:
            return ids[key]
        s = len(acc)
        ids[key] = s
        d0.append(-1)
        d1.append(-1)
        if key[0] == 't':
            _, i, c = key
            acc.append(i >= 1 and (c >> (i - 1)) & 1 == 1 and in_dk(c, k))
        elif key[0] == 'g':
            _, geq, last = key
            acc.append(geq and last == 1)
        else:
            acc.append(False)
        return s

    start = sid(('t', 0, 0))
    q = deque([('t', 0, 0)])
    while q:
        key = q.popleft()
        s = ids[key]
        for b in (0, 1):
            if key[0] == 't':
                _, i, c = key
                c2 = c | (b << i)
                if i + 1 < k:
                    nxt = ('t', i + 1, c2)
                else:
                    dip, N, M = rows[c2]
                    nxt = ('g', M == 0, b) if dip else ('dead',)
            elif key[0] == 'g':
                _, geq, last = key
                nxt = ('g', geq or b == 1, b)
            else:
                nxt = ('dead',)
            new = nxt not in ids
            t = sid(nxt)
            (d1 if b else d0)[s] = t
            if new:
                q.append(nxt)
    return d0, d1, acc, start


def refine(d0, d1, acc):
    """Coarsest right-congruence refinement (Moore style, my own
    signature bookkeeping).  Returns block ids per state."""
    n = len(acc)
    block = [int(a) for a in acc]
    nb = len(set(block))
    while True:
        sig = {}
        nblock = [0] * n
        for s in range(n):
            key = (block[s], block[d0[s]], block[d1[s]])
            nblock[s] = sig.setdefault(key, len(sig))
        if len(sig) == nb:
            return nblock, nb
        block, nb = nblock, len(sig)


def quotient(d0, d1, acc, start, block, nb):
    q0 = [None] * nb
    q1 = [None] * nb
    qacc = [None] * nb
    for s in range(len(acc)):
        b = block[s]
        q0[b] = block[d0[s]]
        q1[b] = block[d1[s]]
        qacc[b] = acc[s]
    return q0, q1, qacc, block[start]


def run(dfa, word):
    d0, d1, acc, s = dfa
    for b in word:
        s = d1[s] if b else d0[s]
    return acc[s]


def bits(n):
    out = []
    while n:
        out.append(n & 1)
        n >>= 1
    return out


def distinguishability_certificate(d0, d1, acc):
    """Backward BFS over unordered state pairs from the pairs split by
    acceptance.  Returns (all pairs reached?, max witness length)."""
    n = len(acc)
    inv0 = [[] for _ in range(n)]
    inv1 = [[] for _ in range(n)]
    for s in range(n):
        inv0[d0[s]].append(s)
        inv1[d1[s]].append(s)
    dist = {}
    q = deque()
    for p in range(n):
        for r in range(p + 1, n):
            if acc[p] != acc[r]:
                dist[(p, r)] = 0
                q.append((p, r))
    while q:
        p, r = q.popleft()
        d = dist[(p, r)]
        for inv in (inv0, inv1):
            for p2 in inv[p]:
                for r2 in inv[r]:
                    if p2 == r2:
                        continue
                    key = (min(p2, r2), max(p2, r2))
                    if key not in dist:
                        dist[key] = d + 1
                        q.append(key)
    total = n * (n - 1) // 2
    return len(dist) == total, (max(dist.values()) if dist else 0), \
        len(dist), total


def step4_counts(k, rows):
    t0 = time.time()
    d0, d1, acc, start = my_dfa(k, rows)
    block, nb = refine(d0, d1, acc)
    check(f'k={k}: my minimized complete DFA has {TABLE[k]} states',
          nb == TABLE[k], f'got {nb} from {len(acc)} raw states')
    q = quotient(d0, d1, acc, start, block, nb)
    lim = 1 << 16
    ok = all(run(q, bits(n)) == in_dk(n, k) for n in range(1, lim + 1))
    check(f'k={k}: minimized machine == orbit oracle, n <= 2^16', ok)
    rng = random.Random(20260918 + k)
    ok = True
    for _ in range(3000):
        n = rng.getrandbits(64) | 1 << rng.randrange(20, 64)
        if run(q, bits(n)) != in_dk(n, k):
            ok = False
    check(f'k={k}: minimized machine == orbit oracle, 3000 seeded '
          f'random n < 2^64', ok)
    # non-canonical words rejected: n's bits plus 1..3 trailing zeros
    ok = all(not run(q, bits(n) + [0] * z)
             for n in range(1, 1 << 10) for z in (1, 2, 3))
    ok = ok and not run(q, [])
    check(f'k={k}: minimized machine rejects the empty word and '
          f'non-canonical words (n < 2^10, 1-3 trailing zeros)', ok)
    q0, q1, qacc, _ = q
    complete, longest, got, total = distinguishability_certificate(
        q0, q1, qacc)
    check(f'k={k}: every pair of the {nb} minimized states is '
          f'distinguishable (certificate)', complete,
          f'{got}/{total} pairs, longest witness {longest}')
    # dead state present and unique
    dead = [s for s in range(nb) if not qacc[s] and q0[s] == s
            and q1[s] == s]
    check(f'k={k}: exactly one dead state in the minimized machine',
          len(dead) == 1)
    print(f'        ({time.time() - t0:.1f}s)')
    return q


# ---------------------------------------------------------------- 5
def k2_residuals(q):
    q0, q1, qacc, start = q

    def after(word):
        s = start
        for b in word:
            s = q1[s] if b else q0[s]
        return s

    def accepts_from(s, word):
        for b in word:
            s = q1[s] if b else q0[s]
        return qacc[s]

    S = {'eps': after([]), '0': after([0]), '1': after([1]),
         '01': after([0, 1]), '11': after([1, 1])}
    ok = len(set(S.values())) == 5
    # L_2: contains 1001 (9), not 1, not eps
    ok &= accepts_from(S['eps'], [1, 0, 0, 1]) and \
        not accepts_from(S['eps'], [1]) and not qacc[S['eps']]
    # B: contains 1, not eps
    ok &= accepts_from(S['0'], [1]) and not qacc[S['0']]
    # 0B: contains 01, not 1, not eps
    ok &= accepts_from(S['1'], [0, 1]) and not accepts_from(S['1'], [1]) \
        and not qacc[S['1']]
    # A: contains eps and 1
    ok &= qacc[S['01']] and accepts_from(S['01'], [1])
    # dead: nothing up to length 6
    from itertools import product
    ok &= all(not accepts_from(S['11'], list(w))
              for L in range(7) for w in product((0, 1), repeat=L))
    check('k=2: the five residuals are L_2, B, 0B, A, dead '
          '(after eps, 0, 1, 01, 11)', ok)


def main():
    t_all = time.time()
    print('1. Step 1 threshold form')
    step1_threshold_form(1 << 12, 12)
    print('2. Step 3 per-class collapse and M_c census')
    ones_by_k = {}
    tables = {}
    for k in EVEN:
        rows = class_table(k)
        tables[k] = rows
        ones_by_k[k] = step3_collapse(k, rows)
    check('every even k <= 18: the M_c = 1 classes are exactly c = 0 '
          '(N_0 = 1) and c = 1 (N_1 = 2)  [reviewer F6, data]',
          all(v == [(0, 1), (1, 2)] for v in ones_by_k.values()))
    print('3. D_2 shape')
    d2_shape(10 ** 5)
    print('4. Minimal counts, oracle agreement, certificates')
    qs = {}
    for k in EVEN:
        qs[k] = step4_counts(k, tables[k])
    print('5. k = 2 residual identification')
    k2_residuals(qs[2])
    print(f'total {time.time() - t_all:.1f}s')
    if FAILS:
        print(f'FAILURES ({len(FAILS)}):')
        for f in FAILS:
            print('  ' + f)
        sys.exit(1)
    print('ALL GRADER CHECKS PASS')


if __name__ == '__main__':
    main()
