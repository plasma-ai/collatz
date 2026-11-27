---
name: theory/g2_divergence/L4383_fixed_bank_source_coset_norm
title: "Exact fixed-bank coset norm and source-preserving rounding"
desc: "The least useful congruence norm grows linearly in its smallest nonzero value, with a fixed-bank additive error; rounding in the complete zero kernel also preserves optimal source tuning."
tags: []
sources: []
id: L4383
statement: |
  Let R be an integer matrix, n an integer row, K=ker_Z R, and n(K)=dZ,
  d>0. For a positive rational weighted l1 norm W define
  tau=min{W(x):Rx=0,nx=1,x real}. If Z_j is any integer basis of
  ker_Z(R;n), C=(1/2)sum W(Z_j), then the minimum W on the fiber
  n gamma=kd lies in [kd tau,kd tau+C] for every integer k>=1.
  The minimum over n gamma!=0 with 2^L dividing n gamma lies in the same
  interval with kd replaced by d 2^max(0,L-v_2(d)).
  Additionally let A be an integer row and suppose the full image
  (n,A)(K) has basis (1,a_0),(0,a_1),
  a_1>0, and B=2^T n-z A with integers T>=0,z>=2. Choose, for N=2^L,
  the source in Na_0+a_1 Z minimizing |A|+|2^T N-zA|. There are integral
  lifts of this pair with l1 norm N tau_crit+O_bank(1), where
  tau_crit=min{||x||_1:Rx=0,nx=1,Bx=0}. After full gcd removal their
  primitive surplus is at most log_2 z and tends to log_2 z as L tends
  to infinity. All constants and norms are for a fixed bank.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:09Z
---

# Exact fixed-bank coset norm and source-preserving rounding

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4383_fixed_bank_source_coset_norm/_proof|_proof]]: The least useful congruence norm grows linearly in its smallest nonzero value, with a fixed-bank additive error; rounding in the complete zero kernel also preserves optimal source tuning.

***

**Standing.** Author-recorded proof, tier 0.
No independent verification or Lean warrant is claimed. This does not settle L528.



The [argument](_proof.md) states the exact hypotheses and limitations.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch explains the remaining whole-target input]].

**How to verify.** Read the argument and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the checked finite domains and arithmetic model]].
The infinite statements rest on the written deductions, not on finite samples.

## Roadmap

The fixed-bank norm and rounding statements are complete at author standing. Uniform control of the real optimum and covering constants on growing banks remains open.
