#!/usr/bin/env python3
"""Independent refutation-review leg for L20 (D_k exactly regular).

Self-contained: imports nothing from the repository (no ``tools``, no
``evidence/util``). Exact integer arithmetic, deterministic.

Legs
----
A. Thresholds by a different primitive. For every class c mod 2^k the
   prefix data (a_j, rho_j) are read off the ORBIT of the positive
   representative r = c + 2^k as rho_j = 2^j T^j(r) - 3^{a_j} r, not
   from the rho recursion. Dip levels, N_c and
   M_c = max(0, ceil((N_c - c)/2^k)) follow. Checks: every M_c is 0 or
   1 at even k = 2..18 (odd k reported, not asserted).
B. Threshold semantics against the orbit oracle, class by class: the
   first member index m (m >= 0, n = c + m 2^k >= 1) that the oracle
   puts in D_k equals M_c, the member just below it is rejected, and
   members far above it (m = 2^40 + 7, 2^64 + 3) are accepted; dipless
   classes reject m = 0..3 and the far members. Exhaustive oracle check
   of upward closure inside each class for n <= 2^20, k <= 12.
C. A second DFA construction: depth-k prefix states keyed by the value
   read, then per-class (NOT shared) residual-threshold states keyed
   by (c, t, last) with the clamped ceil-halving update
   t' = max(0, ceil((t - b)/2)), accepting iff t = 0 and last = 1.
   Minimised by Hopcroft's splitter algorithm (not Moore refinement).
   Checks: DFA == oracle on all n <= 2^16 (2^18 for k >= 16), every
   class at m in {0, 1, 2, 3, 2^20 + 5}, and non-canonical words
   (trailing zeros) rejected; Hopcroft count equals the asserted table.
D. Myhill-Nerode lower bound with no automaton: for k = 2, 4, 6, 8,
   every word u of length <= P is given the signature
   (u v in L for all words v of length <= S), membership by the orbit
   oracle on canonical words. The number of distinct signatures is a
   lower bound on the minimal complete-DFA size; it must equal the
   asserted count, so the asserted counts are pinned from both sides
   at these k.
E. Falsifiability of legs B-C: a threshold table with one top-bit
   class's M_c moved 0 -> 1 must make the second DFA disagree with
   the oracle on that class's members; a class with M_c = 1 moved to
   0 must fail the leg-B semantics check (every M_c = 1 class has
   c < 2^(k-1), so its m = 0 member is shorter than k letters and is
   decided inside the prefix states: there the DFA language does not
   see M_c, and only leg B can catch the slip); and a threshold one
   period too high (N_c + 2^k) must fail the leg-B semantics check.

Rerun from the repository root:
    uv run --no-sync python \
      wiki/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/review_leg.py
Exit 0 iff all checks pass. Runtime: about 12 s. The output of the
run filed with this report is review_leg_output.txt beside it.
"""

import sys
from itertools import product

TABLE = {2: 5, 4: 7, 6: 10, 8: 25, 10: 38, 12: 75, 14: 118, 16: 352,
         18: 645}

FAILS = []


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}", flush=True)
    if not ok:
        FAILS.append(name)


def T(n):
    return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1


def oracle(n, k):
    """n in D_k: some T^j(n) < n with 1 <= j <= k (n >= 1)."""
    x = n
    for _ in range(k):
        x = T(x)
        if x < n:
            return True
    return False


# ---------------------------------------------------------------- A


