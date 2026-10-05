#!/usr/bin/env python3
"""Independent reviewer legs for L20 (D_k exactly regular), frozen on 2026-09-18.

Written from the statement and _proof.md only. Nothing here imports the
author's evidence except leg E, which loads the author's DFA solely to
prove language equivalence with the reviewer's own machine.

Legs
----
A. Own orbit oracle; own class words (Terras checked directly by two
   representatives per class); own affine (a, rho) recursion; own N_c and
   M_c; M_c also found by brute-force scanning m = 0, 1, 2, ... with the
   oracle, and the two must agree.  Census: every even k <= 18 has
   M_c in {0, 1} for every class with a dip level (and both values occur).
B. Exactness of the per-class collapse: formula vs oracle, exhaustive
   n <= 2^20 for every even k <= 18, every class at a fixed set of high
   parts m (up to 2^16 + 1), and 20000 LCG pseudo-random n < 2^64 per k.
   Plus the threshold-form and affine identities re-derived on n <= 2^13.
C. Reviewer's DFA: depth-k trie, then a *value-tracking* tail
   (saturated high part, saturated position, last letter) -- not the
   author's relation comparator.  Validated against the oracle on the
   same ranges as B.
D. Minimal complete-DFA size by Hopcroft's algorithm on the reviewer's
   DFA; by the reviewer's own Moore implementation; by Brzozowski's
   double reversal for k <= 10; and by a direct Myhill-Nerode residual
   census that builds no automaton at all (canonical eventually-periodic
   residual sets, minimal power-of-two period).
E. Language equivalence of the reviewer's DFA and the author's DFA by a
   breadth-first product walk over reachable state pairs (an exact
   proof of equality of the two recognized languages, for all words).

Exit 0 iff every check passes.
"""

import sys
import time
from collections import deque

EVEN_KS = (2, 4, 6, 8, 10, 12, 14, 16, 18)
CLAIMED = {2: 5, 4: 7, 6: 10, 8: 25, 10: 38, 12: 75, 14: 118, 16: 352,
           18: 645}

FAILS = []


def check(name, ok, detail=''):
    tag = 'ok' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail and not ok else ''))
    sys.stdout.flush()
    if not ok:
        FAILS.append(name)
    return ok


# ---------------------------------------------------------------- leg A

def T(n):
    """Shortcut map on positive integers."""
    return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1


def in_dk(n, k):
    """n in D_k: some 1 <= j <= k with T^j(n) < n."""
    x = n
    for _ in range(k):
        x = T(x)
        if x < n:
            return True
    return False


def sigma(n, cap):
    x = n
    for j in range(1, cap + 1):
        x = T(x)
        if x < n:
            return j
    return None


def parity_word(n, k):
    w = []
    x = n
    for _ in range(k):
        w.append(x & 1)
        x = T(x)
    return tuple(w)


