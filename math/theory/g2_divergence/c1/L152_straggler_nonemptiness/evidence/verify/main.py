#!/usr/bin/env python3
"""V9 attack harness for L152 (straggler nonemptiness).

Clean-room implementation from the FILED statement (no imports from
the claim's evidence). Four legs:

[1] Threshold multiplicity census: enumerate ALL (m, cut) threshold
    instances for u0 = 5, m <= 601, WITHOUT deduplication; count how
    many instances produce the pivot values 13/10 and 6/5. The filed
    evidence's [B] distinctness checks are tautological after set
    deduplication -- this closes that hole. Expect: exactly one
    instance each (sel m=3, sel m=1). A second instance would let the
    construction window straddle a foreign cut.
[2] Deep-b reconstruction at b = 100 and b = 200 (the earlier verification pushed
    b = 100/500): my own AVOID/window/realization (choosing the
    LARGEST admissible N below the pivot and the SMALLEST above --
    the opposite convention from the filed evidence), then full
    recomputation from raw integers: key equality, exactly branch t0
    differs, expected K-drops, sterile counts.
[3] Section-1 completeness probe (original attack): exhaustively over
    the stratum u0 = 5, K in {9, 10, 11}, every N == 1 (mod 3) with
    5*2^K < N < 5*2^(K+1) i.e. every x with K(5,x) = K: compute the
    full one-generation child-data multiset from raw integers AND the
    side-vector on the claimed threshold set {sel, A, B : m = 1+2t,
    m <= K}. Assert the side-vector DETERMINES the multiset (the
    load-bearing Summary of PROOF sec 1). A hidden decision cut not
    in the claimed set would produce two nodes with equal side-vector
    and different child data.
[4] (run separately) mutation probes on scratch copies of main.py.

Exit 0 iff all legs pass. Exact arithmetic only.
"""

import sys
from fractions import Fraction

U0 = 5
FAILS = []


def check(name, ok):
    print(('[ok] ' if ok else '[FAIL] ') + name)
    if not ok:
        FAILS.append(name)


def eps(u):
    return 2 if u % 3 == 1 else 1


def big_k(u, n):
    k = 0
    while (u << (k + 1)) <= n:
        k += 1
    return k


def f_of(bp):
    p3 = 3 ** bp
    f = 0
    while (1 << (f + 1)) <= p3:
        f += 1
    return f


def bucket(u, n, k, depth):
    bits = []
    for bp in range(1, depth + 1):
        f = f_of(bp)
        p3 = 3 ** bp
        bits.append(p3 * (u << k) <= (n << f))
        bits.append((u << (k + f + 1)) <= p3 * n)
    return tuple(bits)


