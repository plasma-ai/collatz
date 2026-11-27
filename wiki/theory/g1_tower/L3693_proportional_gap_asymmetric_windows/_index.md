---
name: theory/g1_tower/L3693_proportional_gap_asymmetric_windows
desc: "Exact values, complete scales and rank-three source connections for asymmetric proportional-gap windows."
tags: []
sources: []
id: L3693
statement: "For F=Q(t), t^20=2, the proportional-gap theta source X and projection pi of L3663, odd a>=3, eta=+/-1, h>=2, |delta|<=h-1 and m-|delta|>=2h, the asymmetric forms H_delta,A_delta,B_s,delta,C_delta defined in the proof have exact twentyfold dyadic remainder order 26(binomial(k,2)-2hk)+275(k-2h)-200, k=m+h+1. The scale S_delta=2^ceil(D_delta/20)a^(-beta_delta) makes all forty A,C coordinates integral and bounds their total norm by 2^(h+2)a^E_delta, with D_delta,beta_delta,E_delta as explicitly defined in the proof. The coefficientwise multiplier orders in the proof are exact for a=3,5. For a=3,5 any three distinct allowed windows have full source rank three; four consecutive windows satisfy the explicit reversible local relation and transfer determinant identities in the proof. Local relation numerator and denominator heights are O(h) when m=O(h). These are field values, not projected nonvanishing or a cofinal output-height theorem."
status: proved
tier: 0
depends_on:
- L3663
- L3664
- L3667
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:44:05Z
---

# theory/g1_tower/L3693_proportional_gap_asymmetric_windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_proof|_proof]]: Exact values, complete scales and rank-three source connections for asymmetric proportional-gap windows. Proof.

***

**Standing.** Author-recorded, tier 0; no independent verification.

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_proof|Proof, exact hypotheses and scope]].

**Dependency roles.** [[theory/g1_tower/L3663_proportional_gap_rational_image/_index|L3663]] supplies the original-bank field representation, [[theory/g1_tower/L3664_proportional_gap_source_normal_form/_index|L3664]] the full-source polynomial null identity, and [[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667]] the five rational descent equations.

## How to verify

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --asymmetric-only
```

The exact finite checks reconstruct identities, integer inputs and counterexamples. They do not prove a cofinal norm estimate.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The editable sketch isolates Q55, global source-chart gluing, the failed minor shortcuts, and the remaining ordinary norm bound]].
