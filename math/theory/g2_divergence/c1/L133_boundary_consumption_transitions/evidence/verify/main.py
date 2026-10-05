#!/usr/bin/env python3
"""V3 independent attack harness for L133 (boundary consumption).

Independent legs (own code, no imports from the claim's evidence):
1. FORWARD-BUILT census: children found by mapping each odd v <= x to
   its unique odd successor u = (3v+1)/2^m (forward construction; the
   page enumerates children backward from u). Scales via bit_length
   (K = floor(N/w).bit_length()-1), not the page's shift loop.
2. Kappa identity cross-check: T(u) counted forward == the (K,eps)
   formula, for every node.
3. Census recount with own key code: T1 (36/36), T5 (10/1251 +
   groups), T6 pinned-signature (expect 257/288).
4. PROVENANCE: T6 under the OLD sterile convention ((drop, marker)
   per sterile child + sterile count, no class) -- expect 247/288,
   settling the fresh-vs-old T6 delta as pure signature effect.
5. sigma_1 zero-collision check keyed jointly across ranges (own
   implementation of the affine bits).
Exit 0 iff all legs pass.
"""

import sys
from collections import defaultdict

QUICK = "--quick" in sys.argv[1:]
XS = (10**4 + 1, 10**4 + 1235) if QUICK else (10**6, 10**6 + 1234,
                                              2 * 10**6 + 1)
GROUPS = [(1, 1, 0), (1, 3, 1), (1, 4, 0), (2, 2, 1), (5, 3, 0),
          (5, 3, 1), (5, 7, 0), (8, 4, 1), (19, 1, 0), (22, 7, 0)]


def K_of(w, N):
    return (N // w).bit_length() - 1


def eps_of(w):
    return 2 if w % 3 == 1 else 1


def latt(w, kw, N, depth):
    bits = []
    for b in range(1, depth + 1):
        p3 = 3 ** b
        f = p3.bit_length() - 1
        bits.append(p3 * w * (1 << kw) <= N * (1 << f))
        bits.append(w * (1 << (kw + f + 1)) <= p3 * N)
    return tuple(bits)


def child_datum(v, K, N):
    kv = K_of(v, N)
    c9 = v % 9
    if c9 % 3 == 0:
        return (c9, K - kv)
    ev = eps_of(c9)
    b1 = latt(v, kv, N, 1)
    # window of v from (kv, ev)
    if kv < ev:
        return (c9, K - kv, 0, -1, (b1[1], b1[0]), ev)
    tv = (kv - ev) // 2 + 1
    return (c9, K - kv, tv % 3, kv - ev - 2 * (tv - 1), (b1[1], b1[0]), ev)
    # NB bit order: page's b1_bits = (2^(K+2)w<=3N, 3*2^K w<=2N); latt
    # depth1 = (3*2^K w<=2N, 2^(K+2)w<=3N) -- swapped on purpose above
    # so the tuple ORDER matches the page's for witness comparability;
    # order is irrelevant to collision counting as long as consistent.


def old_sterile_datum(v, K, N):
    return (K - K_of(v, N), "st")


fails = []


def check(name, ok):
    print(("[ok] " if ok else "[FAIL] ") + name)
    if not ok:
        fails.append(name)


t1 = defaultdict(set)
t5 = defaultdict(set)
t6_new = defaultdict(set)
t6_old = defaultdict(set)
sig = defaultdict(set)
total = 0
kappa_ok = True

for x in XS:
    N = 3 * x + 1
    kids = defaultdict(list)
    v = 1
    while v <= x:
        s = 3 * v + 1
        m = (s & -s).bit_length() - 1
        kids[s >> m].append(v)
        v += 2
    for u, vs in kids.items():
        if u > x or u < 5 or u % 3 == 0:
            continue
        K = K_of(u, N)
        e = eps_of(u)
        # forward T vs the (K, eps) formula
        T = len(vs)
        T_formula = 0 if K < e else (K - e) // 2 + 1
        kappa_ok = kappa_ok and T == T_formula
        if T < 1:
            continue
        kap = K - e - 2 * (T - 1)
        total += 1
        vs = sorted(vs)
        cm = tuple(sorted((child_datum(v, K, N) for v in vs), key=repr))
        cm_old = tuple(sorted(
            [child_datum(v, K, N) if v % 3 else old_sterile_datum(v, K, N)
             for v in vs], key=repr))
        n_st = sum(1 for v in vs if v % 3 == 0)
        b2 = latt(u, K, N, 2)
        b1 = (b2[1], b2[0])  # page order: (2^(K+2)u<=3N, 3*2^K u<=2N)
        phi = b2[1]
        t1[(u % 9, T % 3, phi)].add(cm)
        t5[(u % 27, T, kap, b2)].add(cm)
        t6_new[(u % 9, T, kap, b1)].add(cm)
        t6_old[(u % 9, T, kap, b1)].add((cm_old, n_st))
        # sigma_1: own affine-bit implementation
        bits = []
        for t in range(T):
            m = e + 2 * t
            sel = u * (1 << (K + 2)) <= 3 * N + (1 << (K + 2 - m))
            kv = K - m + 1 + sel
            bits.append((sel,
                         u * (1 << (kv + m + 2)) <= 9 * N + (1 << (kv + 2)),
                         3 * u * (1 << (kv + m)) <= 6 * N + 3 * (1 << kv)))
        sig[(u % 27, T, kap, tuple(bits))].add(cm)

check("kappa identity: forward T == (K,eps) formula, all nodes", kappa_ok)


def ncoll(d):
    return sum(1 for s in d.values() if len(s) > 1)


if QUICK:  # structural checks only; exact counts are full-domain data
    check("T1: every realized state collides", ncoll(t1) == len(t1))
    check("T5: stragglers exist and are rare",
          0 < ncoll(t5) < len(t5) // 50)
    check("T6 monotone: old-convention collisions <= pinned",
          ncoll(t6_old) <= ncoll(t6_new))
else:
    check("domain: 1,167,024 nodes", total == 1167024)
    check("T1 36/36", (ncoll(t1), len(t1)) == (36, 36))
    check("T5 10/1251", (ncoll(t5), len(t5)) == (10, 1251))
    check("T5 groups match the 10 recorded",
          sorted({k[:3] for k, s in t5.items() if len(s) > 1}) == GROUPS)
    check("T6 pinned signature 257/288",
          (ncoll(t6_new), len(t6_new)) == (257, 288))
    check("T6 OLD sterile convention reproduces 247/288",
          (ncoll(t6_old), len(t6_old)) == (247, 288))
check("sigma_1 zero collisions (joint across ranges)", ncoll(sig) == 0)

print("FAILS:", fails if fails else "none")
sys.exit(1 if fails else 0)
