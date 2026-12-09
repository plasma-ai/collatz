#!/usr/bin/env python3
"""Evidence for L163 (affine filtration growth).

What this checks
----------------
1. [W] Both witness pairs -- u = 5 with x1 = 47535445 (K = 24) and
   x1 = 3042268501 (K = 30), x2 = x1 - 1 -- verified end-to-end from
   raw integers: N1 = 17 * 2^(K-1); K, T, kappa equal across the
   pair; EVERY sigma_1 affine bit (selector + two B1 pullback bits
   per windowed child, 3T bits) evaluated directly on both nodes and
   equal; full D2 computed on both nodes with an all-coordinates
   exactness scan -- exactly ONE aligned coordinate differs, the
   grandchild scale drop at (t = 1, s = 0), values (0, 1).
2. [A] Well-formedness on the witness nodes: the selector bit equals
   the direct K(v) recomputation, the pullback bits equal the
   child's direct B1 bits, and the kappa identity holds for every
   windowed child.
3. [D] The decider at (v = 13, m' = 2) in child form
   (2^(K_v+2) 13 <= 3N + 2^(K_v)) and parent form
   (2^(K_v+5) 5 <= 9N + 3 * 2^(K_v) + 2^(K_v+2), the L163(a)
   substitution) agrees per node and differs across the pair; the
   exact-equality anatomy 3 N1 = 51 * 2^(K-1) and
   2^(K+1) 13 = 3 N1 + 2^(K-1) holds at both scales.
4. [B] (default mode only) Sweep corroboration of the reduction
   step's input (one-generation exactness of sigma_1): every odd
   unit u in [5, x] with T >= 1 for x = 100003, bucketed by sigma_1;
   element-wise one-level agreement inside every bucket (a violation
   would refute the reduction's input claim and exits 1). The
   D2-collision count of the sweep is printed as information, not
   asserted.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: well under 1 s in both modes (--quick: witness pairs only;
default adds the x = 100003 sweep).
"""

from __future__ import annotations

import sys
from collections import defaultdict
from typing import Any

from tools import Checker, evidence_parser

# --------------------------------------------------------------- node calculus
# C-map backward-tree conventions of the claim statement.


def eps(u: Any) -> Any:
    """Compute eps."""
    return 2 if u % 3 == 1 else 1


def big_k(u: Any, n: Any) -> Any:
    """K(u, x) = max{k >= 0 : 2^k u <= N}, from raw integers."""
    k = 0
    while (u << (k + 1)) <= n:
        k += 1
    return k


def window_t(k: Any, e: Any) -> Any:
    """Compute window t."""
    return (k - e) // 2 + 1 if k >= e else 0


def children(u: Any, n: Any, x: Any) -> Any:
    """Windowed children (t, m, v) of the odd unit u."""
    out = []
    t = 0
    while True:
        m = eps(u) + 2 * t
        if (u << m) > n:
            break
        v = ((u << m) - 1) // 3
        if not (v <= x):
            raise AssertionError('check failed: v <= x')
        out.append((t, m, v))
        t += 1
    return out


def b1_direct(v: Any, n: Any, kv: Any) -> Any:
    """The child's own depth-1 bucket bits, computed at its scale."""
    return (3 * (v << kv) <= 2 * n, (v << (kv + 2)) <= 3 * n)


def sigma1(u: Any, n: Any, x: Any) -> Any:
    """Sigma_1 = (u mod 27, T, kappa, A): affine bits per windowed child -- selector + the two B1 pullback bits."""
    k = big_k(u, n)
    e = eps(u)
    t_win = window_t(k, e)
    kappa = k - e - 2 * (t_win - 1)
    bits = []
    for _t, m, _v in children(u, n, x):
        sel = (u << (k + 2)) <= 3 * n + (1 << (k + 2 - m))
        kv = (k - m + 2) if sel else (k - m + 1)
        cut_a = (u << (kv + m + 2)) <= 9 * n + (1 << (kv + 2))
        cut_b = 3 * (u << (kv + m)) <= 6 * n + 3 * (1 << kv)
        bits.append((sel, cut_a, cut_b))
    return (u % 27, t_win, kappa, tuple(bits))


