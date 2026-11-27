---
name: theory/g1_tower/L10553_proportional_gap_fixed_multiplier_obstruction
desc: "Only rational multipliers preserve the relevant full descent spaces."
tags: []
sources: []
id: L10553
statement: "In F=Q(t), t^20=2, let pi(c)=c0+c3+2(c8+c11+c15+c16), K5={A:pi(A t^e)=pi(A)pi(t^e), e=3,8,11,15,16}, and W=K5 intersect ker(pi). Then dim K5=15, dim W=14 and {c:cK5 subset K5}={c:cW subset K5}={c:cW subset W}=Q. No fixed finite set of field multipliers can map every nonzero A in W into K5 with nonzero projection."
status: proved
tier: 0
depends_on:
- L3667
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:41:11Z
---

# theory/g1_tower/L10553_proportional_gap_fixed_multiplier_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10553_proportional_gap_fixed_multiplier_obstruction/_proof|_proof]]: Only rational multipliers preserve the relevant full descent spaces.

***

**Standing.** Author-recorded proof, tier0. No independent verification,
whole-tape proof or strictly weaker keystone ruling is claimed.

The [proof](_proof.md) states the exact scope and qualifications.

## Dependency roles

[[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667 supplies the actual five-equation descent space and projection]].

## How to verify

Read the proof and its named premises. The exact finite checks run from the
repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --joint-completion-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page states the checked domains, arithmetic, runtime and limits]].
Finite cases do not establish an asymptotic estimate.

## Roadmap

The stated auxiliary result is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/directional_escape|The research argument states its role and the remaining cofinal gap]].
The fixed tape and L527 remain open.
