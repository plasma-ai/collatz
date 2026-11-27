---
name: theory/g2_divergence/L4328_charged_square_completion
title: Pure square completion and its charged prefix cost
desc: |
  Pure square completion and its charged prefix cost.
tags: []
sources: []
id: L4328
statement: |
  Fix one positive integer ternary source z>=2, with branches 3z/2 on
  even values and (z+1)/2 on odd values, and prefix rows R_t=(3^O_t,E_t).
  At an odd exit T after a nonempty one-run put a=3^O_T, b=E_T-2^T,
  az+b=2^u*q with q odd, A0=a^2*z+2ab and P=2^(2u).
  For kappa>0, the shear (A0-kappa*m,b^2+kappa*m*z) is divisible
  by q^2 iff kappa*m=A0 mod q^2. With h=gcd(kappa,q^2), this is
  soluble iff h divides A0; the divided leading coordinates form one
  complete progression modulo kappa/h. If gcd(kappa,q)=1, its residue
  is q^(-2)*A0 mod kappa. For kappa=6^v2(z) or kappa=a it is zero.
  The least l1 height of a divided pure row (A,P-zA) is attained at
  one of the two progression points bracketing P/z. For kappa dividing
  A0 and coprime to q, its multiplier obeys
  |m+b^2/(kappa*z)|<=q^2, not in general |m|<=q^2.
  In particular z=704,T=24,kappa=46656 has q=12197 and unique
  height-optimal m=-2590964320, whose absolute value exceeds q^2.
  If this fixed source diverges and kappa=6^v2(z) is fixed, writing
  beta=lim b/(az+b)>0 gives delta_opt/(az+b)^2 -> -beta^2/z,
  |m_opt|/q^2 -> infinity, while centered CRT representatives have
  Q -> z/(1+(z-1)*beta^2). Here Q is primitive dyadic precision
  2^v2 divided by full primitive l1 height. Moreover all prefix rows
  span exactly the module {(A,B):2^v2(z) divides B}; equality of this
  output module does not preserve prefix coefficient cost, even when
  minimizing that cost over all nonzero scalars of a primitive direction.
status: proved
tier: 0
depends_on: [L4324]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T04:06:46Z
---

# Pure square completion and its charged prefix cost

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4328_charged_square_completion/_proof|_proof]]: Exact completion progressions, the charged shear correction and a prefix-dictionary cost counterexample.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
review, grading or Lean verification is asserted.

**Dependency role.** [[theory/g2_divergence/L4324_moving_exit_square_content/_index|L4324 supplies the primitive exit forms and the growth of their odd suffixes under divergence]].

**How to verify.** Read [the proof](_proof.md) and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/evidence/_index|the exact original-source replay]].
The computations check finite identities and counterexamples; the proof
carries the universal and conditional asymptotic conclusions.

## Roadmap

The statement is closed at author standing. It does not prove
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/_index|The charged transport sketch]] states the remaining
same-source height selector and the scopes of the failed repairs.