def one_level_tuple(v: Any, n: Any, k_parent: Any) -> Any:
    """The fertile child's one-level tuple of the D2 definition."""
    kv = big_k(v, n)
    ev = eps(v)
    tv = window_t(kv, ev)
    kap = kv - ev - 2 * (tv - 1) if tv >= 1 else None
    return (v % 9, k_parent - kv, tv % 3, kap, b1_direct(v, n, kv), ev)


def d2(u: Any, n: Any, x: Any) -> Any:
    """Two-generation data: per-child sequence; sterile children contribute ('sterile', K-drop); fertile children their one-level tuple plus the grandchild multiset."""
    k = big_k(u, n)
    seq = []
    for _t, _m, v in children(u, n, x):
        kv = big_k(v, n)
        if v % 3 == 0:
            seq.append(('sterile', k - kv))
            continue
        grand = []
        for _s, _mp, w in children(v, n, x):
            kw = big_k(w, n)
            ew = eps(w) if w % 3 != 0 else None
            tw = window_t(kw, ew) if ew is not None else None
            kapw = (
                kw - ew - 2 * (tw - 1)
                if ew is not None and tw is not None and tw >= 1
                else None
            )
            grand.append((w % 3, kv - kw, tw % 3 if tw is not None else None, kapw))
        seq.append((one_level_tuple(v, n, k), tuple(sorted(grand, key=repr))))
    return tuple(seq)


# ------------------------------------------------------------------ witnesses


def verify_witness(x1: Any, checker: Checker) -> Any:
    """Full end-to-end verification of one witness pair."""
    u = 5
    x2 = x1 - 1
    n1, n2 = 3 * x1 + 1, 3 * x2 + 1
    k = big_k(u, n1)
    tag = f'[W] K={k}'
    checker.check(
        f'{tag}: N1 = 17 * 2^(K-1) and K even', n1 == 17 << (k - 1) and k % 2 == 0
    )
    checker.check(f'{tag}: scales agree across pair', big_k(u, n2) == k)

    s1, s2 = sigma1(u, n1, x1), sigma1(u, n2, x2)
    checker.check(f'{tag}: (u mod 27, T, kappa) agree', s1[:3] == s2[:3])
    checker.check(
        f'{tag}: all {3 * s1[1]} sigma_1 bits agree',
        s1[3] == s2[3] and len(s1[3]) == s1[1],
    )

    # [A] well-formedness on both nodes
    for n, x in ((n1, x1), (n2, x2)):
        ok_sel = ok_b1 = ok_kap = True
        for _t, m, v in children(u, n, x):
            kv = big_k(v, n)
            sel = (u << (k + 2)) <= 3 * n + (1 << (k + 2 - m))
            ok_sel &= kv == ((k - m + 2) if sel else (k - m + 1))
            cut_a = (u << (kv + m + 2)) <= 9 * n + (1 << (kv + 2))
            cut_b = 3 * (u << (kv + m)) <= 6 * n + 3 * (1 << kv)
            ok_b1 &= b1_direct(v, n, kv) == (cut_b, cut_a)
            if v % 3 != 0:
                tv = window_t(kv, eps(v))
                ok_kap &= kv - eps(v) - 2 * (tv - 1) in (0, 1)
        checker.check(f'{tag}: [A] selector bits = direct K(v) (N={n})', ok_sel)
        checker.check(f'{tag}: [A] pullback bits = direct B1 (N={n})', ok_b1)
        checker.check(f'{tag}: [A] kappa identity on children (N={n})', ok_kap)

    # D2 with the all-coordinates exactness scan
    d_1, d_2 = d2(u, n1, x1), d2(u, n2, x2)
    checker.check(f'{tag}: D2 differs', d_1 != d_2)
    diff_children = [i for i in range(len(d_1)) if d_1[i] != d_2[i]]
    checker.check(f'{tag}: exactly child t=1 differs', diff_children == [1])
    tup1, tup2 = d_1[1], d_2[1]
    checker.check(f'{tag}: one-level tuples of t=1 agree', tup1[0] == tup2[0])
    g1, g2 = list(tup1[1]), list(tup2[1])
    gd = [i for i in range(len(g1)) if g1[i] != g2[i]]
    checker.check(f'{tag}: exactly one grandchild datum differs', len(gd) == 1)
    i = gd[0]
    checker.check(
        f"{tag}: the difference is the scale drop (0 vs 1) at (v=13, m'=2)",
        g1[i][0] == g2[i][0] and (g1[i][1], g2[i][1]) == (0, 1),
    )

    # [D] decider in both forms + exact-equality anatomy
    kv = k - 1
    for n, expect in ((n1, True), (n2, False)):
        child_form = (13 << (kv + 2)) <= 3 * n + (1 << kv)
        parent_form = (5 << (kv + 5)) <= 9 * n + 3 * (1 << kv) + (1 << (kv + 2))
        checker.check(
            f'{tag}: [D] child form = parent form = {expect} (N={n})',
            child_form == parent_form == expect,
        )
    checker.check(f'{tag}: [D] anatomy 3 N1 = 51 * 2^(K-1)', 3 * n1 == 51 << (k - 1))
    checker.check(
        f'{tag}: [D] equality 2^(K+1) 13 = 3 N1 + 2^(K-1)',
        (13 << (k + 1)) == 3 * n1 + (1 << (k - 1)),
    )
    return k


