---
name: theory/models_computation/L12780_balanced_word_height_stability
title: "L12780: Balanced phase extrema and an explicit unbalanced gap"
desc: "Balanced phase extrema and an explicit unbalanced gap."
tags: []
sources: []
id: L12780
statement: "Let 0<k<p and D=2^p-3^k>0. Define rho_minus=sum_(j=0..k-1)3^(k-1-j)2^floor(jp/k) and rho_plus=sum_(j=0..k-1)3^(k-1-j)2^ceil(jp/k). Every positive rational fixed cycle of a binary word of type (p,k), under x/2 and (3x+1)/2, has minimum at most rho_minus/D and maximum at least (3 rho_plus+D)/(2D). Equality in either bound holds exactly for the balanced necklace, including powers. For an unbalanced word, k>=2 and its maximum is at least (3(rho_plus+eta)+D)/(2D), where eta=min_(1<=j<k)3^(k-1-j)2^ceil(jp/k)."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:30:00Z
updated: 2026-12-24T10:51:36Z
---

# L12780: Balanced phase extrema and an explicit unbalanced gap

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12780_balanced_word_height_stability/_proof|_proof]]: Cyclic discrepancy pivots give both extremal rotations and the exact compatible-path slack.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
kernel proof is claimed. The finite checks support the stated proof pivots;
they are not a substitute for the general argument.

Let 0<k<p and D=2^p-3^k>0. Define rho_minus=sum_(j=0..k-1)3^(k-1-j)2^floor(jp/k) and rho_plus=sum_(j=0..k-1)3^(k-1-j)2^ceil(jp/k). Every positive rational fixed cycle of a binary word of type (p,k), under x/2 and (3x+1)/2, has minimum at most rho_minus/D and maximum at least (3 rho_plus+D)/(2D). Equality in either bound holds exactly for the balanced necklace, including powers. For an unbalanced word, k>=2 and its maximum is at least (3(rho_plus+eta)+D)/(2D), where eta=min_(1<=j<k)3^(k-1-j)2^ceil(jp/k).

The [proof](_proof.md) gives the hypotheses and their use. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/_index|joint-correction argument]] explains which selector repair
this result constrains and which existence obligation remains open.

**Prior source for the minimum clause.** The bound rho_minus/D, and that
the balanced word attains it, are in Halbeisen and Hungerbühler (1997):
[[../library/halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|their Lemma 5 gives rho_minus as the largest least carry of a rotation]]
among the words of type (p,k), and the first inequality of their display
(11), printed for words of length above 160 and valid for every length
by the definition of that maximum, divides by D. Lemma 5 does not state
that only the balanced necklace attains the bound. These statements were
read and their proofs were not checked.
[[theory/g0_cycles/L15011_closing_word_strip_from_balanced_minimum/_index|L15011 (tier 0, unreviewed) proves the rotation step for both signs of 2^p-3^k]]
and names the pages read.

## Verification

Read the proof and the [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/_index|exact evidence coverage]].
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/evidence/main.py --section balance

## Roadmap

The stated argument is complete at author-recorded standing. The universal
unit source selector remains open in the linked research; this result does
not prove or refute L526.
