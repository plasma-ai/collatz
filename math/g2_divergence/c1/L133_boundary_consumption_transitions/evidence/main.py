#!/usr/bin/env python3
"""Evidence for L133 (boundary consumption transitions).

What this checks
----------------
1. Pullback identities (a), exhaustively on the census domain: window
   membership; K(v) in {K-m+1, K-m+2} with the affine selector cut
   (*sel) deciding which; the child's two depth-1 phase bits equal to
   their affine pullbacks; the class recursion (v mod 9 from u mod 27
   through v_{t+1} = 4 v_t + 1).
2. One-generation determination (b), constructively: for EVERY node,
   the exact child multiset is reconstructed from sigma_1 = (u mod 27,
   T, kappa, 3 affine bits per slot) ALONE and compared against direct
   computation -- and globally, sigma_1 has ZERO collisions across all
   nodes of all ranges keyed jointly (the cross-range determination).
3. Coarsening ladder (c): the bounded design state (u mod 9, T mod 3,
   one phase bit) collides at every realized state (36/36 at --full,
   with the recorded witness pairs (19,37), (29,47), (23,59) at
   x = 10^6); the state (u mod 27, T, kappa, B_2) leaves exactly the
   10 recorded straggler states of 1251 (--full); the one-level-coarser
   control (u mod 9, T, kappa, B_1) collides much more (257/288 at
   --full): one class level consumed per generation.
4. Depth persistence and anatomy (--full): the full pure-lattice bucket
   at depths b <= 3, 4, 5 leaves the SAME 10 states (identical
   (u mod 27, T, kappa) groups); at b <= 3 exactly one state -- group
   (5, 7, 0) -- carries a third signature, separating at b >= 4; the
   recorded witness pairs (103 @ 10^6 vs 211 @ 2 10^6 + 1; 275 cross-
   range; 70313 vs 70367 with a sterile-child drop difference) all
   collide; and across every collision the class coordinates agree
   exactly (zero class diffs).

The census signature is the statement's: unit children carry
(v mod 9, drop, T mod 3, kappa, B_1, eps), sterile children
(v mod 9, drop). Exact integer arithmetic; exhaustive enumeration of
every odd unit 5 <= u <= x with T >= 1; deterministic.

Runtime: ~0.1 s (--quick: x in {10^4 + 1, 10^4 + 1235}, ~5,800
nodes, structural checks), ~10 s (full: the census domain x in
{10^6, 10^6 + 1234, 2 10^6 + 1}, 1,167,024 nodes, exact recorded
counts).
"""

import sys
from collections import defaultdict

from tools import Checker, evidence_parser

STRAGGLER_GROUPS = [
    (1, 1, 0), (1, 3, 1), (1, 4, 0), (2, 2, 1), (5, 3, 0),
    (5, 3, 1), (5, 7, 0), (8, 4, 1), (19, 1, 0), (22, 7, 0),
]
T1_WITNESSES = [(19, 37), (29, 47), (23, 59)]  # at x = 10^6
P2_WITNESSES = [  # ((u, x), (u', x')) same T5 state, different multiset
    ((103, 10**6), (211, 2 * 10**6 + 1)),
    ((275, 10**6), (275, 10**6 + 1234)),
    ((70313, 10**6), (70367, 10**6)),
]

# ------------------------------------------------------------ machinery


def eps_of(r3):
    """eps from a residue mod 3 (unit)."""
    return 2 if r3 % 3 == 1 else 1


def scale(w, n_cap):
    """K(w) = max{k >= 0 : 2^k w <= N}."""
    k = 0
    while (w << (k + 1)) <= n_cap:
        k += 1
    return k


def window(kk, e):
    """(T, kappa) from (K, eps); kappa = -1 marks the empty window."""
    if kk < e:
        return 0, -1
    t_len = (kk - e) // 2 + 1
    return t_len, kk - e - 2 * (t_len - 1)


def b1_bits(w, kw, n_cap):
    """The two depth-1 phase-cut bits of odd w."""
    return ((w << (kw + 2)) <= 3 * n_cap, 3 * (w << kw) <= 2 * n_cap)


def lattice_bits(w, kw, n_cap, depth):
    """Pure-lattice cut bits, both signs, depths 1..depth (B_depth)."""
    bits = []
    for b in range(1, depth + 1):
        p3 = 3**b
        f = p3.bit_length() - 1  # floor(b log2 3)
        bits.append(p3 * (w << kw) <= (n_cap << f))
        bits.append((w << (kw + f + 1)) <= p3 * n_cap)
    return tuple(bits)


