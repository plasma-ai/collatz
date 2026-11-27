---
name: theory/g2_divergence/L4357_residue_quotient_selectors
title: "Fixed residue quotients and their primitive comparison"
desc: "Fixed ternary residue levels retain cofinal algebraic selectors; matched interlevel forms have the same primitive image, while near-maximal levels erase the values."
tags: []
sources: []
id: L4357
statement: |
  For a positive shortcut orbit let z=x+1 and 2^t z_t=P_t z_0+E_t,
  P_t=3^O(t), epsilon_t=x_t mod 2, O(t)=sum_(j<t)epsilon_j.
  Fix a>=0 and restrict to O(t)>=a. Put M=3^a,
  r_t=E_t 2^(-t) mod M in [0,M), and u_t=(z_t-r_t)/M.
  Then 2u_(t+1)=3^epsilon_t u_t+d_t with integral d_t and
  d_t mod 2=u_t mod 2. The original parity tape is eventually periodic
  if and only if the quotient-parity tape is eventually periodic.
  Consequently a divergent orbit gives cofinal odd-next forward
  integral selectors at each fixed level, with no height estimate.
  At adjacent levels, r_t^(a+1)=r_t^a+3^a e_t and
  u_t^a=3u_t^(a+1)+e_t. For the same coefficients gamma at the same
  starts, choose mu_a=3mu_(a+1)-sum_i gamma_i e_(t_i).
  The complete source pair at level a is then three times that at level
  a+1, so the primitive pair and dyadic surplus agree. Membership in
  both zero-defect kernels requires the further digit-correction
  equations. For each fixed b>=0, the levels a_t=O(t)-b are eventually
  available and their actual quotient is eventually zero, even under
  the hypothesis of divergence.
status: proved
tier: 0
depends_on: [L4350]
created: 2026-10-26T16:20:00Z
updated: 2026-10-26T16:36:48Z
---

# Fixed residue quotients and their primitive comparison

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4357_residue_quotient_selectors/_proof|_proof]]: Fixed ternary residue levels retain cofinal algebraic selectors; matched interlevel forms have the same primitive image, while near-maximal levels erase the values.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The whole L528 statement remains open.

The [proof](_proof.md) establishes the proposition and its scope.

The dependency [[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 supplies the leading-Hankel and odd-minor selection argument]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch records the role of this result and the remaining selected-height gap]].

**How to verify.** Read the proof. Run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page specifies the finite inputs and controls]];
the infinite assertions depend on the written proof.

## Roadmap

The stated proposition is proved at author standing. It supplies no uniform
selected-height bound on a hypothetical divergent positive H2 orbit.
