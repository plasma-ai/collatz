---
name: theory/g2_divergence/L4508_finite_future_affine_recoding
title: "Finite future affine recodings of the depth-two/three language"
desc: "Whole-cylinder integrality reduces every finite future context to three returns; the only contracting common-slope, same-profile affine recodings are A and B."
tags: []
sources: []
id: L4508
statement: |
  Let r>=1, S={2,3}^r, and w_d=1^d0. For s in S let R_s be
  the source residue of w_(s_0)...w_(s_(r-1)), modulo 2^K_s,
  where K_s=sum_i(s_i+1). Suppose 0<rho<1 and real beta_s satisfy:
  rho*n+beta_s is an ordinary integer for every positive integer
  n=R_s mod 2^K_s; and for every s=(d,s_1,...,s_(r-1)) and
  t=(s_1,...,s_(r-1),e), e in {2,3}, the number
  2^(d+1)*beta_t-3^d*beta_s+rho*(3^d-2^d) is the carry of
  a binary word of length d+1 and weight d. Then the maps are
  either A: rho=13/16, beta_s=-15/16 for d=2 and -11/16 for d=3;
  or B: rho=17/32, beta_s=-75/32 for d=2 and -55/32 for d=3.
  Both possibilities exist for r>=2. Carry means
  c(w)=sum_(i:w_i=1) 2^i*3^(number of ones after i).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:10:19Z
updated: 2026-10-26T16:10:19Z
---

# Finite future affine recodings of the depth-two/three language

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4508_finite_future_affine_recoding/_proof|_proof]]: A four-context residue obstruction removes arbitrary future memory; exact three-context edge equations leave A and B.

***

**Standing.** Author-recorded proof, tier 0. The proof combines an
arbitrary-context reduction with exact finite arithmetic at contexts three
and four. It has no independent examination or Lean warrant.

The hypotheses describe one common real slope, finite dependence on the
future return depths, integrality on every ordinary integer in each full
finite parity cylinder, and an output word preserving each input return's
length and odd count. They do not assume an infinite positive realization.
Integrality only on hypothetical infinite positive realizers is a weaker
hypothesis and is not classified here. Odd arithmetic guards, past state,
variable slopes, changed clocks and nonlocal operations are outside scope.

The result closes the proposed affine tower on this domain: a further
strict common-slope contraction after B would compose to a map with slope
below 17/32, contrary to the theorem, if the composite retains all the stated
hypotheses. A rational operation on the A-image is included when its
composition has whole-cylinder integrality. The A-to-B division is allowed;
a third contraction in this class is not. This says nothing about a tower
whose composite has a changed profile or an odd-congruence domain.

## How to verify

Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared exact evidence, including the four-context divisibility table and the three-context edge equations]].
The all-context conclusion uses the proof's projection and context-removal
arguments, not numerical stabilization of successive searches.

## Roadmap

The stated classification is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/closed_descent|closed-descent sketch]]
retains its unrestricted closure and arbitrary-H2 coverage gaps.
