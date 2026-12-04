---
name: theory/models_computation/L12781_two_exchange_full_zero_barrier
title: "L12781: Two adjacent exchanges cannot transmit a guarded full zero"
desc: "Two adjacent exchanges cannot transmit a guarded full zero."
tags: []
sources: []
id: L12781
statement: "Let w have type (p,k), 0<k<p, Q=2^p>A=3^k, and r>=2. Write D_r=Q^r-A^r and S_W for the affine numerator of a word W. If m divides both D_r and S_(w^r), and m>max(5,Q^ceil(r/2)+A^ceil(r/2)), no distinct word obtained from w^r by at most two cyclic adjacent exchanges of unequal bits has numerator divisible by m. For r=2 the guard m>Q+A suffices. In particular, if D=Q-A>1 and D divides S_w, no such distinct word has numerator divisible by D_r."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:43:23Z
---

# L12781: Two adjacent exchanges cannot transmit a guarded full zero

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12781_two_exchange_full_zero_barrier/_proof|_proof]]: Simultaneous rotation of two full zeros bounds the two-exchange numerator difference.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
kernel proof is claimed. The finite checks support the stated proof pivots;
they are not a substitute for the general argument.

Let w have type (p,k), 0<k<p, Q=2^p>A=3^k, and r>=2. Write D_r=Q^r-A^r and S_W for the affine numerator of a word W. If m divides both D_r and S_(w^r), and m>max(5,Q^ceil(r/2)+A^ceil(r/2)), no distinct word obtained from w^r by at most two cyclic adjacent exchanges of unequal bits has numerator divisible by m. For r=2 the guard m>Q+A suffices. In particular, if D=Q-A>1 and D divides S_w, no such distinct word has numerator divisible by D_r.

The [proof](_proof.md) gives the hypotheses and their use. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/_index|joint-correction argument]] explains which selector repair
this result constrains and which existence obligation remains open.

## Verification

Read the proof and the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/_index|exact evidence coverage]].
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/main.py --section exchanges

## Roadmap

The stated argument is complete at author-recorded standing. The universal
unit source selector remains open in the linked research; this result does
not prove or refute L526.
