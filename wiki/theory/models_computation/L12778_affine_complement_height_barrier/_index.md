---
name: theory/models_computation/L12778_affine_complement_height_barrier
title: "L12778: Complement replacement prevents formal-identity descent"
desc: "Complement replacement prevents formal-identity descent."
tags: []
sources: []
id: L12778
statement: "Let q>=1 and let f_0,...,f_(q-1) be increasing real affine maps with slopes alpha_i>0, product lambda not equal to 1, and cyclic source boundaries f_i(x_i)=x_(i+1). Let sigma be a nonempty positive word on these q maps which evaluates to the identity for every increasing affine assignment whose temporal product f_0...f_(q-1) is the identity. In the unique periodic realization of sigma, the entries to each piece i have minimum at most x_i and maximum at least x_i. If each piece is supplied with increasing affine internal prefixes, the output complete maximum is at least the source complete maximum."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:43:23Z
---

# L12778: Complement replacement prevents formal-identity descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12778_affine_complement_height_barrier/_proof|_proof]]: A one-piece complementary inverse traps every source boundary between output entries.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
kernel proof is claimed. The finite checks support the stated proof pivots;
they are not a substitute for the general argument.

Let q>=1 and let f_0,...,f_(q-1) be increasing real affine maps with slopes alpha_i>0, product lambda not equal to 1, and cyclic source boundaries f_i(x_i)=x_(i+1). Let sigma be a nonempty positive word on these q maps which evaluates to the identity for every increasing affine assignment whose temporal product f_0...f_(q-1) is the identity. In the unique periodic realization of sigma, the entries to each piece i have minimum at most x_i and maximum at least x_i. If each piece is supplied with increasing affine internal prefixes, the output complete maximum is at least the source complete maximum.

The [proof](_proof.md) gives the hypotheses and their use. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/_index|joint-correction argument]] explains which selector repair
this result constrains and which existence obligation remains open.

## Verification

Read the proof and the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/_index|exact evidence coverage]].
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/main.py --section complement

## Roadmap

The stated argument is complete at author-recorded standing. The universal
unit source selector remains open in the linked research; this result does
not prove or refute L526.
