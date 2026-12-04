---
name: theory/g0_cycles/L8562_whole_response_small_ball/_proof
desc: "Cyclic-closure response and a valid fixed-branch sparse-coin small-ball estimate."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# theory/g0_cycles/L8562_whole_response_small_ball/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies its stated input]].

Let Z=sum_t w_t*x_t with fixed rational weights on a
closed block recurrence y_(j+1)=rho_j*y_j+beta_j, total product rho, and put
R_0=sum_t w_t*P_(0,t). Let block j contain no support row. Changing beta_j to
beta_j' (rho_j fixed) changes Z by exactly

    (beta_j'-beta_j) * (rho*R_(<j) + R_(>j)) / ((1-rho)*Pb_(j+1)),

where R_(<j), R_(>j) are the parts of R_0 over support rows before and after
block j. Proof: y_0 moves by Delta*rho/((1-rho)Pb_(j+1)), and states after j
move by Delta*Pb_i/Pb_(j+1) in addition; then sum. Valley blocks before the
support give R_0/((1-rho)Pb_(j+1)); blocks after it give rho*R_0/(...).
The finite evidence rebuilds closure for independent flips and their simultaneous composition.

## Sparse large responses

**Elementary author argument.** Fix a canonical recipe, its signs and proposed
branches, and the choices in all label-containing blocks. Do not condition on
those branches being the actual ones. The actual close event is a subset of
the close event for the resulting fixed linear expression.

On a support-free interval of complete blocks of one type, write its block
offset as beta_j and its whole cyclic response coefficient as k_j. The cyclic-response identity above gives

    k_j = (R_after + rho*R/(1-rho))/Pblock_(j+1).

Inside this interval, k_(j+1)=k_j/r, with r=81/64 on the climb and 9/64 on
the descent. These coefficients depend on the fixed label blocks, recipe and
proposed branches, not on the free block choices. Closure is included.

Call a block large if |k_j| times 3/8 on the climb, or 3/16 on descent,
is at least eight. Take every tenth large climb block in one interval, or
every large descent block. Let m be the maximum number selected in any one
free interval. Then

    Pr(fixed expression lies in (-2,2) | label blocks) <= 2^(-m). (RB)

For the climb, first expose which of the pairs {65,89} and {125,179} its
offset numerator belongs to. The remaining fair coin has offset difference
24/64 or 54/64. Across ten blocks, successive actual absolute coin responses
have ratio at least (4/9)*(81/64)^10>4, whatever the exposed pairs. On descent
the ratio is 64/9>4. All selected responses have magnitude at least eight.
After conditioning on every other block and on the exposed pair choices, the
2^m sums are separated by more than four: the largest differing response
dominates the sum of all smaller ones. At most one can lie in an interval of
length four. Averaging proves RB. No prime cylinder was removed to preserve
the proposed branch; membership in that branch is checked only by the event.

Together with L8561, RB removes, with probability tending to one, all close
recipes with m>=B_p*log2 K, where B_p=p+10 is sufficient after increasing
absolute constants. Indeed there are O(K^6) recipe pairs, O((log K)^4)
branch choices, and only an absolute number of sign and label-block choices.
The bound is C*K^6*(log K)^4*2^(-B_p log2 K). This handles every width and
both regions. It leaves the class with few large responses; it does not say
that a wide pair must have many responses.

The exact coin test rebuilt full closure for eight individual flips, their
base and their simultaneous flip. The 256 resulting affine sums are all
more than four apart. Their minimum separation has logarithm about 3.9914.
The fixed-branch expressions in this test need not retain actual branches or
canonical membership after every flip; RB deliberately bounds a containing
event. This is essential, not a missing conditioning check.

## Verification and limits

This is an author-recorded argument. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] validate their declared finite domains only. No finite pass proves the probability limits, the external premises, or L526.
