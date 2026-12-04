---
name: theory/g1_tower/pointwise_slack/L8870_equal_clock_approximants
desc: |
  The reduced equal-clock fixed-point approximants have a lower product bound of exponent log2(3), not a free simultaneous exponent two.
tags: []
sources: []
id: L8870
statement: |
  Suppose an infinite positive integer path has D_i=K_i>=2,
  K_i tending to infinity, positive banks and tolls prime to six,
  and log2 C_i<=.951K_i. Put r=2/3, a=log2(3),
  S_j=T_j/3^B_j and let q'_j,p'_j be the reduced prefix data of
  L8868. Then s=lim S_j exists with 0<s<4/5. Write
  s-S_j=r^B_j R_j. One has 0<R_j<4/5, R_j tending to zero,
  and theta_j=p'_j/q'_j satisfies
  theta_j-s=r^B_j(s-R_j)/(1-r^B_j), 0<theta_j<4/5.
  For A=M+4/5 and H_j=max(|q'_j|,|p'_j|)=q'_j,
  H_j>=2^B_j/A and |theta_j+M|_2>=1/(A H_j).
  For all sufficiently large j,
  |theta_j-s| times |theta_j+M|_2 >= (s/2) A^(-a) H_j^(-a).
  Here |2|_2=1/2. No algebraicity or irrationality of s is assumed.
status: proved
tier: 0
depends_on: [L8868]
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T20:02:16Z
---

# theory/g1_tower/pointwise_slack/L8870_equal_clock_approximants

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8870_equal_clock_approximants/_proof|_proof]]: A convergent positive tail and an exact ordinary-source equation control both errors at the actual reduced height.

***

**Standing.** Author-recorded conditional statement about any path
satisfying the displayed hypotheses, tier 0. Existence of such an
infinite integer path is not asserted.

**How to verify.** Read the [tail and reduced-height proof](_proof.md).
The [[theory/g1_tower/pointwise_slack/evidence/_index|finite checks]]
use exact rational truncated tails and keep the dyadic bank valuation.
The [[research/spine_potential/pointwise_slack/refinements|approximation
analysis]] separates these identities from an infinite extension.

## Roadmap

This rules out obtaining simultaneous exponent two from these particular
approximants. A different ordinary-source arithmetic input is still needed.