def children(u, n):
    """All in-window children (t, v_t) of node u at N, raw integers."""
    e, out, t = eps(u), [], 0
    while (u << (e + 2 * t)) <= n:
        out.append((t, ((u << (e + 2 * t)) - 1) // 3))
        t += 1
    return out


def child_tuple(u, t, n, k_parent):
    m = eps(u) + 2 * t
    v = ((u << m) - 1) // 3
    kv = big_k(v, n)
    sterile = v % 3 == 0
    if not sterile:
        ev = eps(v)
        tv = (kv - ev) // 2 + 1 if kv >= ev else 0
        kap = kv - ev - 2 * (tv - 1) if tv >= 1 else None
        tvm = tv % 3
    else:
        ev = kap = tvm = None
    return (v % 9, k_parent - kv, tvm, kap, bucket(v, n, kv, 1), ev, sterile)


def node_data(u, n, depth):
    """(key, child multiset, sterile count) from raw integers."""
    k = big_k(u, n)
    e = eps(u)
    kids = children(u, n)
    t_direct = len(kids)                       # T counted directly
    t_identity = (k - e) // 2 + 1 if k >= e else 0
    assert t_direct == t_identity, (u, n, t_direct, t_identity)
    kap = k - e - 2 * (t_direct - 1)
    key = (u % 27, t_direct, kap, bucket(u, n, k, depth))
    tuples = sorted(child_tuple(u, t, n, k) for t, _ in kids)
    stct = sum(1 for _, v in kids if v % 3 == 0)
    return k, key, tuples, stct


def raw_thresholds(u, m):
    """(name, rational) instances of branch m, NO normalization dedup."""
    base = Fraction((u << m) - 1, u << m)
    out = []
    for name, r in (('sel', Fraction(4, 3) * base),
                    ('A', Fraction(16, 9) * base),
                    ('B', 2 * base)):
        while r < 1:
            r *= 2
        while r >= 2:
            r /= 2
        out.append((name, m, r))
    return out


# ------------------------------------------------------------------ leg 1
def leg1():
    hits_r0, hits_r0p = [], []
    for m in range(1, 602, 2):
        for name, mm, r in raw_thresholds(U0, m):
            if r == Fraction(13, 10):
                hits_r0.append((name, mm))
            if r == Fraction(6, 5):
                hits_r0p.append((name, mm))
    check(f'[1] 13/10 arises from exactly one instance {hits_r0}',
          hits_r0 == [('sel', 3)])
    check(f"[1] 6/5 arises from exactly one instance {hits_r0p}",
          hits_r0p == [('sel', 1)])


# ------------------------------------------------------------------ leg 2
def lattice_rats(depth):
    out = set()
    for bp in range(1, depth + 1):
        f = f_of(bp)
        out.add(Fraction(3 ** bp, 1 << f))
        out.add(Fraction(1 << (f + 1), 3 ** bp))
    return out


def realize_hi_side(k, lo, hi):
    """SMALLEST admissible N in (lo, hi) scaled -- same as evidence."""
    left = Fraction(5 << k) * lo
    n = left.numerator // left.denominator + 1
    while n % 3 != 1 or not (left < n):
        n += 1
    assert Fraction(n) < Fraction(5 << k) * hi
    return n


def realize_lo_side(k, lo, hi):
    """LARGEST admissible N in (lo, hi) scaled -- opposite convention."""
    right = Fraction(5 << k) * hi
    n = -(-right.numerator // right.denominator) - 1   # floor-ish below hi
    while n % 3 != 1 or not (Fraction(n) < right):
        n -= 1
    assert Fraction(5 << k) * lo < n
    return n


def leg2(depth, pivot, t0, drops):
    avoid = lattice_rats(depth) | {r for _, _, r in
                                   sum((raw_thresholds(U0, m)
                                        for m in range(1, 61, 2)), [])}
    avoid.discard(pivot)
    r_lo = max(r for r in avoid if r < pivot)
    r_hi = min(r for r in avoid if r > pivot)
    half = min(pivot - r_lo, r_hi - pivot)
    k = 120
    while Fraction(5 << k) * half <= 6:
        k += 1
    n1 = realize_lo_side(k, r_lo, pivot)     # largest below pivot
    n2 = realize_hi_side(k, pivot, r_hi)     # smallest above pivot
    k1, key1, tup1, st1 = node_data(U0, n1, depth)
    k2, key2, tup2, st2 = node_data(U0, n2, depth)
    tag = f'[2] b={depth} t0={t0}'
    check(f'{tag}: both nodes at chosen K={k}', k1 == k == k2)
    check(f'{tag}: keys agree', key1 == key2)
    # locate differing branches by t (tuples sorted; recompute by t)
    per_t1 = [child_tuple(U0, t, n1, k1) for t, _ in children(U0, n1)]
    per_t2 = [child_tuple(U0, t, n2, k2) for t, _ in children(U0, n2)]
    diff = [t for t in range(len(per_t1)) if per_t1[t] != per_t2[t]]
    check(f'{tag}: exactly branch {t0} differs', diff == [t0])
    got = (per_t1[t0][1], per_t2[t0][1])
    check(f'{tag}: K-drops {got} == {drops}', got == drops)
    check(f'{tag}: sterile counts agree', st1 == st2)
    check(f'{tag}: multisets differ', sorted(per_t1) != sorted(per_t2))


# ------------------------------------------------------------------ leg 3
def leg3(k):
    thr = []
    for m in range(1, k + 1, 2):
        thr.extend(raw_thresholds(U0, m))
    lo, hi = (U0 << k), (U0 << (k + 1))
    seen = {}
    tested = 0
    collisions_checked = 0
    n = lo + 1
    while n < hi:
        if n % 3 == 1:
            kk, key, tuples, stct = node_data(U0, n, 1)
            assert kk == k
            # side-vector: 2^frac >= r  <=>  N >= r * 5 * 2^K, exact
            sides = tuple(n * r.denominator >= r.numerator * (U0 << k)
                          for _, _, r in thr)
            # datum = CHILD data only (PROOF sec 1 Summary scope); the
            # parent key's own bucket bits are lattice cuts, a family
            # the Summary deliberately keeps separate
            datum = (tuple(tuples), stct)
            if sides in seen:
                collisions_checked += 1
                if seen[sides] != datum:
                    check(f'[3] K={k}: HIDDEN CUT at N={n}', False)
                    return
            else:
                seen[sides] = datum
            tested += 1
        n += 1
    check(f'[3] K={k}: side-vector determines child data '
          f'({tested} nodes, {len(seen)} classes, '
          f'{collisions_checked} same-class comparisons)', True)


def main():
    leg1()
    leg2(100, Fraction(13, 10), 1, (2, 1))
    leg2(100, Fraction(6, 5), 0, (0, -1))
    leg2(200, Fraction(13, 10), 1, (2, 1))
    leg2(200, Fraction(6, 5), 0, (0, -1))
    for k in (9, 10, 11):
        leg3(k)
    print('ALL LEGS PASS' if not FAILS else f'{len(FAILS)} FAILURES')
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
