---
name: theory/models_computation/L5203_safe_terminal_placements
title: "L5203: distributed terminal pairs have a height-safe orientation"
desc: "Arbitrary 01 insertions, and a specified mixed 10/01 class, strictly lower the whole maximum; exact divisibility remains necessary for integer transfer."
tags: []
sources: []
id: L5203
statement: "Let w be the displayed parity word of a positive odd-denominator rational shortcut 3x+1 cycle whose labels all exceed 2. Insert nonempty finite strings of H=10 and J=01 at original seams, allowing H only at seams preceded by an original 0 or followed by an original 1. The edited word has a unique positive rational cycle and its complete maximum is strictly smaller. In particular arbitrary nonzero J placements have this property. For a nonterminal positive integer source, any integral edited candidate is a literal nonterminal positive integer cycle with the unchanged unit injection and finite binary tails. For pure J placements r_i, with R=sum r_i, rho_i=sum_{j<=i}r_j, Q=2^p, A=3^k and D_R=4^R Q-3^R A, the initial candidate is 2+N_2(r)/D_R, where N_2(r)=sum_i (5e_i-2)2^i 3^(k_>i)3^(R-rho_i)4^rho_i; it is integral exactly when D_R divides N_2(r)."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:19Z
---

# L5203: distributed terminal pairs have a height-safe orientation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5203_safe_terminal_placements/_proof|_proof]]: Monotone branch comparison controls every inserted phase, and centered affine composition gives exact integer closure.

***

The order of a word is temporal: 01 means first the even branch and
then the odd branch. Thus J(z)=(3z+2)/4 fixes 2, whereas
H(z)=(3z+1)/4 fixes 1. The numerator 2 in J does not change the
literal +1 injection at its odd step. Seams and their neighbors are
cyclic; a seam before letter i has source label n_i.

The [proof](_proof.md) includes every new internal phase. No lower
bound on the edited rational labels is assumed. The source bound
n_i>2 is sufficient. Repeated presentations of the output are allowed.

**Standing.** Proved at author-recorded tier 0; no independent review.
This closes the height part of the surgery, conditional on integer
closure. It does not force a placement with integer closure.

## Verification

Read the comparison and affine proofs, then run

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

The evidence checks the formula, complete maxima, native integer
controls, rational controls, and the offset witnesses described in
[[research/models_computation/finite_binary_carry_surgery/terminal_placements|the placement analysis]].
Its nonunit-offset successes do not establish the missing unit divisor.

## Roadmap

[[theory/models_computation/L5207_terminal_placement_supplier/_index|The universal placement supplier]]
isolates the remaining divisibility implication. Mixed clusters enlarge
the tested output class, but their final primitive denominator still
has to cancel. This claim generalizes the conditional maximum descent
of [[theory/models_computation/L5202_terminal_word_insertion/_index|L5202's insertion at a minimum]]
to arbitrary J seams and the stated safe mixed class.
