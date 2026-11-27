---
name: theory/g2_divergence/L4372_deep_pd_genuine_balanced_forks
title: "Genuine balanced forks from deep pd descents"
desc: "Unbounded pd depths together with H2 force asymmetric raw forks with nonzero source and nonzero first failure; a positive source formula and fixed-exit invariance isolate the remaining height problem."
tags: []
sources: []
id: L4372
statement: |
  Assume one divergent positive shortcut Collatz orbit has H2 with
  bound V and unbounded original pd depths. For every integer d>=max(V,2)
  there are cofinally many quadruples of original pd starts
  (a,a+1,a+2,b), in separate odd runs, of depths (d+2,d+1,d,d).
  At shift d put e_1=z_(a+d), e_2=3e_1/2, o_1=9e_1/4,
  o_2=z_(b+d), delta_E=e_1-e_2, delta_O=o_1-o_2,
  g=gcd(delta_E,delta_O)>0 and
  gamma=(delta_O,-delta_O,-delta_E,delta_E)/g.
  The primitive raw relation vanishes through shift d and its first
  failure at d+1 is delta_E delta_O/g!=0, of dyadic valuation v_2(delta_O).
  Writing alpha=3^O(a+d)/2^(a+d), beta=3^O(b+d)/2^(b+d),
  and c_a,c_b for the deposits in the two odd runs, its current source
  is alpha beta(c_b-c_a)/(2g)>0; its initial source is (2/3)^d times
  this number. Thus its initial full polynomial is a nonzero multiple
  of Z-z_0. The first-failure image is unchanged if the two odd-run
  exit times are fixed while d varies. No primitive-height bound is asserted.
status: proved
standing: stale
tier: 0
depends_on: ["L4367"]
created: 2026-10-26T22:00:00Z
updated: 2026-10-31T20:26:15Z
---

# Genuine balanced forks from deep pd descents

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4372_deep_pd_genuine_balanced_forks/_proof|_proof]]: Unbounded pd depths together with H2 force asymmetric raw forks with nonzero source and nonzero first failure; a positive source formula and fixed-exit invariance isolate the remaining height problem.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination
or Lean warrant is claimed. This result does not prove L528.
It is stale because it rests on L4367, which is stale through
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]];
only an independent re-verification of the whole card lifts the mark.

The [proof](_proof.md) establishes the stated scope.

**Dependency roles.** [[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|L4367 supplies cofinal deep-to-shallow pd triples without a finite-deposit assumption]]. The balanced identity and positive source formula are computed directly.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/balanced_forks|The fork comparison retains an all-H2 occurrence derivation, exact primitive images and the non-scalar height question]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite domains, arithmetic and limitations]].
The infinite conclusion rests on the written proof, not on finite samples.

## Roadmap

The proposition is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|whole-target sketch retains the selected primitive-height gap]].

Lifting the stale mark needs an independent re-verification of the whole card, once L4367 is re-verified.
