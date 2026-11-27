---
name: theory/g1_tower/L11750_proper_subfield_contact_collapse
desc: "Every proper-subfield inverse transport of the complete one-flip contact kernel is scalar after its full cuts, for k at least seven."
tags: []
sources: []
id: L11750
statement: |
  For k>=7 use the central one-flip trace source, T=4^k-1,
  c=(T-1)/2, h=c+2k+21 and its padded Q-coordinate contact lattice K_(h,Q).
  For every proper divisor s of 2k let l=2^s-1, n=T/l, p=2^(s-1),
  D_s be the block cyclic sign-character matrix of F_(2^s) on residue fibers
  modulo n, and F=(D_s^t-J)/2 blockwise. Let L={z in Z^T:Fz in K_(h,Q)}.
  Then F L=p K_(h,Q) and L=D_s K_(h,Q). The corresponding full pair
  image is p K_h, including every coefficient of R.
status: proved
tier: 0
depends_on: [L11746]
created: 2026-10-29T09:45:00Z
updated: 2026-10-29T10:08:48Z
---

# theory/g1_tower/L11750_proper_subfield_contact_collapse

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11750_proper_subfield_contact_collapse/_proof|_proof]]: Every proper-subfield inverse transport of the complete one-flip contact kernel is scalar after its full cuts, for k at least seven.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete for the stated implication. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L11746_subfield_contact_transport/_index|L11746 supplies the integral inverse transport]]; the proof gives its definition for every proper subfield and proves collapse on the full coupled cuts.

## Roadmap

The algebraic collapse is proved. It does not bound the geometry of the
coupled lattice or refute a different operator. [[theory/g1_tower/L11751_triple_content_confluent_quotient/_index|The direct confluent quotient]]
provides a distinct repair with an explicitly unpaid arithmetic input.

**How to verify.** Read the stated scope and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/_index|exact finite evidence with its limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/evidence/main.py`. Finite checks do not certify an asymptotic bound.
