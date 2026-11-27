---
name: theory/g0_cycles/L2343_fixed_sum_pairing_graph/_proof
desc: "The complete finite state set, literal transitions, and reconstruction over arbitrarily many sum circuits."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g0_cycles/L2343_fixed_sum_pairing_graph/_proof

***

## A fixed sum cycle has a finite complete ordinary-pair graph

Fix a primitive positive odd-integer cycle S_0,...,S_(n-1) of

    S -> (3S+B+1)/2^alpha, alpha=v2(3S+B+1),

and rotate it to its least S. A candidate oriented ordinary pair there has

    l=S_0-B*sigma,
    S_0/[B(B+1)] < sigma < S_0/(B+1), sigma positive odd.

These are exactly l>sigma>0 and l<B^2 sigma. The set is finite. For each
candidate, apply the literal ordinary 3x+1 map to both coordinates. At a
phase with normalized exponent alpha the only permitted transitions are

    (v2(3l+1),v2(3sigma+1))=(alpha,alpha),

or, if alpha>H,

    (v2(3l+1),v2(3sigma+1))=(alpha+H,alpha-H),

followed by swapping in the second case. If neither occurs, delete that
candidate's edge. Both permitted rules preserve the cone and sum equation: on a normal step the positive forcing moves l/sigma toward one; on a reversal the new ratio is B^2*(3sigma+1)/(3l+1), which is strictly between one and B^2 when the incoming ratio is. The latter inequalities also use the positivity of the forcing.
After n steps a surviving edge returns to the finite candidate set and is
labelled by its number of reversals. The resulting graph has outdegree at
most one.

Every actual constant-height source above this sum cycle follows this
graph, however many circuits its half word uses. Its closed walk in a
finite outdegree-one graph traverses a directed cycle a positive integer
number of times. If its total reversal count is odd, both that number
of traversals and the cycle's reversal count are odd. Conversely a directed
cycle with odd total reversal count constructs a positive ordinary paired
return: follow its original coordinate through two traversals of the graph cycle. If its half
length and exponent total are t,a, the first-half literal exponent total
is a+H and the other is a-H. Reversals toggle the half height, so its
absolute value is H throughout. Check the primitive literal word after
construction; it need not have period 2t. Global leastness and the guards
are not supplied by this graph theorem.

Thus the graph gives a complete decision for each fixed sum loop, including
arbitrary repetitions. It does not enumerate every sum loop or yield a
uniform acyclicity theorem. This is a source-conditioned reduction, not
L2016's graph-gain inference.


## Verification record

This complete correspondence is author-recorded, tier 0. No independent or Lean review is claimed. [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|The positive half-word reconstruction]] supplies the cone for any closed positive return. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/evidence/_index|The finite tests]] include all candidate pairs over the retained loops and an inhabited changed-forcing control; they do not imply universal acyclicity.