# ---------------------------------------------------------------------- sweep


def one_level_coarser(u: Any, n: Any, x: Any) -> Any:
    """The per-t child sequence one level coarser (the elementwise form of the one-generation-exactness reduction)."""
    k = big_k(u, n)
    seq = []
    for _t, _m, v in children(u, n, x):
        kv = big_k(v, n)
        if v % 3 == 0:
            seq.append(('sterile', k - kv))
        else:
            seq.append(one_level_tuple(v, n, k))
    return tuple(seq)


def sweep(x: Any, checker: Checker) -> None:
    """Bucket every odd unit u in [5, x] with T >= 1 by sigma_1; verify elementwise one-level agreement inside every bucket."""
    n = 3 * x + 1
    buckets = defaultdict(list)
    for u in range(5, x + 1, 2):
        if u % 3 == 0:
            continue
        if (u << eps(u)) > n:
            continue
        buckets[sigma1(u, n, x)].append(u)
    violations = 0
    d2_collisions = 0
    for _sig, us in buckets.items():
        if len(us) < 2:
            continue
        ref = one_level_coarser(us[0], n, x)
        if any(one_level_coarser(u, n, x) != ref for u in us[1:]):
            violations += 1
        d2s = {d2(u, n, x) for u in us}
        if len(d2s) > 1:
            d2_collisions += 1
    checker.check(
        f'[B] x={x}: elementwise one-level agreement on all '
        f'{len(buckets)} sigma_1 buckets',
        violations == 0,
    )
    print(
        f'  [info] x={x}: {d2_collisions} sigma_1 states with D2 '
        'collisions (census information, not asserted)'
    )


# ----------------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L163: sigma_1 is not two-generation determining -- '
        'explicit adjacent-x witness pairs, decider in both forms, '
        'exact-equality anatomy.'
    ).parse_args()
    checker = Checker()

    k1 = verify_witness(47535445, checker)
    k2 = verify_witness(3042268501, checker)
    checker.check('[W] the two pairs sit at K = 24 and K = 30', (k1, k2) == (24, 30))

    if not arguments.quick:
        sweep(100003, checker)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
