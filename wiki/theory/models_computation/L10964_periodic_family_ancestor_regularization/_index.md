---
name: theory/models_computation/L10964_periodic_family_ancestor_regularization
title: "Periodic families admit neutral-editable ordinary ancestors"
desc: "Finite-monoid rigid words have fixed periodic collars; each such family admits bounded-overhead ancestors with positive neutral-edit density."
tags: []
sources: []
id: "L10964"
statement: "For any morphism from binary words to a finite monoid M, the same-length product-rigid language is contained in finitely many families x v^t y with fixed collars and primitive period at most |M|. For each fixed family of canonical unbounded LSB-first words x v^t y, every sufficiently large ordinary odd unit member has an ordinary unit ancestor of fixed depth and bounded binary-length overhead with uniformly positive density of disjoint fixed-width product-neutral editable blocks. Under the representation and growth hypotheses of L10963, with M the simultaneous diagonal word monoid, an all-unit payer therefore cannot have O(L^(k-1))-near-maxima supplied by a fixed finite union of these families on every sufficiently large length cap L. Occasional rigid maxima and moving collars are not excluded."
status: "proved"
tier: 0
depends_on: ["L10963"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:09:55Z
---

# Periodic families admit neutral-editable ordinary ancestors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10964_periodic_family_ancestor_regularization/_proof|_proof]]: Finite-monoid rigid words have fixed periodic collars; each such family admits bounded-overhead ancestors with positive neutral-edit density.

[[theory/models_computation/L10964_periodic_family_ancestor_regularization/evidence/_index|evidence/]]: Replay command, exact finite inputs, coverage and limitations.

***

**Standing.** Author-recorded, tier 0. No independent adversarial
review or formal verification is claimed. Finite computations have the
explicit scope below; they do not establish an unbounded density theorem.

**Dependency role.** [[theory/models_computation/L10963_neutral_edit_payer_obstruction/_index|L10963 supplies the neutral-density obstruction]] only for the conditional payer consequence. Rigid-language confinement and fixed-family ancestor regularization are unconditional. [[theory/models_computation/L10965_period_three_ancestor_boundary/_index|The moving-collar boundary and adaptive first tests]] concern unedited inverse regularizers.

The [proof](_proof.md) states the argument and its limits. The
[evidence page](evidence/_index.md) gives the complete finite replay.

## Roadmap

The stated fixed-family result is closed at author standing.
[[theory/models_computation/L10967_finite_natural_binary_payer_obstruction/_index|L10967 uses the rigid-language confinement in a general finite-binary barrier]]
with a residue-preserving junction edit. It does not require uniform
overhead for unedited adaptive ancestors. Both author arguments retain
their independent-scrutiny obligations.
