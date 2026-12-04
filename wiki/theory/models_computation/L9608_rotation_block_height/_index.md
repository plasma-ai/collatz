---
name: theory/models_computation/L9608_rotation_block_height
title: "L9608: complete rotation blocks cannot lower cycle height"
desc: "A closed concatenation of complete rotations can meet the source height cap only when every block begins at its original fixed phase."
tags: []
sources: []
id: L9608
statement: "For affine branches x/2 and (b*x+d)/2 with b>0, let a nonempty binary word have a positive fixed cycle of complete maximum M and slope rho!=1. Concatenate any nonempty sequence of complete cyclic rotations of that word. If the concatenation has a positive fixed cycle of maximum at most M, every block entry equals that block's original source fixed phase; these entry phases all coincide and the output has maximum M. In particular complete rotation blocks cannot produce strict maximum descent. The assertion applies to rational phases as well as ordinary ones and does not restrict proper-arc splices."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:34:52Z
---

# L9608: complete rotation blocks cannot lower cycle height

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9608_rotation_block_height/_proof|_proof]]: A common complete-block slope forces monotone entries under a source height cap, incompatible with strict closed descent.

***

**Standing.** Author-recorded, tier 0. This is an obstruction to complete
closed blocks, not a refutation of proper-window selection.

The [proof](_proof.md) uses only positive affine slopes. It applies equally
to the expanding 3x-1 controls and to positive rational source cycles; it
does not use the ordinary unit integrality needed for the conjecture.

The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence/_index|exact first test]]
checks all 150 pairs and triples of rotations of 11100 at offset 5:
ten have equal height and 140 strictly increase it. A live repair must
change a proper arc rather than concatenate these complete blocks.

## Roadmap

The stated complete-block obstruction is proved. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/_index|proper-arc supplier]]
lies outside its hypotheses and remains open.
