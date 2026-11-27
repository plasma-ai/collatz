---
name: theory/g0_cycles/L10348_local_first_cost_envelope/_proof
desc: The retained eight affine block types satisfy the stronger first-descent cost at every eligible local pair.
tags: []
sources: []
created: '2026-10-29T23:48:52Z'
updated: '2026-10-29T23:48:52Z'
---

# theory/g0_cycles/L10348_local_first_cost_envelope/_proof

***

The evidence module `first_cost.py` uses the eight explicit 356-row
blocks and the chosen lower affine source 1543209887.
For each block it propagates that lower source through the exact
affine rows. Every block has terminal exponent 34 and common prefix
(1,1,2), so appending that prefix covers every possible adjacent ascent
pair crossing a block seam. There are 270 full adjacent-run pairs across
the eight types. In every case the same intermediate value obeys

    3^(a+1) r + 2^(e-1)-1 = 2^(b+e) v.

Direct rational comparison gives U<10^(-34) for all of them. The largest
value is less than 10^(-34), at block 0, index 142,
(a,b,e)=(43,12,2); the exact rational is in the generated output.
The asserted bound is checked by exact rational comparison.

Here is the coverage argument. At fixed a,b,e, write
3^(b+1)v+1=k*r+c with k,c>0. Then

    U(r) = const * (k*r+c)^3 / r^10

is strictly decreasing for r>0. The lower-source calculation is therefore
an upper bound at every larger affine source. Starting h rows later
inside the first ascent replaces (a,r) by (a-h,3^h*r) and multiplies U
by (64/3^10)^h<1. Shortening the following ascent by h replaces
(b,v) by (b-h,2^h*v); its 2^(3b) factor decreases and its numerator
3^(b+1)v+1 also decreases. Thus checking the full first and following
ascent covers every eligible partial pair with a,b>=1. Consecutive
descents with b=0 are outside this U supplier, as in its statement.


The explicit block arrays are retained at `research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/assets/decorated_blocks.json`. No claim of ordinary integer propagation follows from this envelope.
