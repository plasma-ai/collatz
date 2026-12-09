#!/usr/bin/env python3
"""Evidence for L15 (congruence-counting class).

What this checks
----------------
1. Backward step structure (_proof.md Lemma 1) against brute-force
   integer preimages of every m below a bound, both signs: 2m is the
   unique even preimage; an odd preimage exists iff m == 2 eps
   (mod 3), is then unique, odd, and equals (2m - eps)/3; multiples
   of 3 have no odd preimage.
2. The level-k residue edge relation (Lemma 2) against actual integer
   children, k <= 4, both signs: every integer odd child lands in one
   of the 3 predicted lifts, and the set of child classes realized by
   integers is exactly those 3 lifts.
3. The anchor fact (Theorem 1 Step 1): 2 is a primitive root mod 3^k,
   k <= 8, by exhaustive orbit sweep.
4. The Step-2 word reduction on true tree data, both signs: over
   every element n of tree_eps(1) up to a bound and every backward
   word of fixed compositions -- small compositions plus, in full
   mode, the k = 2 witness composition (12, 3) itself -- (a)
   endpoints are pairwise distinct across all (source, word) pairs
   of one composition (Lemma 3), (b) every endpoint obeys the size
   bound w <= beta (n + s), sharpened to w <= beta n at eps = +1
   (Lemma 4), and (c) the c-weighted endpoint count N_c(e, o, n) is
   >= the game value W_c(e, o, class(n)) at the k = 2 certificate
   weights (the per-element induction of Theorem 1 Step 2).
5. Level-1 emptiness (Theorem 2): exhaustive search over weight
   vectors c in [0, 3]^3 and compositions e, o <= 6 with beta > 1
   attains max min-ratio exactly 1 -- no level-1 certificate, either
   sign.
6. The certificate table (_proof.md sec. 6): Bellman iteration (30
   rounds, gcd-normalized, unit-indicator seed) at the witness
   compositions reproduces certificates at k = 2 (12, 3), k = 3
   (14, 5), k = 4 (14, 5); each is re-verified term by term
   (W_c >= r c on the support, r > 1, all unit classes positive),
   the certified r is bit-identical for both signs, and the table
   exponent is exactly the denominator-10^4 truncation of
   log r / log beta, certified by the exact integer comparison
   r^q >= beta^p.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.3 s (--quick: reduced ranges, table k = 2 only),
~1.5 s (default = full: m < 200000 brute-force sweep, k <= 4 edge
relation, the full table with the k = 4 Bellman run and the exact
r^10000 truncation comparisons, word reduction to bound 2000).
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd
from typing import Any

from tools import Checker, evidence_parser

# ------------------------------------------------------------- system

MOD_CACHE = {}


def avail(a: Any, eps: Any) -> Any:
    """Odd preimage exists exactly at residues == 2 eps (mod 3)."""
    return a % 3 == (2 * eps) % 3


def even_edge(a: Any, k: Any) -> Any:
    """Compute even edge."""
    return (2 * a) % 3**k


def odd_edges(a: Any, k: Any, eps: Any) -> Any:
    """The 3 lifts b with 3b == 2a - eps (mod 3^k), for available a."""
    if not avail(a, eps):
        return []
    m = 3**k
    c = (2 * a - eps) % m
    if not (c % 3 == 0):
        raise AssertionError('availability must make 2a - eps divisible by 3')
    base = c // 3
    return [(base + j * 3 ** (k - 1)) % m for j in range(3)]


def t_map(n: Any, eps: Any) -> Any:
    """Compute t map."""
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


def preimages(m: Any, eps: Any) -> Any:
    """Positive-integer preimages of m under T_eps."""
    out = [2 * m]
    if (2 * m - eps) % 3 == 0:
        u = (2 * m - eps) // 3
        if u >= 1:
            out.append(u)
    return out


# ---------------------------------------------------- legs 1-3: lemmas


def check_backward_structure(eps: Any, upto: Any) -> Any:
    """Lemma 1 vs brute force; returns True iff every m conforms."""
    for m in range(1, upto):
        if t_map(2 * m, eps) != m:
            return False
        odd_pre = [u for u in preimages(m, eps) if u != 2 * m]
        if m % 3 == (2 * eps) % 3:
            if len(odd_pre) != 1:
                return False
            u = odd_pre[0]
            if u % 2 != 1 or t_map(u, eps) != m or u != (2 * m - eps) // 3:
                return False
        elif odd_pre:
            return False
        if m % 3 == 0 and odd_pre:
            return False
    return True


def check_residue_edges(eps: Any, k: Any, upto: Any) -> Any:
    """Lemma 2 vs integer children; realized lifts exactly as predicted."""
    mod = 3**k
    seen = {}
    for m in range(2, upto):
        a = m % mod
        for u in preimages(m, eps):
            if u == 2 * m:
                if u % mod != even_edge(a, k):
                    return False
            else:
                if u % mod not in odd_edges(a, k, eps):
                    return False
                seen.setdefault(a, set()).add(u % mod)
    return all(kids == set(odd_edges(a, k, eps)) for a, kids in seen.items())


def check_primitive_root(kmax: Any) -> Any:
    """2 generates the unit group of Z/3^k for 1 <= k <= kmax."""
    for k in range(1, kmax + 1):
        mod = 3**k
        units = {a for a in range(mod) if a % 3 != 0}
        powers, g = set(), 1
        for _ in range(len(units)):
            powers.add(g)
            g = (2 * g) % mod
        if powers != units:
            return False
    return True


# --------------------------------------------------- the weighted game


def game_value(k: Any, eps: Any, e_tot: Any, o_tot: Any, c: Any) -> Any:
    """W_c(e_tot, o_tot, a) for all residues a (_proof.md Definition 3)."""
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
                    v += W[(e - 1, o)][even_edge(a, k)]
                if o > 0 and lifts[a]:
                    v += min(W[(e, o - 1)][b] for b in lifts[a])
                cur[a] = v
            W[(e, o)] = cur
    return W[(e_tot, o_tot)]


def bellman_certificate(
    k: Any, eps: Any, e_tot: Any, o_tot: Any, rounds: Any = 30
) -> Any:
    """Bellman iteration on weights; returns (c, r) with W_c(a) >= r c_a re-verified term by term on the support."""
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
    ratios = [Fraction(w[a], c[a]) for a in range(mod) if c[a] > 0]
    if not ratios:
        return c, Fraction(0)
    r = min(ratios)
    if not (
        all(w[a] * r.denominator >= r.numerator * c[a] for a in range(mod) if c[a] > 0)
    ):
        raise AssertionError(
            'check failed: all(w[a] * r.denominator >= r.numerator * c[a] for a in range(mod) if c[a] > 0)'
        )
    return c, r


def gamma_truncation(r: Any, beta: Any, digits: Any = 4) -> Any:
    """Largest p/10^digits with r^q >= beta^p, exact integer test."""
    if r <= 1:
        return Fraction(0)
    q = 10**digits
    lo, hi, rq = 0, q, r**q
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if rq >= beta**mid:
            lo = mid
        else:
            hi = mid - 1
    return Fraction(lo, q)


# --------------------------------- leg 4: word reduction on true trees


def tree_elements(eps: Any, bound: Any) -> Any:
    """tree_eps(1) cap [1, bound], by backward BFS from 1."""
    seen, frontier = {1}, [1]
    while frontier:
        nxt = []
        for m in frontier:
            for u in preimages(m, eps):
                if u <= bound and u not in seen:
                    seen.add(u)
                    nxt.append(u)
        frontier = nxt
    return sorted(seen)


def word_endpoints(n: Any, e: Any, o: Any, eps: Any) -> Any:
    """All endpoints of composition-(e, o) words from n, one entry per word (recursive interleaving enumeration)."""
    if e == 0 and o == 0:
        return [n]
    out = []
    if e > 0:
        out.extend(word_endpoints(2 * n, e - 1, o, eps))
    if o > 0 and n % 3 == (2 * eps) % 3:
        u = (2 * n - eps) // 3
        if not (u >= 1):
            raise AssertionError('check failed: u >= 1')
        out.extend(word_endpoints(u, e, o - 1, eps))
    return out


def check_word_reduction(
    eps: Any, bound: Any, compositions: Any, k: Any, c: Any
) -> Any:
    """Lemma 3 distinctness + Lemma 4 sizes + Step-2 N_c >= W_c on tree_eps(1) data.

    Returns (ok, spans_checked).
    """
    elements = tree_elements(eps, bound)
    mod = 3**k
    total = 0
    for e, o in compositions:
        beta_num, beta_den = 2 ** (e + o), 3**o
        s = o * 3 ** (o - 1) if o else 0
        W = game_value(k, eps, e, o, c)
        all_endpoints = []
        for n in elements:
            ends = word_endpoints(n, e, o, eps)
            all_endpoints.extend(ends)
            # Lemma 4: w * 3^o <= 2^(e+o) (n + s); sharper at eps = +1
            for w in ends:
                if w * beta_den > beta_num * (n + s):
                    return False, total
                if eps == +1 and w * beta_den > beta_num * n:
                    return False, total
            # Step 2 per-element induction: N_c(e, o, n) >= W_c(class)
            n_c = sum(c[w % mod] for w in ends)
            if n_c < W[n % mod]:
                return False, total
            total += 1
        # Lemma 3: endpoints pairwise distinct across (source, word)
        if len(all_endpoints) != len(set(all_endpoints)):
            return False, total
    return True, total


# ------------------------------------- leg 5: level-1 exhaustive sweep


def level1_max_ratio(emax: Any = 6, omax: Any = 6, cmax: Any = 3) -> Any:
    """Max over c in [0, cmax]^3, compositions with beta > 1, of the min ratio W_c(a)/c_a over the support of c."""
    best = Fraction(0)
    grid = [
        (c0, c1, c2)
        for c0 in range(cmax + 1)
        for c1 in range(cmax + 1)
        for c2 in range(cmax + 1)
    ][1:]
    for e in range(emax + 1):
        for o in range(omax + 1):
            if e + o == 0 or 2 ** (e + o) <= 3**o:
                continue
            for eps in (+1, -1):
                for c in grid:
                    w = game_value(1, eps, e, o, list(c))
                    ratios = [Fraction(w[a], c[a]) for a in range(3) if c[a] > 0]
                    best = max(best, min(ratios))
    return best


# --------------------------------------------------------------- main

TABLE = [
    (2, (12, 3), Fraction(283, 1000)),
    (3, (14, 5), Fraction(3881, 10000)),
    (4, (14, 5), Fraction(1093, 2500)),
]


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L15: backward structure, residue edges, the '
        'split-adversary game, and the certificate table.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    # legs 1-2: backward structure and residue edges vs brute force
    upto = 20_000 if quick else 200_000
    for eps in (+1, -1):
        checker.check(
            f'Lemma 1 backward step structure, eps={eps:+d}, m < {upto}',
            check_backward_structure(eps, upto),
        )
    edge_upto = 20_000 if quick else 60_000
    for eps in (+1, -1):
        for k in range(1, 4 if quick else 5):
            checker.check(
                f'Lemma 2 residue edges vs integers, eps={eps:+d}, k={k}',
                check_residue_edges(eps, k, edge_upto),
            )

    # leg 3: the anchor fact
    checker.check('2 is a primitive root mod 3^k, k <= 8', check_primitive_root(8))

    # leg 5: level-1 emptiness (cheap; run before the big table legs)
    checker.check(
        'level-1 exhaustive sweep attains max min-ratio exactly 1',
        level1_max_ratio() == 1,
    )

    # leg 6: the certificate table at the witness compositions
    rows = TABLE[:1] if quick else TABLE
    cert_k2 = {}
    for k, (e, o), gamma in rows:
        beta = Fraction(2 ** (e + o), 3**o)
        results = {}
        for eps in (+1, -1):
            c, r = bellman_certificate(k, eps, e, o)
            results[eps] = (c, r)
            checker.check(
                f'k={k} eps={eps:+d}: certificate at (e,o)=({e},{o}), r > 1', r > 1
            )
            checker.check(
                f'k={k} eps={eps:+d}: all unit classes carry positive weight',
                all(c[a] > 0 for a in range(3**k) if a % 3 != 0),
            )
            if k == 2:
                cert_k2[eps] = c
        r_plus, r_minus = results[+1][1], results[-1][1]
        checker.check(
            f'k={k}: certified r bit-identical for both signs', r_plus == r_minus
        )
        checker.check(
            f'k={k}: table row gamma = {gamma} is the exact 1e-4 '
            f'truncation of log r / log beta',
            gamma_truncation(r_plus, beta) == gamma,
        )
        checker.check(
            f'k={k}: r^q >= beta^p certifies gamma >= {gamma} exactly',
            r_plus**gamma.denominator >= beta**gamma.numerator,
        )

    # leg 4: word reduction on true tree data (needs the k=2 weights);
    # full mode includes the k=2 witness composition (12, 3) itself, so
    # the reduction is exercised at the composition the table row uses
    bound = 300 if quick else 2_000
    compositions = [(3, 1), (4, 2)] if quick else [(3, 1), (4, 2), (5, 3), (12, 3)]
    for eps in (+1, -1):
        ok, spans = check_word_reduction(eps, bound, compositions, 2, cert_k2[eps])
        checker.check(
            f'Lemmas 3-4 + Step-2 reduction on tree_eps(1), eps={eps:+d} '
            f'({spans} element-composition pairs)',
            ok,
        )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
