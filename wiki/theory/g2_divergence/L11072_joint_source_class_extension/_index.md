---
name: theory/g2_divergence/L11072_joint_source_class_extension
title: "Exact source-class extension with complete image costs"
desc: "Exact author result with a complete argument and its source-price scope."
tags: []
sources: []
id: L11072
statement: |
  Let L be a finite-rank integer lattice and s,f integer linear forms.
  Put R=L intersect ker s, Lprime=L intersect ker f and Rprime=R intersect ker f;
  let gamma,d,j be the nonnegative generators of s(L),f(L),f(R).
  If gamma*j>0, choose t in L with s(t)=gamma and w in R with f(w)=j,
  and put tau=f(t).
  Then d=gcd(j,tau), Lprime=Rprime direct-sum Z*((j/d)t-(tau/d)w),
  and the positive source image generator is gamma_prime=gamma*j/d.
  If gamma=0 it stays zero; if gamma>0,d=0 the lattice is unchanged;
  if gamma>0,d>0,j=0 the source is killed and Lprime=R.
  For the ordinary path and contact lattice of L11065, b^K divides gamma
  and b divides every positive j. The projection and complete-minor formulas
  in the proof hold in their explicitly stated nondegenerate branches.
status: proved
tier: 0
depends_on: ["L11065"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:44:45Z
---

# Exact source-class extension with complete image costs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11072_joint_source_class_extension/_proof|_proof]]: Complete author argument with its hypotheses, contents and scope.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065 supplies the complete source price and integer consumer]].

**How to verify.** Read the [complete argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/evidence/_index|exact finite evidence]] checks the stated constructions and witnesses. Finite checks do not certify an infinite source-selection theorem.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/_index|source-class price sketch]] retains the same-source quantitative gap, all three literal exclusions and unrestricted H2 coverage.

## Roadmap

The stated result is closed at author standing. The consuming sketch records the separate unresolved supplier.
