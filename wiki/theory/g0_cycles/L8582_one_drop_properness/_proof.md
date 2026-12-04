---
name: theory/g0_cycles/L8582_one_drop_properness/_proof
desc: "Positive proper-rational probability for both one-drop laws."
tags: []
sources: []
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8582_one_drop_properness/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|the original family, actual normalizers and fixed-recipe event conventions]] and [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the mixed source law]]. All deductions below have author standing. No external theorem is imported.

**Proved, author.** If M>=1 and E>=3, UOD has proper rational probability at
least 1/4. BOD has proper probability at least (1-2^-M)/4.

Let S be the cyclic numerator of x0=S/D. For fixed exponents outside one
1113-permutation block beginning at row a, its four possible numerators are

    S_j = S_fixed + 2^(A_a) 3^(K-a-4) beta_j.

The common multiplier is invertible modulo D. The gcd of the beta differences
24,60,114 is six. If all four S_j were divisible by D, D would divide six.
But gcd(D,6)=1, and D>1: since E>=3, D is 5 or 7 modulo eight. Hence at most
three of the four completions are integral. D does not divide S exactly when
the source has reduced denominator greater than one.

For UOD, condition on every other block. For BOD first condition on all tau
bits. If at least one tau is zero, select the first such block (this choice
depends only on the bits), fix the other permutations, and apply the same
argument. That event has probability 1-2^-M.

Therefore an avoidance event with probability tending to one has proper
intersection of probability at least 1/4-o(1). Independence is unnecessary.
This does not establish the avoidance event itself. The exact test varies
one block in UOD and three BOD sources, checks the numerator response, and
finds four proper completions in each case.
