---
name: theory/g1_tower/L3872_pure_phase_reward_bound
desc: Pure multiplier-power splits have bounded weighted reward at every fixed positive height price.
tags: []
sources: []
id: L3872
statement: >
  For q in {3,5}, m>=1 and epsilon>0, normalize (q^m,-1,1-q^m) by its full gcd and put Phi=log2(max absolute coordinate/product outside-{2,q} parts). Then Phi-epsilon*log2 H=v2(q^m-1)+log2(q^m/(q^m-1))-epsilon*m*log2 q has a finite supremum over m. At epsilon=1/64 its maximum is at m=64 for q=3 and m=32 for q=5. Consequently o(K) selected comparisons of this form have o(K) total weighted reward and cannot lower an original norm with Phi_original>=delta*K-o(K) to a consumer price <=(delta-c)K+o(K), c>0.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:03:09Z
---

# theory/g1_tower/L3872_pure_phase_reward_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3872_pure_phase_reward_bound/_proof|_proof]]: Full argument and exact limitations of L3872.

***

**Standing.** Author-recorded proof, tier 0; no independent review or L527 solution is claimed. The full argument is in [_proof.md](_proof.md).

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/_index|complete consumer analysis]] records the scoped counterexamples, controls, finite optima and remaining H1 gap.

**How to verify.** Read the proof and run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/evidence/main.py` from the repository root.

## Roadmap

The stated algebraic result is complete at author standing. A useful cofinal estimate on one H1 source remains open.
