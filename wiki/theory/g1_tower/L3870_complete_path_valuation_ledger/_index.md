---
name: theory/g1_tower/L3870_complete_path_valuation_ledger
desc: Complete same-sign source paths retain multiplier-valuation refunds in their exact norm defect.
tags: []
sources: []
id: L3870
statement: >
  For an odd prime q, let t_0+sigma*sum_i t_i=z>0, sigma in {+1,-1}, with positive t_i having distinct binary valuations 0=b_1<...<b_m<K=v2(z), t_0 odd, and no common outside-{2,q} factor. For every ordered partition, the complete-norm defect is D=sum_interior log2 out(s_A)+sum_groups(log2 out(sum_G t_i)-sum_G log2 out(t_i))-2sum_edges log2 gcd(out(s_A),out(sum_G t_i))+log2(q)*(E_0-E_path), where E_0=v_q(z)-min_i v_q(t_i) includes t_0 and E_path sums v_q(s_B)-min(v_q(s_A),v_q(sum_G t_i)). The full edge gcd and both signed height formulas are as in the proof. For a positive group whose first and last clocks are b_f,b_l, out(sum_G t_i)*q^max(0,v_q(sum_G t_i)-v_q(t_l)) >= 2^(b_l-b_f)*out(t_l). No cofinal H1 upper estimate is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:03:09Z
---

# theory/g1_tower/L3870_complete_path_valuation_ledger

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3870_complete_path_valuation_ledger/_proof|_proof]]: Full argument and exact limitations of L3870.

***

**Standing.** Author-recorded proof, tier 0; no independent review or L527 solution is claimed. The full argument is in [_proof.md](_proof.md).

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/_index|complete consumer analysis]] records the scoped counterexamples, controls, finite optima and remaining H1 gap.

**How to verify.** Read the proof and run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/evidence/main.py` from the repository root.

## Roadmap

The stated algebraic result is complete at author standing. A useful cofinal estimate on one H1 source remains open.
