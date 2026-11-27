---
name: stephan_2026_confinement_schemas/corollary_3_7
title: "Corollary 3.7: the depth-one schema for windows of length 1/p"
desc: |
  For coprime p > q > 1, real s and ε = {(p − q)s}: if ε = 0, or q ≤ pε, or
  q² ≤ p(p + q)ε and (p + q)ε ≤ q, then every ξ ≠ 0 has {ξ(p/q)^n − s} ≥ 1/p
  for infinitely many n, so Z_{p/q}(s, s + 1/p) = ∅; page 8. The excluded ε
  form two open intervals of total length 2q²/(p(p + q)) (Corollary 3.8).
tags: []
sources: []
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T05:18:01Z
---

# Corollary 3.7: the depth-one schema for windows of length 1/p

[[stephan_2026_confinement_schemas/_index|Source digest]]

***

## Statement

Setting (pp. 1 and 6). For coprime integers p > q > 1 and real s, put
θ = (p − q)s and ε = {θ}; Z_{p/q}(s, s + t) is the set of ξ > 0 with every
{ξ(p/q)^n}, n ≥ 0, in [s, s + t).

**Corollary 3.7 (the certificate schema)** (p. 8). Call s depth-one escaping at
p/q if ε = 0, or q ≤ pε, or both q² ≤ p(p + q)ε and (p + q)ε ≤ q. Then for every
such s, every real ξ ≠ 0 and every N there is n ≥ N with {ξ(p/q)^n − s} ≥ 1/p;
in particular Z_{p/q}(s, s + 1/p) = ∅.

**Corollary 3.8** (p. 9). The ε ∈ [0, 1) excluded by these conditions form the
two open intervals (0, q²/(p(p + q))) and (q/(p + q), q/p), of total length
2q²/(p(p + q)).

The second and third clauses are the inequalities of Theorem 3.6 at depths
K = 0 and K = 1 (p. 8). Specializations (p. 9): Corollary 3.9(i),
Z_{p/q}(s, s + 1/p) = ∅ whenever (p − q)s is an integer, so
Z_{p/q}(0, 1/p) = ∅ at every coprime base; Theorem 3.10, the thirty windows of
the first paper's
Theorem 7.17; and Corollary 3.11, a continuum of real positions at the base
5/2, where p > q² and the printed all-positions statement of Dubickas (2019)
needs ξ algebraic.

## Proof and use

**Read status: claims checked; proof not verified.** The statements were read
clause by clause in the text layer of pp. 8–9. Proof pointer: the second and
third clauses are Theorem 3.6 at K = 0 and K = 1; for ε = 0 the high branch of
the confined dynamics (Lemma 3.2) is impossible, so the carry word is
constant, against the aperiodicity lemma; the statement for every N applies
this to ξ(p/q)^N. §3.3 states that the criterion is a machine-checked fragment
of Bugeaud's 2004 Theorem 1, which gives emptiness at a set of positions of full
Lebesgue measure. Appendix A names `Z32.ZSet_eq_empty_of_certified` and
`Z32.not_forall_fract_mem_Ico_of_certified`, both among the statements of the
Palomar record described on
[[stephan_2026_confinement_schemas/_index|the source card]]; nothing was
built here.

Caution: the windows have length 1/p, and at the base 3/2 the window [0, 1/3)
of Corollary 3.9(i) lies inside Mahler's [0, 1/2), so its emptiness is a
consequence of Mahler's conjecture, not an instance of it; the corollary
settles no instance of Mahler's question, and
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|the problem
page]] records it as answering the variant. For 1 < q < p < q² every position
was already settled by Dubickas (2009), as the
[[dubickas_2009_powers_small_interval/_index|Dubickas (2009) card]] reads it.