def class_data(k):
    """Per class c mod 2^k: (word, has_dip, N_c or None, M_c or None).

    Word taken from representative c + 2^k and cross-checked against
    representative c + 3 * 2^k (a direct test of Terras for this class).
    N_c = min over dip levels j of floor(rho_j / d_j) + 1 with
    d_j = 2^j - 3^{a_j} > 0.
    """
    size = 1 << k
    out = []
    terras_ok = True
    for c in range(size):
        w = parity_word(c + size, k)
        if parity_word(c + 3 * size, k) != w:
            terras_ok = False
        a = 0
        rho = 0
        best = None
        for i, v in enumerate(w):
            if v:
                rho = 3 * rho + (1 << i)
                a += 1
            j = i + 1
            d = (1 << j) - 3 ** a
            assert d != 0
            if d > 0:
                n_min = rho // d + 1
                if best is None or n_min < best:
                    best = n_min
        if best is None:
            out.append((w, False, None, None))
        else:
            diff = best - c
            M = 0 if diff <= 0 else -((-diff) // size)   # ceil(diff / 2^k)
            out.append((w, True, best, M))
    return out, terras_ok


def scan_threshold(c, k, mmax=12):
    """Least m >= 0 with c + m 2^k >= 1 in D_k by the oracle, or None."""
    size = 1 << k
    for m in range(mmax + 1):
        n = c + m * size
        if n >= 1 and in_dk(n, k):
            return m
    return None


def leg_a():
    print('Leg A: thresholds and the M_c census')
    data = {}
    for k in EVEN_KS:
        t0 = time.time()
        rows, terras_ok = class_data(k)
        data[k] = rows
        check(f'k={k}: Terras -- two representatives per class share the word',
              terras_ok)
        # formula vs brute-force scan, and no-dip classes have no member
        # among m <= 12
        ok = True
        bad = None
        for c, (w, dip, N, M) in enumerate(rows):
            s = scan_threshold(c, k)
            if dip:
                if s != M:
                    ok = False
                    bad = (c, M, s)
                    break
            else:
                if s is not None:
                    ok = False
                    bad = (c, None, s)
                    break
        check(f'k={k}: M_c by formula == least member by oracle scan '
              f'(every class; no-dip classes have no member m <= 12)',
              ok, str(bad))
        Ms = sorted({M for (_, dip, _, M) in rows if dip})
        check(f'k={k}: M_c census over dip classes is exactly {{0, 1}}',
              Ms == [0, 1], str(Ms))
        ndip = sum(1 for r in rows if r[1])
        nzero = sum(1 for r in rows if r[1] and r[3] == 0)
        print(f'        classes={1 << k} dip={ndip} M=0:{nzero} '
              f'M=1:{ndip - nzero} dead={(1 << k) - ndip} '
              f'({time.time() - t0:.1f}s)')
    return data


# ---------------------------------------------------------------- leg B

def formula_member(n, k, rows):
    c = n & ((1 << k) - 1)
    w, dip, N, M = rows[c]
    return dip and n >= N


def lcg_stream(seed, count, bits=64):
    x = seed
    for _ in range(count):
        x = (6364136223846793005 * x + 1442695040888963407) & ((1 << 64) - 1)
        yield (x >> (64 - bits)) | 1 if bits < 64 else x | 1


HIGH_PARTS = (0, 1, 2, 3, 4, 5, 7, 8, 15, 16, 31, 32, 63, 64, 127, 255,
              256, 1000, 1023, 1024, 4095, 65535, 65536, 65537)


def leg_b(data):
    print('Leg B: exactness of the collapse (formula vs oracle)')
    # affine identity and threshold form, re-derived
    ok_aff = True
    ok_thr = True
    for n in range(1, (1 << 13) + 1):
        a = 0
        rho = 0
        x = n
        for i in range(13):
            v = x & 1
            if v:
                rho = 3 * rho + (1 << i)
                a += 1
            x = T(x)
            j = i + 1
            if (3 ** a) * n + rho != x << j:
                ok_aff = False
            d = (1 << j) - 3 ** a
            if (x < n) != (n * d > rho):
                ok_thr = False
            if d > 0 and (x < n) != (n >= rho // d + 1):
                ok_thr = False
            if d < 0 and x < n:
                ok_thr = False
    check('affine identity T^j(n) 2^j = 3^a n + rho, n <= 2^13, j <= 13',
          ok_aff)
    check('threshold form: T^j(n) < n <=> n d > rho <=> (d > 0 and '
          'n >= floor(rho/d)+1), n <= 2^13, j <= 13', ok_thr)
    check('sigma(1) undefined within 10^4 steps; 1 in no D_k (k <= 200)',
          sigma(1, 10000) is None and not any(in_dk(1, k)
                                              for k in range(1, 201)))
    for k in EVEN_KS:
        rows = data[k]
        t0 = time.time()
        lim = 1 << 20
        ok = all(formula_member(n, k, rows) == in_dk(n, k)
                 for n in range(1, lim + 1))
        check(f'k={k}: formula == oracle, exhaustive n <= 2^20', ok)
        size = 1 << k
        ok = True
        for c in range(size):
            for m in HIGH_PARTS:
                n = c + m * size
                if n >= 1 and formula_member(n, k, rows) != in_dk(n, k):
                    ok = False
        check(f'k={k}: formula == oracle, every class at high parts '
              f'{HIGH_PARTS[:6]}...{HIGH_PARTS[-3:]}', ok)
        ok = all(formula_member(n, k, rows) == in_dk(n, k)
                 for n in lcg_stream(k * 7919 + 1, 20000))
        check(f'k={k}: formula == oracle, 20000 LCG pseudo-random n < 2^64',
              ok)
        print(f'        ({time.time() - t0:.1f}s)')


# ---------------------------------------------------------------- leg C

def build_my_dfa(k, rows):
    """Reviewer's DFA: trie, then a value-tracking tail.

    Tail state (M, mval, pos, last): mval = min(high part read so far,
    cap), pos = min(high letters read, P) with cap = max M_c and
    P = cap.bit_length(); once pos >= P every 1 letter saturates mval.
    Accept iff last == 1 and mval >= M.  Dead state for no-dip classes.
    Returns (delta0, delta1, accept, start) as lists.
    """
    cap = max(M for (_, dip, _, M) in rows if dip)
    P = cap.bit_length()
    ids = {}
    d0 = []
    d1 = []
    acc = []

    def sid(key):
        if key in ids:
            return ids[key]
        s = len(acc)
        ids[key] = s
        d0.append(-1)
        d1.append(-1)
        if key[0] == 'trie':
            _, i, c = key
            # word of length i with value c, canonical iff bit i-1 set
            acc.append(i >= 1 and (c >> (i - 1)) & 1 == 1 and in_dk(c, k))
        elif key[0] == 'tail':
            _, M, mval, pos, last = key
            acc.append(last == 1 and mval >= M)
        else:
            acc.append(False)
        return s

    start = sid(('trie', 0, 0))
    queue = deque([('trie', 0, 0)])
    while queue:
        key = queue.popleft()
        s = ids[key]
        for b in (0, 1):
            if key[0] == 'trie':
                _, i, c = key
                c2 = c | (b << i)
                if i + 1 < k:
                    nxt = ('trie', i + 1, c2)
                else:
                    w, dip, N, M = rows[c2]
                    nxt = ('tail', M, 0, 0, b) if dip else ('dead',)
            elif key[0] == 'tail':
                _, M, mval, pos, last = key
                if b:
                    mval2 = cap if pos >= P else min(mval + (1 << pos), cap)
                else:
                    mval2 = mval
                nxt = ('tail', M, mval2, min(pos + 1, P), b)
            else:
                nxt = ('dead',)
            new = nxt not in ids
            t = sid(nxt)
            if b:
                d1[s] = t
            else:
                d0[s] = t
            if new:
                queue.append(nxt)
    return d0, d1, acc, start


def bits_lsb(n):
    out = []
    while n:
        out.append(n & 1)
        n >>= 1
    return out


def run(dfa, word):
    d0, d1, acc, s = dfa
    for b in word:
        s = d1[s] if b else d0[s]
    return acc[s]


def leg_c(data):
    print('Leg C: reviewer DFA vs oracle')
    dfas = {}
    for k in EVEN_KS:
        rows = data[k]
        t0 = time.time()
        dfa = build_my_dfa(k, rows)
        dfas[k] = dfa
        d0, d1, acc, start = dfa
        check(f'k={k}: reviewer DFA is complete ({len(acc)} states, '
              f'every transition defined)',
              all(t >= 0 for t in d0) and all(t >= 0 for t in d1))
        lim = 1 << 20
        ok = all(run(dfa, bits_lsb(n)) == in_dk(n, k)
                 for n in range(1, lim + 1))
        check(f'k={k}: reviewer DFA == oracle, exhaustive n <= 2^20', ok)
        size = 1 << k
        ok = True
        for c in range(size):
            for m in HIGH_PARTS:
                n = c + m * size
                if n >= 1 and run(dfa, bits_lsb(n)) != in_dk(n, k):
                    ok = False
        check(f'k={k}: reviewer DFA == oracle, every class at the high-part '
              f'set', ok)
        ok = all(run(dfa, bits_lsb(n)) == in_dk(n, k)
                 for n in lcg_stream(k * 104729 + 3, 20000))
        check(f'k={k}: reviewer DFA == oracle, 20000 LCG pseudo-random '
              f'n < 2^64', ok)
        # non-canonical words are rejected: every n <= 2^12 with 1..3
        # trailing zeros appended, and the empty word
        ok = not acc[start]
        for n in range(1, (1 << 12) + 1):
            w = bits_lsb(n)
            for z in (1, 2, 3):
                if run(dfa, w + [0] * z):
                    ok = False
        check(f'k={k}: reviewer DFA rejects the empty word and every '
              f'non-canonical word (n <= 2^12, 1-3 trailing zeros)', ok)
        print(f'        ({time.time() - t0:.1f}s)')
    return dfas


# ---------------------------------------------------------------- leg D

def hopcroft(d0, d1, acc):
    """Number of blocks of the coarsest congruence (Hopcroft splitting)."""
    n = len(acc)
    # inverse transitions
    inv = [[[], []] for _ in range(n)]
    for s in range(n):
        inv[d0[s]][0].append(s)
        inv[d1[s]][1].append(s)
    block_of = [0] * n
    blocks = [[], []]
    for s in range(n):
        b = 1 if acc[s] else 0
        block_of[s] = b
        blocks[b].append(s)
    blocks = [b for b in blocks if b]
    for i, b in enumerate(blocks):
        for s in b:
            block_of[s] = i
    work = deque(range(len(blocks)))
    inwork = [True] * len(blocks)
    while work:
        si = work.popleft()
        inwork[si] = False
        splitter = list(blocks[si])
        for letter in (0, 1):
            pre = set()
            for t in splitter:
                pre.update(inv[t][letter])
            touched = {}
            for s in pre:
                touched.setdefault(block_of[s], []).append(s)
            for bi, hit in touched.items():
                if len(hit) == len(blocks[bi]):
                    continue
                hitset = set(hit)
                rest = [s for s in blocks[bi] if s not in hitset]
                # keep the larger part in bi, the smaller becomes new
                if len(hit) <= len(rest):
                    small, large = hit, rest
                else:
                    small, large = rest, hit
                blocks[bi] = large
                ni = len(blocks)
                blocks.append(small)
                inwork.append(False)
                for s in small:
                    block_of[s] = ni
                if inwork[bi]:
                    work.append(ni)
                    inwork[ni] = True
                else:
                    if len(small) <= len(large):
                        work.append(ni)
                        inwork[ni] = True
                    else:
                        work.append(bi)
                        inwork[bi] = True
    return len(blocks)


def moore(d0, d1, acc):
    """Reviewer's own Moore refinement (independent implementation)."""
    n = len(acc)
    cls = [int(a) for a in acc]
    count = len(set(cls))
    while True:
        keys = {}
        new = [0] * n
        for s in range(n):
            key = (cls[s], cls[d0[s]], cls[d1[s]])
            new[s] = keys.setdefault(key, len(keys))
        if len(keys) == count:
            return count
        cls = new
        count = len(keys)


def determinize_reverse(d0, d1, acc, start, initial_set=None):
    """Subset construction on the reverse of (d0, d1, acc, start).

    Reverse NFA: initial states = acc states (or initial_set), transitions
    reversed, accepting = {start}.  Returns a DFA (dict form).
    """
    n = len(acc)
    inv = [[[], []] for _ in range(n)]
    for s in range(n):
        inv[d0[s]][0].append(s)
        inv[d1[s]][1].append(s)
    init = frozenset(initial_set if initial_set is not None
                     else [s for s in range(n) if acc[s]])
    ids = {init: 0}
    trans = [[None, None]]
    accs = [start in init]
    queue = deque([init])
    while queue:
        S = queue.popleft()
        i = ids[S]
        for letter in (0, 1):
            nxt = set()
            for s in S:
                nxt.update(inv[s][letter])
            nxt = frozenset(nxt)
            if nxt not in ids:
                ids[nxt] = len(trans)
                trans.append([None, None])
                accs.append(start in nxt)
                queue.append(nxt)
            trans[i][letter] = ids[nxt]
    d0r = [t[0] for t in trans]
    d1r = [t[1] for t in trans]
    return d0r, d1r, accs, 0


def brzozowski(d0, d1, acc, start):
    r1 = determinize_reverse(d0, d1, acc, start)
    r2 = determinize_reverse(*r1)
    return len(r2[2])


def canonical_residual(accept0, P, thresholds):
    """Canonical form of R = ({0} if accept0) u U_{c'} {v = c' mod P, v >= t}.

    thresholds[c'] is the least element of R n Z>=1 in residue c' mod P
    (None if that residue is empty).  Halve the period while the set is
    a union of rays mod P/2; the minimal power-of-two period and its
    least-element vector are canonical for the set.
    """
    th = list(thresholds)
    while P > 1:
        h = P >> 1
        ok = True
        for c in range(h):
            x, y = th[c], th[c + h]
            if x is None and y is None:
                continue
            if x is None or y is None or abs(x - y) != h:
                ok = False
                break
        if not ok:
            break
        th = [None if th[c] is None else min(th[c], th[c + h])
              for c in range(h)]
        P = h
    return (accept0, P, tuple(th))


def residual_census(k, rows):
    """Number of distinct residual languages of L_k, built directly.

    Trie words w (|w| = i < k, value c_w): residual as a subset of Z>=0
    under u -> val(u): {v >= 1 : c_w + 2^i v in D_k} plus {0} iff w is
    canonical and c_w in D_k.  By the collapse, residue c' mod 2^{k-i}
    of v contributes the ray {v = c' mod 2^{k-i}, v >= c' + 2^{k-i} m0}
    with m0 = max(M_c, 1 if c' == 0 else 0), c = c_w + 2^i c'.
    Tail words (|w| = k + i', class c, high part m_w): {v >= 1 :
    m_w + 2^{i'} v >= M_c}, plus {0} iff last letter 1 and m_w >= M_c.
    """
    size = 1 << k
    seen = set()
    for i in range(k):
        P = size >> i
        for cw in range(1 << i):
            th = []
            for cp in range(P):
                c = cw | (cp << i)
                w, dip, N, M = rows[c]
                if not dip:
                    th.append(None)
                else:
                    m0 = max(M, 1 if cp == 0 else 0)
                    th.append(cp + P * m0)
            canonical_w = i >= 1 and (cw >> (i - 1)) & 1 == 1
            accept0 = canonical_w and rows[cw][1] and rows[cw][3] == 0
            seen.add(canonical_residual(accept0, P, th))
    cap = max(M for (_, dip, _, M) in rows if dip)
    Lc = cap.bit_length() + 1
    tail = set()
    for c in range(size):
        w, dip, N, M = rows[c]
        if not dip:
            tail.add((False, 1, (None,)))
            continue
        for ip in range(Lc + 1):
            for mw in range(1 << ip):
                last = (mw >> (ip - 1)) & 1 if ip >= 1 else (c >> (k - 1)) & 1
                accept0 = last == 1 and mw >= M
                diff = M - mw
                t = 1 if diff <= 0 else max(1, -((-diff) // (1 << ip)))
                tail.add((accept0, 1, (t,)))
    return len(seen | tail), len(seen), len(tail), len(seen & tail)


def leg_d(data, dfas):
    print('Leg D: minimal complete-DFA sizes by independent routes')
    results = {}
    for k in EVEN_KS:
        rows = data[k]
        d0, d1, acc, start = dfas[k]
        t0 = time.time()
        h = hopcroft(d0, d1, acc)
        m = moore(d0, d1, acc)
        census, ntrie, ntail, overlap = residual_census(k, rows)
        results[k] = (h, m, census)
        check(f'k={k}: Hopcroft on reviewer DFA == {CLAIMED[k]}',
              h == CLAIMED[k], str(h))
        check(f'k={k}: reviewer Moore on reviewer DFA == {CLAIMED[k]}',
              m == CLAIMED[k], str(m))
        check(f'k={k}: direct residual census (no automaton) == '
              f'{CLAIMED[k]}', census == CLAIMED[k],
              f'{census} (trie {ntrie}, tail {ntail}, overlap {overlap})')
        if k <= 10:
            b = brzozowski(d0, d1, acc, start)
            check(f'k={k}: Brzozowski double reversal == {CLAIMED[k]}',
                  b == CLAIMED[k], str(b))
        print(f'        states={len(acc)} hopcroft={h} moore={m} '
              f'census={census} (trie {ntrie} + tail {ntail} - overlap '
              f'{overlap}) ({time.time() - t0:.1f}s)')
    return results


# ---------------------------------------------------------------- leg E

def equivalent(dfa_a, dfa_b):
    """Exact language equivalence by BFS over reachable state pairs."""
    a0, a1, aacc, astart = dfa_a
    b0, b1, bacc, bstart = dfa_b
    seen = {(astart, bstart)}
    queue = deque([(astart, bstart)])
    while queue:
        x, y = queue.popleft()
        if aacc[x] != bacc[y]:
            return False, (x, y)
        for nx, ny in ((a0[x], b0[y]), (a1[x], b1[y])):
            if (nx, ny) not in seen:
                seen.add((nx, ny))
                queue.append((nx, ny))
    return True, len(seen)


def leg_e(dfas, evidence_dir, tools_root):
    print('Leg E: language equivalence with the author DFA (for all words)')
    sys.path.insert(0, tools_root)
    sys.path.insert(0, evidence_dir)
    from util.dk_dfa import build_dfa, moore_minimize  # author's code
    for k in EVEN_KS:
        t0 = time.time()
        t0_, t1_, acc_, start_ = build_dfa(k)
        ok, info = equivalent(dfas[k], (t0_, t1_, acc_, start_))
        check(f'k={k}: reviewer DFA and author DFA recognize the same '
              f'language (product walk over {info if ok else "?"} pairs)',
              ok, str(info))
        # author's minimizer on the reviewer's machine, reviewer's on the author's
        d0, d1, acc, start = dfas[k]
        check(f'k={k}: author moore_minimize on reviewer DFA == {CLAIMED[k]}',
              moore_minimize(d0, d1, acc) == CLAIMED[k])
        check(f'k={k}: reviewer Hopcroft on author DFA == {CLAIMED[k]}',
              hopcroft(t0_, t1_, acc_) == CLAIMED[k])
        print(f'        ({time.time() - t0:.1f}s)')


def main():
    evidence_dir = sys.argv[1]
    tools_root = sys.argv[2]
    t0 = time.time()
    data = leg_a()
    leg_b(data)
    dfas = leg_c(data)
    leg_d(data, dfas)
    leg_e(dfas, evidence_dir, tools_root)
    print(f'total {time.time() - t0:.1f}s')
    if FAILS:
        print(f'FAILURES ({len(FAILS)}): ' + '; '.join(FAILS))
        sys.exit(1)
    print('ALL REVIEWER CHECKS PASS')


if __name__ == '__main__':
    main()