def direct_children(u, e, t_len, kk, n_cap):
    """The transition's child multiset, computed directly per child."""
    out = []
    for t in range(t_len):
        m = e + 2 * t
        v = ((u << m) - 1) // 3
        kv = scale(v, n_cap)
        cls = v % 9
        if cls % 3 == 0:
            out.append((cls, kk - kv))
        else:
            ev = eps_of(cls)
            tv, kapv = window(kv, ev)
            out.append((cls, kk - kv, tv % 3, kapv, b1_bits(v, kv, n_cap),
                        ev))
    return tuple(sorted(out, key=repr))


def sigma1(u, e, t_len, kk, n_cap):
    """(u mod 27, T, kappa, A): the 3 affine bits per window slot."""
    bits = []
    for t in range(t_len):
        m = e + 2 * t
        sel = (u << (kk + 2)) <= 3 * n_cap + (1 << (kk + 2 - m))
        kv = kk - m + 1 + sel
        bits.append((sel,
                     (u << (kv + m + 2)) <= 9 * n_cap + (1 << (kv + 2)),
                     3 * (u << (kv + m)) <= 6 * n_cap + 3 * (1 << kv)))
    _, kap = window(kk, e)
    return (u % 27, t_len, kap, tuple(bits))


def reconstruct(sig):
    """Child multiset from sigma_1 ALONE (the theorem, constructively)."""
    u27, t_len, kap, bits = sig
    e = eps_of(u27)
    kk = e + 2 * (t_len - 1) + kap
    v9 = (((1 << e) * u27 - 1) % 27) // 3
    out = []
    for t in range(t_len):
        m = e + 2 * t
        sel, cut1, cut2 = bits[t]
        kv = kk - m + 1 + sel
        if v9 % 3 == 0:
            out.append((v9, kk - kv))
        else:
            ev = eps_of(v9)
            tv, kapv = window(kv, ev)
            out.append((v9, kk - kv, tv % 3, kapv, (cut1, cut2), ev))
        v9 = (4 * v9 + 1) % 9
    return tuple(sorted(out, key=repr))


def collisions(table):
    return {k: v for k, v in table.items() if len(v) > 1}


# ---------------------------------------------------------------- checks

arguments = evidence_parser(
    "Verify L133: the affine pullback identities, the one-generation "
    "determination by sigma_1 (per-node reconstruction and zero global "
    "collisions), and the coarsening-ladder census with its straggler "
    "anatomy."
).parse_args()

if arguments.quick:
    XS = (10**4 + 1, 10**4 + 1235)
    PROBE_DEPTHS = ()
else:
    XS = (10**6, 10**6 + 1234, 2 * 10**6 + 1)
    PROBE_DEPTHS = (3, 4, 5)
checker = Checker()

t1 = defaultdict(dict)  # state -> {child multiset: first witness (u, x)}
t5 = defaultdict(dict)
t6 = defaultdict(dict)
sig_map = defaultdict(dict)
probes = {b: defaultdict(dict) for b in PROBE_DEPTHS}
total = 0
ok_pull = ok_recon = True
for x in XS:
    N = 3 * x + 1
    for u in range(5, x + 1, 2):
        if u % 3 == 0:
            continue
        e = eps_of(u)
        K = scale(u, N)
        T, kap = window(K, e)
        if T < 1:
            continue
        total += 1
        cm = direct_children(u, e, T, K, N)
        sig = sigma1(u, e, T, K, N)
        # 1. pullback identities (a), per child.
        for t in range(T):
            m = e + 2 * t
            v = ((u << m) - 1) // 3
            kv = scale(v, N)
            sel = (u << (K + 2)) <= 3 * N + (1 << (K + 2 - m))
            ok_pull = ok_pull and (v <= x) == ((u << m) <= N)
            ok_pull = ok_pull and kv == K - m + 1 + sel
            ok_pull = ok_pull and b1_bits(v, kv, N) == (
                (u << (kv + m + 2)) <= 9 * N + (1 << (kv + 2)),
                3 * (u << (kv + m)) <= 6 * N + 3 * (1 << kv))
        # 2. determination (b): reconstruction from sigma_1 alone.
        ok_recon = ok_recon and reconstruct(sig) == cm
        sig_map[sig].setdefault(cm, (u, x))
        # 3-4. ladder states.
        phi = (u << (K + 2)) <= 3 * N
        t1[(u % 9, T % 3, phi)].setdefault(cm, (u, x))
        t5[(u % 27, T, kap, lattice_bits(u, K, N, 2))].setdefault(cm, (u, x))
        t6[(u % 9, T, kap, b1_bits(u, K, N))].setdefault(cm, (u, x))
        for b in PROBE_DEPTHS:
            probes[b][(u % 27, T, kap,
                       lattice_bits(u, K, N, b))].setdefault(cm, (u, x))

