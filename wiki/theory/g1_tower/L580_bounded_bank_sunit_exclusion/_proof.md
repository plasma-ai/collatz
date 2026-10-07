---
name: theory/g1_tower/L580_bounded_bank_sunit_exclusion/_proof
title: Proof
desc: |
  Proof of L580: the four-term S-unit form of THEOREM U with its
  parity/positivity nondegeneracy, the W-hop bridge identity whose
  expanded sum omits every intermediate mantissa, the two-odd-terms
  census and strict valuation ladder, the ratio recovery of the full
  exponent word, and the L29(i) visit-once step — with the imported
  Evertse theorem quoted and its hypotheses audited.
tags: []
sources: []
created: 2026-07-29T17:35:00Z
updated: 2026-10-07T21:09:22Z
---

# Proof

***

All hops below are consecutive-anchor hops of a positive shortcut-`T` orbit
in the anchor coordinates of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U (cited,
never re-derived; quantifier-free per hop; carried to the anchor stream by
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](D)):
`m'·2^{d'+g} = 3^d·m + (2^g − 1)`, `g = v_2(3^d·m − 1) >= 1`, `d, d' >= 1`,
`m, m'` odd. Divergence is consumed exactly once, at the visit-once step,
through [[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i): on a
divergent positive orbit the values tend to infinity and are pairwise
distinct.

## The imported theorem (quoted; consumed as published)

**Evertse 1984** (Compositio Mathematica 53, 225–244, Theorem 1 and
Corollary 1; the weighted formulation cross-checked against
Evertse–Győry 1988, Compositio Mathematica 66, 329–354): for a number
field `K`, a finite set of places `S` containing the infinite places, and
a fixed number of nonzero terms, the equation

```
x_0 + x_1 + … + x_n = 0
```

has only finitely many projective `S`-unit solutions for which no proper
nonempty subsum vanishes. Fixed coefficients are absorbed into the finite
place set (equivalently, the weighted unit-equation formulation applies
directly). The theorem's lineage is the p-adic Thue–Siegel–Roth–Schmidt
method (Subspace lineage): the finiteness is INEFFECTIVE, and — as
printed — QUALITATIVE: Evertse 1984 (Compositio 53, Theorem 1 /
Corollary 1) bounds neither the solutions nor their number; explicit
solution-count bounds for these equations are later, separate results
and are not consumed here. This proof consumes existence-finiteness
only. (Clause verified against the paper by the five-seam
primary-source pass of record.) This import is the claim's named
conditionality; it is cited, hypothesis-audited below, and never
re-proved.

## Leg (a): the bounded-endpoint hop exclusion

Fix one odd ordered pair `(m, m')` with `m, m' <= M`. THEOREM U is the
vanishing four-term sum

```
m·3^d + 2^g − m'·2^{g+d'} − 1 = 0,        d, d', g >= 1.      (10)
```

**Hypothesis audit.** Field `K = Q`; place set
`S = {∞, 2, 3} ∪ {p : p | m·m'}` — finite; all four terms are nonzero
`S`-units (the fixed odd cofactors `m, m'` are `S`-units by construction
of `S`).

**Every solution of (10) is nondegenerate.** The signed terms are
`A = m·3^d`, `B = 2^g`, `−C = −m'·2^{g+d'}`, `−D = −1`. A vanishing
two-term proper subsum must pair opposite signs, i.e. one of `A = C`,
`A = D`, `B = C`, `B = D`. The first is impossible by parity (`A` odd,
`C` even since `g + d' >= 2`); the second because `d >= 1` makes
`A >= 3`; the third reduces to `1 = m'·2^{d'}` with `d' >= 1`; the fourth
because `g >= 1`. A vanishing three-term proper subsum forces its
complementary nonzero singleton to vanish — impossible. Hence no proper
nonempty subsum vanishes.

**Finiteness.** Evertse's theorem allows only finitely many projective
quadruples `(A : B : −C : −1)`; the constant coordinate `−1` pins the
projective scaling, so only finitely many actual exponent triples
`(d, g, d')` occur for the fixed pair. There are finitely many pairs
`m, m' <= M`, hence finitely many bounded-endpoint hop states altogether.
L29(i) makes the values of a divergent orbit pairwise distinct, so each
source anchor `x_r = 2^d·m − 1` is visited at most once. Thus only
finitely many low–low hops occur on the orbit.

**Consequences.** Past the last low–low hop, no two adjacent anchors both
have mantissa `<= M`: low anchors are isolated, so the `> M` anchors have
lower density `>= 1/2` in all-anchor index. In particular no divergent
orbit has an infinite anchor tail with `m_r <= M` — with no gap
hypothesis — and `limsup_r m_r = ∞` over anchors. ∎

## Leg (b): the bounded-bank bridge exclusion

Consider a `W`-hop chain, `1 <= W <= K`, with depths `d_0, …, d_W`, gaps
`g_0, …, g_{W−1}`, and mantissas `m_0, …, m_W`. Put

```
a_i = d_{i+1} + g_i,      A_i = sum_{j<i} a_j,      D_i = sum_{j=i}^{W−1} d_j,
```

so `A_0 = 0`, `D_W = 0`. Iterating THEOREM U (induction on `W`: the base
is (10); the step multiplies by `3^{d_W}` and applies U to hop `W`) gives
the exact bridge identity

```
m_W·2^{A_W} = m_0·3^{D_0} + sum_{i<W} (2^{g_i} − 1)·2^{A_i}·3^{D_{i+1}}.   (11)
```

Equivalently, the following `2W + 2`-term sum vanishes:

```
m_W·2^{A_W} + sum_{i<W} 2^{A_i}·3^{D_{i+1}}
    − m_0·3^{D_0} − sum_{i<W} 2^{A_i + g_i}·3^{D_{i+1}} = 0.               (12)
```

**The intermediate mantissas do not appear** in (11)/(12) — the argument's
load-bearing feature: for fixed `(m_0, m_W)` all terms are `S`-units for
the finite place set `{∞} ∪ {p : p | 6·m_0·m_W}`, fixed by
`{2, 3, m_0, m_W}` alone, whatever the intermediate anchors did.

**Nondegeneracy of (12).** Exactly two terms are odd: the positive `i = 0`
term `3^{D_1}` (`A_0 = 0`) and the negative initial term `−m_0·3^{D_0}`.
Every other term has a distinct positive 2-adic valuation, in the strict
order

```
g_0 < A_1 < A_1 + g_1 < A_2 < … < A_{W−1} + g_{W−1} < A_W,               (13)
```

because `A_{i+1} = A_i + g_i + d_{i+1} > A_i + g_i` (`d_{i+1} >= 1`). A
vanishing proper subsum containing exactly one odd term is impossible by
parity. One containing neither odd term is impossible because its least
selected 2-adic valuation occurs in exactly one signed term (the ladder
(13) is strict), so the subsum has that valuation and is nonzero. One
containing both odd terms would leave a nonempty complementary vanishing
subsum containing neither — already impossible. Hence (12) is
nondegenerate.

**Finiteness and recovery of the word.** Fix `W <= K` and
`m_0, m_W <= M`. Evertse's theorem gives finitely many projective
term-tuples of (12). Each tuple determines the chain exponents: writing
`P_i = 2^{A_i}·3^{D_{i+1}}` (the positive terms) and
`N_i = 2^{A_i+g_i}·3^{D_{i+1}}` (the negative terms), the ratios

```
N_i/P_i = 2^{g_i},   P_{i+1}/N_i = (2/3)^{d_{i+1}},
(m_0·3^{D_0})/P_0 = m_0·3^{d_0},   (m_W·2^{A_W})/N_{W−1} = m_W·2^{d_W}
```

recover the full exponent word `(d_0, g_0, d_1, …, g_{W−1}, d_W)`. Hence
only finitely many words occur; a fixed word and source mantissa fix the
source anchor `x = 2^{d_0}·m_0 − 1`, which L29(i) lets the orbit visit at
most once. Finitely many choices of `W <= K` and `m_0, m_W <= M` close the
count. If low-bank anchors recur infinitely often, the hop distance
between consecutive returns therefore tends to infinity. ∎

## Sign-site

The `+1` has become the positive Mersenne carry `2^g − 1` in THEOREM U —
exactly what produces the signed `S`-unit terms and the parity-based
nondegeneracy in both legs. This is not a parity-counting argument: on the
free `(d, g)`-word process there are no mantissas and no carry, and
neither leg parses.

## Scope and H2 overlap (run, stated)

No H1 hypothesis is used anywhere; both legs survive deleting the tower
hypothesis entirely, so by the rank-1 door's bar clause 2 they open no
door — they are demand-side fragments (the door's F-2). The cutoffs are
ineffective and depend on `(M, K)`; there is no scale-uniform threshold,
no `m_r → ∞`, and no comparison with the contemporaneous clearance `Q`.
The surviving complement is the unbounded mantissa bank — including sparse
returns to any fixed bounded bank after excursions of unboundedly many
hops, which is [[theory/g1_tower/L427_recycling_funnel/_index|L427]](b)'s open
territory; leg (b) advances it exactly from "named obstruction" to
"return-hop distance tends to infinity".
