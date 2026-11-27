---
name: theory/g1_tower/L3458_dilated_odd_index_persistence
desc: A dilated reset family retains odd index seven after any fixed contact release, while an explicit paid positive pair still succeeds.
tags: []
sources: []
id: L3458
statement: |
  Put F_k(X)=(1+2X^k+4X^(2k))/(1-8X^(4k)). For integers k>=1
  and 0<=c<k, the full integral contact module at D=4k,L=8k-c
  has evaluation rank two at x=2/3 and image index divisible by
  seven. Hence no universal fixed release c makes every such actual
  reset-prefix image odd saturated. Nevertheless, for k>=2, after
  two complete gap-one blocks of depths (k,k,2k), starting from
  initial depth three, the explicit pair P=1+2X^k+4X^(2k),
  Q=1-8X^(4k) has degree at most 4k, contact at least 8k and
  dyadic precision at least 8k+6 for every later reset continuation.
  Its cleared evaluations satisfy A>0,B>0 and
  2^(8k+6)/(A+27B)>(64/30)(256/81)^k. This is a family of
  different finite prefixes, not a cofinal family selected on one
  actual H1 orbit. [map: shortcut T]
status: proved
tier: 0
depends_on: [L3446]
created: 2026-10-27T11:51:44Z
updated: 2026-10-27T11:51:44Z
---

# theory/g1_tower/L3458_dilated_odd_index_persistence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3458_dilated_odd_index_persistence/_proof|_proof]]: Modular cancellation forces odd seven throughout the unreleased range, while a bounded-coefficient two-block pair has positive evaluations.

[[theory/g1_tower/L3458_dilated_odd_index_persistence/evidence/_index|evidence/]]: Exact finite dilation controls for odd seven, changed future tolls, bounded-coefficient positive pairs and their paid bounds.

***

**Standing.** Author-recorded all-order proof and exact finite controls, tier 0.

**Dependency role.** [[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|L3446 supplies the fixed-contact evaluation-rank criterion]] used to show that
the odd factor belongs to a full rank-two image. The modular reduction and
positive pair are derived in [_proof.md](_proof.md).

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3458_dilated_odd_index_persistence/evidence/main.py`.
The driver checks complete integer kernels at four dilations, exact norm
inequalities, changed next tolls and their actual positive finite realizers.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|contact sketch]] must allow adaptive release or a guarded source subfamily;
fixed release cannot universally remove odd factors. The explicit positive
repair shows that odd-factor persistence is compatible with a successful
paid form. H1 alone does not select these repeated blocks on one orbit.
