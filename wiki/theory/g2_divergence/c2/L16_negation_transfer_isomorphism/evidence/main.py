#!/usr/bin/env python3
"""Evidence for L16 (negation transfer isomorphism).

What this checks
----------------
1. Theorem A, exhaustively for k <= 7: N(a) = -a mod 3^k matches
   availability, even edges, odd-edge lift menus, and dead classes
   between the +1 and -1 level systems.
2. The mixed-moduli extension, for (j, k) in {(1,1), (2,1), (3,2),
   (2,3), (4,2)}: N is an isomorphism of the 2^j 3^k systems, the
   mixed odd-edge relation has exactly 3 solutions and matches
   actual integer children, and odd children are odd (parity is
   carried by the 2-part).
3. Corollary B at the entrywise level: the per-target adversarial
   word-count tables satisfy V_minus[(e,o)][a][b] =
   V_plus[(e,o)][-a][-b] exactly, all compositions e <= 6, o <= 4
   (k <= 3; k <= 2 under --quick).
4. Corollary B at the certificate level: Bellman certificates at the
   witness compositions (k = 2 at (12,3), k = 3 at (14,5)) come out
   with bit-identical certified r for both signs, the -1 weight
   vector is exactly the N-relabeling of the +1 one, and the
   transported weights N*c satisfy the full game-value transport
   identity W_minus_{N*c}(e, o, N a) = W_plus_c(e, o, a) at every
   class a.
5. Lemma C: the three T_{-1} cycles ({1}, {5,7,10}, the 11-cycle of
   17) are cycles and pairwise disjoint.
6. The basin census (empirical color for the claim page, plus the
   partition fact the barrier's witness consumes at finite range):
   every n up to the bound resolves under forward T_{-1} iteration
   into exactly one of the three cycles' basins, and each basin
   carries >= 25% of the range (non-vacuously large complement).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.3 s (--quick: census to 10^5, tables k <= 2),
~1.2 s (default = full: census to 10^6, tables k <= 3, certificate
transport at k = 2 and 3).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd
from typing import Any

from tools import Checker, evidence_parser

# ------------------------------------------------------------- system


def avail(a: Any, eps: Any) -> Any:
    """Compute avail."""
    return a % 3 == (2 * eps) % 3


def even_edge(a: Any, mod: Any) -> Any:
    """Compute even edge."""
    return (2 * a) % mod


def odd_edges(a: Any, k: Any, eps: Any) -> Any:
    """The 3 lifts b with 3b == 2a - eps (mod 3^k), for available a."""
    if not avail(a, eps):
        return []
    m = 3**k
    c = (2 * a - eps) % m
    if not (c % 3 == 0):
        raise AssertionError('check failed: c % 3 == 0')
    base = c // 3
    return [(base + j * 3 ** (k - 1)) % m for j in range(3)]


def mixed_odd_edges(a: Any, j: Any, k: Any, eps: Any) -> Any:
    """The 3 solutions b of 3b == 2a - eps (mod 2^j 3^k)."""
    if not avail(a, eps):
        return []
    mod = 2**j * 3**k
    c = (2 * a - eps) % mod
    return [b for b in range(mod) if (3 * b - c) % mod == 0]


def t_map(n: Any, eps: Any) -> Any:
    """Compute t map."""
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


def preimages(m: Any, eps: Any) -> Any:
    """Compute preimages."""
    out = [2 * m]
    if (2 * m - eps) % 3 == 0:
        u = (2 * m - eps) // 3
        if u >= 1:
            out.append(u)
    return out


# ------------------------------------------- legs 1-2: the isomorphism


def check_isomorphism(k: Any) -> Any:
    """Theorem A (i)-(iv), exhaustive over Z/3^k."""
    mod = 3**k
    for a in range(mod):
        na = (-a) % mod
        if avail(a, +1) != avail(na, -1):
            return False
        if (-even_edge(a, mod)) % mod != even_edge(na, mod):
            return False
        plus = sorted((-b) % mod for b in odd_edges(a, k, +1))
        if plus != sorted(odd_edges(na, k, -1)):
            return False
        if (a % 3 == 0) != (na % 3 == 0):
            return False
    return True


def check_mixed(j: Any, k: Any, integer_upto: Any) -> Any:
    """Mixed-moduli isomorphism + integer-children agreement."""
    mod = 2**j * 3**k
    for a in range(mod):
        na = (-a) % mod
        if avail(a, +1) != avail(na, -1):
            return False
        edges_p = mixed_odd_edges(a, j, k, +1)
        if avail(a, +1) and len(edges_p) != 3:
            return False
        plus = sorted((-b) % mod for b in edges_p)
        if plus != sorted(mixed_odd_edges(na, j, k, -1)):
            return False
        if (-even_edge(a, mod)) % mod != even_edge(na, mod):
            return False
    for eps in (+1, -1):
        for m in range(2, integer_upto):
            a = m % mod
            for u in preimages(m, eps):
                if u != 2 * m:
                    if u % mod not in mixed_odd_edges(a, j, k, eps):
                        return False
                    if u % 2 != 1:
                        return False
    return True


# ------------------------------ leg 3: entrywise word-count transport


def word_count_tables(k: Any, eps: Any, emax: Any, omax: Any) -> Any:
    """tables[(e,o)][a][b] = per-target adversarial min word count."""
    mod = 3**k
    lifts = {a: odd_edges(a, k, eps) for a in range(mod)}
    tables = {(0, 0): [[1 if a == b else 0 for b in range(mod)] for a in range(mod)]}
    for d in range(1, emax + omax + 1):
        for e in range(max(0, d - omax), min(d, emax) + 1):
            o = d - e
            cur = [[0] * mod for _ in range(mod)]
            for a in range(mod):
                row = cur[a]
                if e > 0:
                    prev = tables[(e - 1, o)][even_edge(a, mod)]
                    for b in range(mod):
                        row[b] += prev[b]
                if o > 0 and lifts[a]:
                    t = tables[(e, o - 1)]
                    for b in range(mod):
                        row[b] += min(t[b2][b] for b2 in lifts[a])
            tables[(e, o)] = cur
    return tables


def check_table_transport(k: Any, emax: Any = 6, omax: Any = 4) -> Any:
    """V_minus[(e,o)][a][b] == V_plus[(e,o)][-a][-b] exactly."""
    mod = 3**k
    tp = word_count_tables(k, +1, emax, omax)
    tm = word_count_tables(k, -1, emax, omax)
    for key, m_minus in tm.items():
        m_plus = tp[key]
        for a in range(mod):
            for b in range(mod):
                if m_minus[a][b] != m_plus[(-a) % mod][(-b) % mod]:
                    return False
    return True


# --------------------------------- leg 4: certificate-level transport


def game_value(k: Any, eps: Any, e_tot: Any, o_tot: Any, c: Any) -> Any:
    """Compute game value."""
    mod = 3**k
    lifts = {a: odd_edges(a, k, eps) for a in range(mod)}
    W = {(0, 0): list(c)}
    for d in range(1, e_tot + o_tot + 1):
        for e in range(max(0, d - o_tot), min(d, e_tot) + 1):
            o = d - e
            cur = [0] * mod
            for a in range(mod):
                v = 0
                if e > 0:
                    v += W[(e - 1, o)][even_edge(a, mod)]
                if o > 0 and lifts[a]:
                    v += min(W[(e, o - 1)][b] for b in lifts[a])
                cur[a] = v
            W[(e, o)] = cur
    return W[(e_tot, o_tot)]


def bellman_certificate(
    k: Any, eps: Any, e_tot: Any, o_tot: Any, rounds: Any = 30
) -> Any:
    """Compute bellman certificate."""
    mod = 3**k
    c = [0 if a % 3 == 0 else 1 for a in range(mod)]
    for _ in range(rounds):
        w = game_value(k, eps, e_tot, o_tot, c)
        w = [w[a] if a % 3 != 0 else 0 for a in range(mod)]
        g = 0
        for v in w:
            g = gcd(g, v)
        if g == 0:
            return c, Fraction(0)
        c = [v // g for v in w]
    w = game_value(k, eps, e_tot, o_tot, c)
    r = min(Fraction(w[a], c[a]) for a in range(mod) if c[a] > 0)
    return c, r


def check_certificate_transport(k: Any, e: Any, o: Any) -> Any:
    """Identical r both signs; c transports by N; W transports by N.

    Returns (ok_r, ok_c, ok_w).
    """
    mod = 3**k
    c_plus, r_plus = bellman_certificate(k, +1, e, o)
    c_minus, r_minus = bellman_certificate(k, -1, e, o)
    ok_r = r_plus == r_minus and r_plus > 1
    ok_c = all(c_minus[(-a) % mod] == c_plus[a] for a in range(mod))
    nc = [c_plus[(-a) % mod] for a in range(mod)]  # (N*c)_a = c_{-a}
    w_plus = game_value(k, +1, e, o, c_plus)
    w_minus = game_value(k, -1, e, o, nc)
    ok_w = all(w_minus[(-a) % mod] == w_plus[a] for a in range(mod))
    return ok_r, ok_c, ok_w


# ------------------------------------------- legs 5-6: T_{-1} ground truth

CYCLES = ({1}, {5, 7, 10}, {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34})


def check_cycles() -> Any:
    """Each set is a T_{-1} cycle; the three are pairwise disjoint."""
    for cyc in CYCLES:
        for n in cyc:
            if t_map(n, -1) not in cyc:
                return False
        # one orbit: iterating from any element visits the whole set
        seen, m = set(), min(cyc)
        for _ in range(len(cyc)):
            seen.add(m)
            m = t_map(m, -1)
        if seen != cyc:
            return False
    if CYCLES[0] & CYCLES[1] or CYCLES[0] & CYCLES[2] or CYCLES[1] & CYCLES[2]:
        return False
    return True


def basin_census(upto: Any) -> Any:
    """Resolve every n <= upto into a basin; returns (counts, ok)."""
    basin = {}
    for i, cyc in enumerate(CYCLES):
        for n in cyc:
            basin[n] = i
    counts = [0, 0, 0]
    for n in range(1, upto + 1):
        path, m = [], n
        while m not in basin:
            path.append(m)
            m = t_map(m, -1)
            if len(path) > 100_000:
                return counts, False
        b = basin[m]
        for p in path:
            if p <= 4 * upto:
                basin[p] = b
        counts[b] += 1
    return counts, True


# --------------------------------------------------------------- main


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L16: the negation isomorphism, transport of word '
        'counts and certificates, and the T_{-1} ground truth.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    # leg 1: the isomorphism, exhaustive k <= 7
    for k in range(1, 8):
        checker.check(
            f'Theorem A isomorphism, exhaustive at k={k}', check_isomorphism(k)
        )

    # leg 2: mixed moduli
    for j, k in ((1, 1), (2, 1), (3, 2), (2, 3), (4, 2)):
        checker.check(
            f'mixed-moduli isomorphism + integer children, (j,k)=({j},{k})',
            check_mixed(j, k, 10_000 if quick else 30_000),
        )

    # leg 3: entrywise word-count transport
    for k in range(1, 3 if quick else 4):
        checker.check(
            f'entrywise word-count transport, k={k}, comps <= (6,4)',
            check_table_transport(k),
        )

    # leg 4: certificate transport at the witness compositions
    rows = [(2, 12, 3)] if quick else [(2, 12, 3), (3, 14, 5)]
    for k, e, o in rows:
        ok_r, ok_c, ok_w = check_certificate_transport(k, e, o)
        checker.check(f'k={k}: certified r bit-identical both signs', ok_r)
        checker.check(f'k={k}: -1 weights are the N-relabeled +1 weights', ok_c)
        checker.check(
            f'k={k}: full game-value transport identity at (e,o)=({e},{o})', ok_w
        )

    # leg 5: cycles and disjointness
    checker.check('Lemma C: three pairwise disjoint T_{-1} cycles', check_cycles())

    # leg 6: basin census
    upto = 100_000 if quick else 1_000_000
    counts, resolved = basin_census(upto)
    checker.check(f'census: every n <= {upto} resolves into a basin', resolved)
    checker.check(
        'census: each basin carries >= 25% of the range '
        f'(shares {counts[0]}/{counts[1]}/{counts[2]} of {upto})',
        all(4 * c >= upto for c in counts),
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
