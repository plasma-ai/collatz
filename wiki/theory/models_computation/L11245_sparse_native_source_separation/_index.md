---
name: theory/models_computation/L11245_sparse_native_source_separation
title: "Sparse separation with a leading-coefficient guard"
desc: "Fixed support and coefficient bounds give degree-uniform separation at 243/128; an exact twelve-term enclosure excludes native zero evaluations beyond D+K=31."
tags: []
sources: []
id: "L11245"
statement: "Put r=243/128. Let W be a nonzero integer polynomial of degree D with at most s nonzero coefficients, all of absolute value at most the integer C>=1, and with leading coefficient not divisible by 128. Set U_0=0 and U_(i+1)=ceil((U_i log(243)+log((22/5)sC))/log(r)), and c_s(C)=243^(-U_(s-1))/2. Then abs(W(r))>=c_s(C)r^D, uniformly in D and exponent positions. If one positive ordinary native infinite source obeys 128b_(i+1)=243b_i+115h_i, h_i in {-1,1}, b_0>=213, and W annihilates K successive sign windows, a zero source value W(S)b_0=0 implies (b_0-1)c_s(C)r^(D+K)<=sC. For coefficients in {-1,0,1} and support at most twelve, the sharper bound abs(W(r))>(118/10^12)r^D holds; consequently D+K>=32 guarantees a nonzero source value under that same infinite-source hypothesis. This supplies no growing-support height bound or termination theorem."
status: "proved"
tier: 0
depends_on: ["L11231"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:25:28Z
---

# Sparse separation with a leading-coefficient guard

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11245_sparse_native_source_separation/_proof|_proof]]: An empty exponent interval gives a rational prefix gap; exact finite minima plus an omitted-tail bound sharpen the twelve-term case.

[[theory/models_computation/L11245_sparse_native_source_separation/evidence/_index|evidence/]]: All bounded-degree sparse minima through support twelve are recomputed with integer pruning, then enclosed uniformly over unbounded exponent positions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary except for the explicitly retained finite integer enumeration
used in the twelve-term numerical enclosure. The
[evidence](evidence/_index.md) reruns that enumeration and proves its
omitted-tail bound by exact rational arithmetic. No independent tier
or Lean proof is claimed.

**Dependency role.**
[[theory/models_computation/L11231_centered_native_filter_price/_index|L11231 supplies the one-source centered recurrence and contact propagation]].
The real growing coordinate is derived again in the proof. Integrality
of the coefficients and the leading-coefficient guard, rather than
primitivity alone, supply the separation.

## Roadmap

The stated fixed-support guard is proved. Its general constant decays
rapidly with s, and the sharper finite enclosure concerns only twelve
terms. The
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|dense useful-family metric]]
remains open. No acquired sparse row family or uniform exponential
separation rate in growing support is asserted.
