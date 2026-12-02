---
name: rstation_2026_almost_linear_valuation_budgets_modular_routing/theorem_d
title: 'Theorem D: routes to every class mod 3^k at almost linear cost, uniform in the start'
desc: |
  For every eps > 0 there is C_eps such that every positive odd integer x
  prime to 3 reaches every unit class mod 3^k by legal inverse Syracuse steps
  of total valuation at most C_eps (k+1)^(1+eps), each at most
  (3/2)(1+eps) log_2(k+1) + C_eps; one common length b with total exactly 2b
  serves every start and class. Constants are not computed.
tags: []
sources:
- lyapunov_weaver, Almost linear valuation budgets for pointwise modular
  routing in Collatz inverse trees, rStation paper 37, version 4,
  27 October 2026, Theorem D, Lemmas 10 and 11 and Appendix A.
created: 2026-12-01T19:47:06Z
updated: 2026-12-01T19:47:06Z
---

# Theorem D: routes to every class mod 3^k at almost linear cost, uniform in the start

[[rstation_2026_almost_linear_valuation_budgets_modular_routing/_index|Source digest]]

***

## Statement

Use the Syracuse map S on positive odd integers and the inverse branches
I_e(u) = (2^e u − 1)/3, with units and legal steps as on
[[rstation_2026_almost_linear_valuation_budgets_modular_routing/_index|the
source digest]]. For every ε > 0 there is a constant C_ε with this property.
For every positive odd integer x prime to 3, every k ≥ 1 and every unit class
a mod 3^k, there are exponents e_1, …, e_b such that the steps
I_(e_1), …, I_(e_b), applied in turn from x, are legal and end in the class a.
Their sum is at most C_ε(k + 1)^(1+ε) and each is at most
(3/2)(1 + ε) log_2(k + 1) + C_ε (Sections 1 and 10.4). Every intermediate
value is a positive odd unit. The constants do not depend on x. One length
b ≤ C_ε(k + 1)^(1+ε), with exponent sum exactly 2b, serves every start and
every class at the precision k.

## Proof and read status

Lemma 10 gives one fixed unit cylinder y mod 3^(h0) and a floor: for n large,
0 ≤ K ≤ B·n^θ and a total s with |s − 2n| ≤ 2√n, every residue above the
cylinder at depth n + K is the offset residue of at least a fixed fraction of
its even share 3^(−(n+K)) of the words of length n and total s, counting only
words with bounded real offset and every exponent at most
(3/2) log_2(n + 1) + C_0. Lemma 11 spreads the floor to every unit
residue r mod 3^(b+K). Since 2 generates the units mod 3^(h0+1), some first
exponent v ≤ 2·3^(h0) moves r above the cylinder, and Lemma 10 is applied to
the remaining b − 1 letters with total 2b − v. The theorem then prescribes
the offset residue r = x − 3^b·2^(−2b)·a mod 3^(b+k) of a word w of length b
and total 2b. Its composite is 2^(2b)(x − β_w)/3^b, which is integral and
≡ a (mod 3^k), and integrality of the composite forces each step to be legal.

Claims checked against the web text; the two steps of Section 10.4 were read
and the last congruence recomputed. The floor of Lemma 10 and its inputs were
not checked.

**The onset as printed.** Lemma 11 applies Lemma 10 with s − 2n = 2 − v, so it
needs |2 − v| ≤ 2√(b − 1). As r runs over the units mod 3^(h0+1), v takes every
value up to 2·3^(h0), so the lemma as printed needs b ≥ 1 + (3^(h0) − 1)^2.
The cylinder depth is h0 = Q_(i*) = d_(i*) + k_(i*) with k_i = ⌊b_i/4⌋, and
Appendix A takes b_0 ≥ 10^6, so h0 ≥ 250000 and b exceeds 2^792480. That
reading of one step is this page's own; the paper computes no constant, and
its other onsets are not bounded here.

## Scope

The theorem is about route cost in the inverse tree. The route's end is below
(4/3)^b x and its peak below 4^b x (Section 10.5); nothing descends below the
start, and no statement about convergence follows. The alphabet grows with k:
the paper leaves open the same statement with every exponent at most 6, and a
total linear in k. The single step I_e(x) ≡ a (mod 3^k) with e ≤ 2·3^k is the
classical route, the one
[[lau_2026_explicit_positive_lower_density/theorem_1_3|Lau's seed for
Theorem 1.3]] uses.

## Corpus use

[[../wiki/research/g2_divergence/positive_density_constant/seed_coverage|The
seed page of the explicit-constant attack]] takes the theorem as a claimed
form of its open link, a short seed in a prescribed class mod 3^(d0), with a
growing alphabet in place of the alphabet 6. That page derives what a route
of length b and total 2b gives the attack and what the proof as printed
costs. The hook is prospective: the attack needs explicit constants, and the
theorem states none.
