---
name: theory/g2_divergence/L11074_positive_difference_lifts
title: "Source-positive differences and a fully paid integer lift"
desc: "Exact author result with a complete argument and its source-price scope."
tags: []
sources: []
id: L11074
statement: |
  For one positive ordinary path of L11065, integers h>=1, K>=0,
  1<=p<=h, and a nonzero polynomial C with nonnegative integer coefficients,
  B=(1-X^p)C of degree at most h and K contacts has strictly positive
  source pairing and full price at most
  xi*(a/b)^(h+1)*(1-(b/a)^p)*H/b^K+c*H/a^K, where H=sum C.
  For an integer 1<=d<=h and B=(1-X)^d C of degree at most h with K
  contacts, the corresponding conclusion holds when C is supported
  on positive actual backward d-th source differences; its tail term is
  c*2^(d-1)*H/a^K. For a normalized strictly positive rational kernel
  point v on any support and a complete integer kernel basis z_j there,
  rounding its basis coordinates yields a positive integer C with mass
  at most 1+(sum_j ||z_j||_1)*(1+1/min v)/2, before its complete content
  division. For a fixed factor, fixed lambda>=0 and epsilon>0, a mass bound
  log H <= K*(log b-lambda*log(a/b)-epsilon), h/K<=lambda, along
  unbounded K would contradict the nonzero ordinary integer charge.
status: proved
tier: 0
lean: Collatz.L11074.claim
depends_on: ["L4796", "L11065"]
created: 2026-10-29T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# Source-positive differences and a fully paid integer lift

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11074_positive_difference_lifts/_proof|_proof]]: Complete author argument with its hypotheses, contents and scope.

***

**Standing.** Complete author argument by Plasma AI, tier 0. The declaration
named in the `lean:` field, `Collatz.L11074.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent review is
retained, so the card stays author-recorded (tier 0).

**Dependency roles.** [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065 supplies the complete source price and integer consumer]]. The Lean proof uses L11065 for the divisibility and the tail bound of the unbounded-`K` part.

**How to verify.** Read the [complete argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/evidence/_index|exact finite evidence]] checks the stated constructions and witnesses. Finite checks do not certify an infinite source-selection theorem.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/_index|source-class price sketch]] retains the same-source quantitative gap, all three literal exclusions and unrestricted H2 coverage.

## Roadmap

The stated result is closed at author standing. The consuming sketch records the separate unresolved supplier.