checker.check("(a) pullback identities hold at every child", ok_pull)
checker.check("(b) child multiset reconstructed from sigma_1 alone, "
              "every node", ok_recon)
checker.check("(b) zero sigma_1 collisions across ranges",
              not collisions(sig_map))

c1, c5, c6 = collisions(t1), collisions(t5), collisions(t6)
checker.check("(c) bounded design state fails at every realized state",
              len(c1) == len(t1))
checker.check("(c) T5 stragglers exist and are rare",
              0 < len(c5) < len(t5) // 50)
checker.check("(c) one class level consumed: T6 collides far more than T5",
              len(c6) > 10 * len(c5))


def class_profile(ms):
    return tuple(sorted(c[0] for c in ms))


checker.check(
    "(c) anatomy: zero class-coordinate diffs across collisions",
    all(len({class_profile(ms) for ms in v}) == 1 for v in c5.values()),
)

if not arguments.quick:
    checker.check("(c) census domain has 1,167,024 nodes", total == 1167024)
    checker.check("(c) design state: exactly 36/36 collide",
                  (len(c1), len(t1)) == (36, 36))
    checker.check("(c) T5: exactly 10 straggler states of 1251",
                  (len(c5), len(t5)) == (10, 1251))
    checker.check(
        "(c) T5 straggler groups are the 10 recorded ones",
        sorted({k[:3] for k in c5}) == STRAGGLER_GROUPS,
    )
    checker.check("(c) control T6: 257/288 collide",
                  (len(c6), len(t6)) == (257, 288))
    x6 = 10**6
    n6 = 3 * x6 + 1

    def t1_key(u):
        e = eps_of(u)
        K = scale(u, n6)
        T, _ = window(K, e)
        return (u % 9, T % 3, (u << (K + 2)) <= 3 * n6), direct_children(
            u, e, T, K, n6)

    ok_wit = True
    for ua, ub in T1_WITNESSES:
        (ka, ma), (kb, mb) = t1_key(ua), t1_key(ub)
        ok_wit = ok_wit and ka == kb and ma != mb
    checker.check("(c) recorded design-state witness pairs collide at "
                  "x = 10^6", ok_wit)

    def t5_entry(u, x):
        n_cap = 3 * x + 1
        e = eps_of(u)
        K = scale(u, n_cap)
        T, kap = window(K, e)
        return (u % 27, T, kap, lattice_bits(u, K, n_cap, 2)), \
            direct_children(u, e, T, K, n_cap)

    ok_wit = True
    for pair_a, pair_b in P2_WITNESSES:
        (ka, ma), (kb, mb) = t5_entry(*pair_a), t5_entry(*pair_b)
        ok_wit = ok_wit and ka == kb and ma != mb
    checker.check("(c) recorded straggler witness pairs collide", ok_wit)
    # the 70313/70367 pair differs in a sterile child's scale drop
    _, m_a = t5_entry(*P2_WITNESSES[2][0])
    _, m_b = t5_entry(*P2_WITNESSES[2][1])
    ster = ({c for c in m_a if len(c) == 2}, {c for c in m_b if len(c) == 2})
    checker.check("(c) the 70313/70367 difference is a sterile drop",
                  ster[0] != ster[1])
    for b in PROBE_DEPTHS:
        cb = collisions(probes[b])
        checker.check(
            f"(c) depth b<={b}: same 10 straggler states, same groups",
            len(cb) == 10 and sorted({k[:3] for k in cb}) == STRAGGLER_GROUPS,
        )
        triples = {k[:3] for k, v in cb.items() if len(v) > 2}
        checker.check(
            f"(c) depth b<={b}: signature nuance "
            + ("(third signature at (5,7,0))" if b == 3 else "(none)"),
            triples == ({(5, 7, 0)} if b == 3 else set()),
        )

sys.exit(checker.finish())
