---
name: theory/g2_divergence/L4705_expanding_return_fractional_moments
title: Fractional forcing moments of expanding ternary return words
desc: The first strict multiplier-crossing code has subunit inverse pressure and finite fractional forcing moments, but an infinite first moment; the five-map half moment is infinite.
tags: []
sources: []
id: L4705
statement: >-
  For a in {3,5}, let C_a be the set of finite binary words w whose
  multiplier a^(o(w))/2^(length(w)) is greater than one and whose
  every proper prefix has multiplier at most one. Define p(w)=a^(o(w))
  and B(w) by 2^(length(w))*y=p(w)*x+B(w) for the positive-sign
  shortcut affine word, and put R(w)=B(w)/p(w).
  For a=3, sigma=sum_{w in C_3}1/p(w)<=3/4<1,
  sum_{w in C_3}R(w)/p(w)=infinity, and for every 0<eta<1,
  sum_{w in C_3}R(w)^eta/p(w) is at most
  (3^(1-eta)/4)/(1-((3/2)^(1-eta)+(1/2)^(1-eta))/2).
  In particular the eta=1/2 sum is less than 13.
  For a=5, sum_{w in C_5}R(w)^(1/2)/p(w)=infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:31:26Z
updated: 2026-10-27T15:31:26Z
---

# Fractional forcing moments of expanding ternary return words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4705_expanding_return_fractional_moments/_proof|_proof]]: A bounded stopped multiplier gives the ternary estimates, while a negative-power martingale forces the quinary half moment to diverge.

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
The [proof](_proof.md) uses fair binary words only as a convenient way of
summing a formal language. It assigns no probability law to a fixed
integer's trajectory.

**Scope.** A finite fractional moment does not imply convergence of forcing
along a source-selected sequence of return words. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/return_words|return-word route identifies the missing finite-height phase estimate]]
and gives source 27 as a counterexample to discarding that error.
The five-map conclusion distinguishes these word costs, not actual orbit
convergence. Changing the sign leaves the absolute formal costs unchanged;
signed cycles are not excluded.

**How to verify.** Read the stopping and moment arguments in the proof.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|exact word-sum evidence]]
checks integer dynamic programs against all binary words through length
eight, then computes rational pressure bounds and radical-valued finite
majorants. Infinite conclusions use the proof, not numerical extrapolation.

## Roadmap

The formal-language moment statements are established at author standing.
Their conversion to a source-conditioned arithmetic estimate remains open.
