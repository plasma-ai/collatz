---
name: theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion
title: "Source separation for Thue--Morse towers with bounded prefixes"
desc: "Varying finite Pade rows retain a uniform nonzero source value and all prefix denominators, excluding bounded-prefix towers without periodicity of the directive."
tags: []
sources: []
id: "L11235"
statement: "Put p=243, q=128, R=115, beta=q/p, and let mu send a sign h to (h,-h). For d>=1 put H_d=2(d+1)^2. Let i>=0, K=2^i, and suppose (4H_d+1)q^K<=p^K. A sign prefix v mu^i(f), with length(v)=m and f containing at least d+floor(d/2)+1 signs, admits an integer a with 0<=a<=d and an explicit integral affine form F in the centered original b_0, with T=m+(d+floor(d/2)+1-a)K and D=m+(d-a+1)K-1. If this prefix is realized by integers b_0,...,b_(m+(d+floor(d/2)+1)K) with b_0>1 and q b_(j+1)=p b_j+R h_j, then F has its real root in (-1,1), q^T divides F(b_0), and 0<abs(F(b_0))<=716H_d(b_0+1)p^D. Thus 716H_d(b_0+1)>=q^T/p^D. In particular, no positive native centered source b_0=230t_0-17, t_0>=1, has an infinite sign word with a tower h^(j)=r_j mu(h^(j+1)) whose finite binary prefixes r_j have uniformly bounded lengths. More precisely, if length(r_j)<=L for an integer L>=1 and d=2L, then every sufficiently large tower level satisfies the impossible source bound 716H_(2L)(b_0+1)>=2^(3LK). The Pade row may change with the tail; no periodicity of (r_j) is assumed. More generally no such tower can have m_i=o(K(p/q)^(gamma K)) for any fixed 0<gamma<1-log2(p/q)/7, where K=2^i; the proof supplies a fully paid thinner rectangular construction."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T12:26:06Z
---

# Source separation for Thue--Morse towers with bounded prefixes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/_proof|_proof]]: An elementary bounded coefficient construction, a negative-or-small real root, and the full native conductor give a tower source bound.

[[theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/evidence/_index|evidence/]]: Exact varying-tail Pade pairs, all native endpoints, root guards, full prefix denominators and primitive original prices on a finite Fibonacci-directed tower.

***

**Standing.** Author-recorded, tier 0. The proof is elementary and
self-contained. The finite evidence tests complete native sources,
nonzero values, the exact transported denominator and original primitive
content. It does not provide independent review.

A tower is an actual sequence of infinite sign words and finite sign
prefixes satisfying h^(j)=r_j mu(h^(j+1)). The substitution mu maps
1 to (1,-1) and -1 to (-1,1). The prefix at level zero has length
m_i=sum_(j<i)2^j length(r_j). Neither an arbitrary binary word nor
merely the occurrence of long Thue--Morse factors supplies this tower
with the required prefix bound.

The [proof](_proof.md) constructs a new finite Pade pair for each
desubstituted tail. Its coefficient bound depends only on the chosen
degree. After transport through mu^i, the denominator pays both the
whole prefix and every coefficient degree. A real root bound makes the
value useful at the unchanged positive source; a symbolic nonzero
coefficient alone is not used.

For the physical chart n=36t_0-5, one has
b_0=(115n+269)/18. If F(b)=A b+C, the complete original integer pair
is (115A,269A+18C), before division by its full gcd g. Its guaranteed
primitive precision is 7T+1-v2(g), and its magnitude bound is multiplied
by 18/g. The actual terminal endpoint b_T is retained in the proof's
finite identity and need not be a unit.

The proof also treats thinner rectangular systems. Writing K=2^i,
they exclude towers with m_i=o(K(243/128)^(gamma K)) for every fixed
0<gamma<1-log2(243/128)/7. An explicit choice gives gamma=5/6.
These consequences pay the increased polynomial degree as well as the
prefix. They do not assert that every binary-GE word has such a tower.

[[theory/models_computation/L11236_ternary_boundary_guard/_index|A ternary boundary guard]]
is an independent sufficient way to make a transported form nonzero.
It retains the complete degree, prefix and original prices, and does
not by itself give a uniformly affordable pair.

[[research/models_computation/source_arithmetic_tools/logarithms/_index|The source-arithmetic sketch retains the unrestricted useful-height and selected-tuple gaps]].
The result supplies a paid affine-form replacement on this explicit
grammar. It does not settle arbitrary binary-GE source credit, the
other two expanding block languages, or the general reset and H1
consumers.

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python wiki/theory/models_computation/L11235_bounded_prefix_thue_tower_exclusion/evidence/main.py`.

## Roadmap

The stated bounded-prefix and quantitative prefix-growth exclusions are proved
at author standing. The unrestricted native word need not have this
grammar or prefix growth; obtaining a cofinal paid representation there
remains open. Independent scrutiny is appropriate before relying on the
new grammar exclusion in a larger classification.
