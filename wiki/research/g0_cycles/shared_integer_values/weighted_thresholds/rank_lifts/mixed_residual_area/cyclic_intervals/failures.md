---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/failures
desc: Exact failures of primitive and order-only central suppliers, the small-total repair, and the multiplier/sign/unit limits of the construction.
tags: []
sources: []
created: 2026-10-27T23:34:10Z
updated: 2026-10-27T23:34:10Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/failures

***

## Failed suppliers and their replacements

| Link | Missing input and standing | Exact repair boundary |
| --- | --- | --- |
| Extra divisor in a primitive central source | False supplier: every clearing is Y=kz,c=kq and the joint content is exactly k, by L2604. | A new unit constraint must go beyond recovering q. |
| Equal individual rank profiles imply zero tail with primitive content | False at c=871429,d=72619, by L2605. | Its dyadic-only restriction is not refuted; adding the prefix budget R<2d eliminates all five witnesses. |
| Correct order and a small positive integral auxiliary forcing exclude central loss | False on word (1,1,1,4,2), with y=(323,619,1063,1729,341)/269 and h=(24,36,54,81,32)/269. | Keep the exact profile and unit-tail coupling; order alone is insufficient. |
| Two-block N0 plus the cut and height bounds forces d=O(K) | False on the explicit K=8 family in the L2607 proof, including d=32 and values (83,125,127,131,133,137,139,209). | All cyclic intervals exclude this family and prove d<8K for actual ordinary noncentral loss. |
| Full cyclic-interval strictness propagates | Unknown, not refuted by those witnesses. | Zero loss, central negative rows and noncentral d<8K still need a supplier from the original unit rows. |

The N0 family satisfies oddness, nonmultiplicity of three, every rank-cut
growth bound, the height bound and the actual minimum step. It is not a
cycle: at d=32 the value 125 goes to 47. This records exactly why partial
incidence information did not suffice. The cyclic interval that crosses
the end of its rank list has a forbidden quotient sum; it is strict under
the repaired functional.

## Controls and integrality

Every control is reconstructed by the evidence from literal closed rows:
3x-1 through 5 and 17, 5x+1 through 13 and 17, the trivial unit source,
offset-five cycles of lengths 3 and 17, and the offset-59 cycle. They
still reach a zero area. Initial strictness for the target is specific to
multiplier three, positive forcing exactly one and the stated floors.

The unit cut inequality is

    2a_j <= j-1+sum_(l<j)a_l.

Replacing one by c adds (c-1)/2 to its right-hand side. The three-step
height inequality becomes 16max(y)>=27min(y)+23c under min(y)>23c/5.
Negative forcing changes the minimum argument, and multiplier five
changes the growth factor. The trivial unit source uses baseline one
and has zero quotients initially, so the strict baseline-three lemma
does not apply. These are the exact scope breaks on the controls.

The order-based central countercontrol has c=362881 and a nonnegative
profile residual k. Its unit-tail equation would have to be A*V=-k, but
instead it is A*V=(c-1)/(12d)*1-k. Its unit normalization has the same
profile residues and fails the floors. Primitive content also fails;
the joint content is 1349. Thus it does not contradict the unit negative-row
lemma or the primitive prefix proposal.

Ordinary integrality is used for finite absorption and for the integer
cut bounds at the noncentral loss. Integral intermediate forcing is not
enough: it also holds on the rational comparison cycles. Every proof
keeps the same A and the same actual ordered values in both incident rows.
The finite-window potentials excluded by L2182 and the specified linear
projections excluded by L2905 do not classify this nonlinear collection
of full shared residuals.
