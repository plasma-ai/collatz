---
name: theory/models_computation/ordered_phase_cover/L11016_common_residue_lifts
desc: "A sufficiently large common dyadic residue arc is equivalent to integrality of the original full-conductor profile."
tags: []
sources: []
id: L11016
statement: |
  Let a complete positive rational 3x+1 cyclic profile have native word
  w containing a letter 1, conductor D=2^A-3^r>0, and phases C_i/D.
  Put W=ceil(max(C_i/D)-min(C_i/D)) and choose Q=2^B with
  Q>(2^max(w)+3)(3W+1)+1. Let sigma_Q be Q minus the largest circular
  gap between the distinct residues C_i D^(-1) modulo Q. Then
  sigma_Q<=W if and only if every original phase C_i/D is integral.
  A successful reconstruction is the same original unit cycle, with
  no strict decrease or universal exclusion asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T08:05:00Z
updated: 2026-10-29T08:14:32Z
---

# theory/models_computation/ordered_phase_cover/L11016_common_residue_lifts

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11016_common_residue_lifts/_proof|_proof]]: Complete author argument with original-unit integrality and exact limits.

***

Let a complete positive rational 3x+1 cyclic profile have native word
w containing a letter 1, conductor D=2^A-3^r>0, and phases C_i/D.
Put W=ceil(max(C_i/D)-min(C_i/D)) and choose Q=2^B with
Q>(2^max(w)+3)(3W+1)+1. Let sigma_Q be Q minus the largest circular
gap between the distinct residues C_i D^(-1) modulo Q. Then
sigma_Q<=W if and only if every original phase C_i/D is integral.
A successful reconstruction is the same original unit cycle, with
no strict decrease or universal exclusion asserted.

**Standing:** proved, tier 0 (author-recorded). The proof and any finite
computational reduction have not had independent examination or a kernel check.

**Significance:** A sufficiently large common dyadic residue arc is equivalent to integrality of the original full-conductor profile.

**Dependency roles.** This is a direct affine-system argument. The complete native recurrence and conductor are retained; no rank-order theorem or reduced prime conductor is a premise.

The [complete argument](_proof.md) states the exact scope, failures and controls.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] regenerates the declared
finite inputs and checks their full native equations. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

This is a restricted result in the
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]]. The uniform
unbounded-period consumer, arbitrary heights, noncoprime and nonidentity-order
sources, and a strict ordinary unit-cycle descent remain open. No solution of
L526 or of a divergence statement is asserted.