def thresholds(k):
    """[(N_c, M_c) or None] for c in 0 .. 2^k - 1, orbit-derived rho."""
    size = 1 << k
    out = [None] * size
    for c in range(size):
        r = c + size
        x, a, best = r, 0, None
        for j in range(1, k + 1):
            if x & 1:
                a += 1
            x = T(x)
            d = (1 << j) - 3 ** a
            assert d != 0
            if d > 0:
                rho = (x << j) - 3 ** a * r
                assert rho >= 0
                N = rho // d + 1
                if best is None or N < best:
                    best = N
        if best is not None:
            M = max(0, -((c - best) // size))  # ceil((N - c)/2^k)
            out[c] = (best, M)
    return out


# ---------------------------------------------------------------- B


def check_semantics(k, th):
    size = 1 << k
    far = ((1 << 40) + 7, (1 << 64) + 3)
    ok = True
    for c in range(size):
        if th[c] is None:
            for m in (0, 1, 2, 3) + far:
                n = c + m * size
                if n >= 1 and oracle(n, k):
                    ok = False
            continue
        N, M = th[c]
        first = None
        for m in range(0, M + 3):
            n = c + m * size
            if n >= 1 and oracle(n, k):
                first = m
                break
        if first != M:
            ok = False
        for m in far:
            if not oracle(c + m * size, k):
                ok = False
    return ok


def check_upward_closure(k, nmax):
    """Inside each class mod 2^k, membership never drops once on."""
    size = 1 << k
    seen_on = [False] * size
    ok = True
    for n in range(1, nmax + 1):
        mem = oracle(n, k)
        c = n % size
        if seen_on[c] and not mem:
            ok = False
        if mem:
            seen_on[c] = True
    return ok


# ---------------------------------------------------------------- C


def build_dfa(k, th):
    """Complete DFA; returns (delta0, delta1, accept, start)."""
    ids = {}
    d0, d1, acc = [], [], []

    def sid(key):
        if key not in ids:
            ids[key] = len(acc)
            d0.append(-1)
            d1.append(-1)
            if key[0] == "p":
                ell, x = key[1], key[2]
                acc.append(ell >= 1 and x >> (ell - 1) == 1
                           and oracle(x, k))
            elif key[0] == "r":
                acc.append(key[2] == 0 and key[3] == 1)
            else:
                acc.append(False)
            stack.append(key)
        return ids[key]

    stack = []
    start = sid(("p", 0, 0))
    while stack:
        key = stack.pop()
        s = ids[key]
        for b in (0, 1):
            if key[0] == "p":
                ell, x = key[1], key[2]
                x2 = x + (b << ell)
                if ell + 1 < k:
                    nxt = ("p", ell + 1, x2)
                elif th[x2] is None:
                    nxt = ("dead",)
                else:
                    nxt = ("r", x2, th[x2][1], b)
            elif key[0] == "r":
                c, t = key[1], key[2]
                nxt = ("r", c, max(0, -((b - t) // 2)), b)
            else:
                nxt = ("dead",)
            n = sid(nxt)
            (d1 if b else d0)[s] = n
    return d0, d1, acc, start


def run(dfa, word):
    d0, d1, acc, s = dfa
    for b in word:
        s = d1[s] if b else d0[s]
    return acc[s]


def lsb(n):
    out = []
    while n:
        out.append(n & 1)
        n >>= 1
    return out


def hopcroft(d0, d1, acc):
    """Number of blocks of the coarsest congruence (all states are
    reachable by construction, so this is the minimal DFA size)."""
    n = len(acc)
    inv = ([[] for _ in range(n)], [[] for _ in range(n)])
    for s in range(n):
        inv[0][d0[s]].append(s)
        inv[1][d1[s]].append(s)
    F = [s for s in range(n) if acc[s]]
    R = [s for s in range(n) if not acc[s]]
    blocks = [set(x) for x in (F, R) if x]
    block_of = [0] * n
    for i, blk in enumerate(blocks):
        for s in blk:
            block_of[s] = i
    work = []
    if len(blocks) == 2:
        small = 0 if len(blocks[0]) <= len(blocks[1]) else 1
        work = [(small, 0), (small, 1)]
    while work:
        A, a = work.pop()
        X = set()
        for s in blocks[A]:
            X.update(inv[a][s])
        touched = {}
        for s in X:
            touched.setdefault(block_of[s], set()).add(s)
        for Y, inter in touched.items():
            if len(inter) == len(blocks[Y]):
                continue
            rest = blocks[Y] - inter
            small, big = (inter, rest) if len(inter) <= len(rest) \
                else (rest, inter)
            blocks[Y] = big
            new = len(blocks)
            blocks.append(small)
            for s in small:
                block_of[s] = new
            work.append((new, 0))
            work.append((new, 1))
    return len(blocks)


def check_dfa(k, th):
    dfa = build_dfa(k, th)
    size = 1 << k
    top = 1 << (18 if k >= 16 else 16)
    ok = all(run(dfa, lsb(n)) == oracle(n, k) for n in range(1, top + 1))
    check(f"k={k}: second DFA == oracle on all n <= {top}", ok)
    ok = True
    for c in range(size):
        for m in (0, 1, 2, 3, (1 << 20) + 5):
            n = c + m * size
            if n >= 1 and run(dfa, lsb(n)) != oracle(n, k):
                ok = False
    check(f"k={k}: second DFA == oracle, every class at "
          f"m in (0, 1, 2, 3, 2^20+5)", ok)
    ok = all(not run(dfa, lsb(n) + [0] * z)
             for n in range(1, 4097) for z in (1, 2))
    check(f"k={k}: non-canonical words (trailing zeros) rejected", ok)
    ok = not run(dfa, [])
    check(f"k={k}: empty word rejected", ok)
    count = hopcroft(*dfa[:3])
    check(f"k={k}: Hopcroft minimal size {count} == asserted "
          f"{TABLE[k]} (second DFA had {len(dfa[2])} states)",
          count == TABLE[k])


# ---------------------------------------------------------------- D


def nerode_lower_bound(k, P, S):
    # a word w is in L iff it is non-empty, its last letter is 1 and
    # its LSB-first value lies in D_k; u v has value
    # val(u) + 2^|u| val(v) and last letter that of v (of u if v is
    # empty)
    cache = {}

    def in_dk(v):
        if v not in cache:
            cache[v] = oracle(v, k)
        return cache[v]

    def val(w):
        return sum(b << i for i, b in enumerate(w))

    suffixes = [(val(w), L, w[-1] if w else None)
                for L in range(S + 1) for w in product((0, 1), repeat=L)]
    sigs = set()
    for L in range(P + 1):
        for u in product((0, 1), repeat=L):
            uval, ulast = val(u), (u[-1] if u else None)
            sig = []
            for sval, slen, slast in suffixes:
                last = ulast if slen == 0 else slast
                sig.append(last == 1 and in_dk(uval + (sval << L)))
            sigs.add(tuple(sig))
    return len(sigs)


def main():
    print("Leg A: thresholds from orbit-derived rho")
    th_all = {}
    for k in range(1, 19):
        th = thresholds(k)
        th_all[k] = th
        ms = sorted({x[1] for x in th if x is not None})
        dipless = sum(1 for x in th if x is None)
        line = (f"k={k}: distinct M_c = {ms}, dipless classes = "
                f"{dipless}/{1 << k}")
        if k % 2 == 0:
            check(line + " (M_c in {0, 1} asserted)", set(ms) <= {0, 1})
        else:
            print(f"  [info] {line} (odd k: not asserted)")

    print("Leg B: threshold semantics vs orbit oracle")
    for k in range(1, 19):
        check(f"k={k}: per class, first oracle member index == M_c; "
              f"far members accepted; dipless classes reject",
              check_semantics(k, th_all[k]))
    for k in range(1, 13):
        check(f"k={k}: upward closure in every class, n <= 2^20",
              check_upward_closure(k, 1 << 20))

    print("Leg C: second DFA construction, Hopcroft minimisation")
    for k in sorted(TABLE):
        check_dfa(k, th_all[k])

    print("Leg D: automaton-free Myhill-Nerode lower bound")
    for k, P, S in ((2, 8, 8), (4, 9, 9), (6, 10, 10), (8, 11, 11)):
        lb = nerode_lower_bound(k, P, S)
        check(f"k={k}: distinct residual signatures (|u| <= {P}, "
              f"|v| <= {S}) = {lb} == asserted {TABLE[k]}",
              lb == TABLE[k])

    print("Leg E: falsifiability of legs B and C")
    k = 10
    size = 1 << k
    th = th_all[k]
    bad = list(th)
    c = next(c for c in range(size >> 1, size)
             if bad[c] is not None and bad[c][1] == 0)
    bad[c] = (bad[c][0], 1)
    dfa = build_dfa(k, bad)
    caught = any(run(dfa, lsb(c + m * size)) != oracle(c + m * size, k)
                 for m in (0, 1, 2))
    check(f"k={k}: mutated M_c 0 -> 1 at class {c} is caught by the "
          f"second DFA's per-class oracle comparison", caught)
    ones = [c for c in range(size) if th[c] is not None and th[c][1] == 1]
    check(f"k={k}: every M_c = 1 class lies below 2^(k-1) "
          f"({len(ones)} classes)", all(c < size >> 1 for c in ones))
    bad = list(th)
    c = ones[-1]
    bad[c] = (bad[c][0], 0)
    check(f"k={k}: mutated M_c 1 -> 0 at class {c} fails the leg-B "
          f"semantics check", not check_semantics(k, bad))
    bad = list(th)
    c = next(c for c in range(1, size) if bad[c] is not None)
    N, M = bad[c]
    bad[c] = (N + size, M + 1)
    check(f"k={k}: off-by-one-period threshold at class {c} fails the "
          f"leg-B semantics check", not check_semantics(k, bad))

    if FAILS:
        print(f"FAILED: {len(FAILS)} check(s)")
        sys.exit(1)
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
