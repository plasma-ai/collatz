---
name: theory/models_computation/L9596_all_type_cycle_minimax
title: "L9596: the all-type cycle minimax word"
desc: "A maximal-discrepancy rotation proves that the lower mechanical necklace uniquely minimizes the complete rational shortcut maximum at every positive type, including powers."
id: L9596
statement: "Let 0<k<p and D=2^p-3^k>0. For a binary word w with length p and k ones at positions i_0<...<i_(k-1), put S(w)=sum_j 3^(k-1-j)2^i_j and M(w)=max_r S(rotation_r(w))/D. Define c_i=floor((i+1)k/p)-floor(ik/p). Then M(w)>=S(c)/D=M(c), with equality exactly when w is a rotation of c. No coprimality of p and k is required."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T16:05:50Z
---

# L9596: the all-type cycle minimax word

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9596_all_type_cycle_minimax/_proof|_proof]]: Rotate after a maximum of the prefix discrepancy, then compare every position of a one with the lower mechanical word.

***

**Standing.** Author-recorded, with the complete [proof](_proof.md).
This is a rational-word extremum, not a positive integer cycle exclusion.
The proof uses no external result and includes imprimitive displays.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/grammar_limits|compiler limits]]
explain why eliminating the minimizer does not construct a descent for
an arbitrary unbalanced unit source. The minimax argument works for any
positive odd multiplier in place of 3; it does not distinguish the
integer dynamics of 3x+1 from those of 5x+1.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/main.py

The supporting finite leg reconstructs the discrepancy rotation and the
equality condition on every primitive positive type through length 15.
The all-length conclusion follows from the proof, not the finite test.

## Roadmap

- [x] All-type discrepancy-rotation proof and equality characterization.
- [x] Supporting finite domain and explicit separation from unit-source coverage.
- [ ] Independent adversarial review if this extremum becomes load-bearing.
