---
name: theory/g0_cycles/L12663_depth_balanced_integer_carries/_proof
desc: "A same-depth relation with following-depth count balance gives paid integral base-four carries, possibly all zero. Argument and exact scope."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12663_depth_balanced_integer_carries/_proof

***

The following-depth count balance implies sum epsilon_j=0. Multiply
each source row by 2 epsilon_j and sum. The common current depth and
zero u-sum cancel the left side, giving sum_b 4^b w_b=0.

For fixed b the coefficients sum to zero. Oddness gives w_b=0 mod2,
and the common residue -c mod3 gives w_b=0 mod3. Thus 6 divides w_b.
Induction in the carry recurrence gives

    h_b = (sum_(k=b0)^b 4^k w_k)/4^(b+1).

The numerator is minus the sum over k>b, so is divisible by 4^(b+1).
This proves integrality. Because 3 divides each w_b and is coprime to 4,
induction also gives 3|h_b. The full weighted sum gives h_B=0.

These are carries in the depth index, not literal Syracuse iterates.
The zero vector of w_b is possible even for a nonzero epsilon on a
complete primitive native source, as the retained 1224-row witness shows.
No useful size estimate is part of this proof.
