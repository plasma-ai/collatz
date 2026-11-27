---
name: theory/spine_potential/paid_excursion/L12952_normalized_rational_correction/_proof
title: "L12952: Actual-source rational corrections have no rounding charge"
desc: "Actual-source rational corrections have no rounding charge."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T02:48:28Z
---

# L12952: Actual-source rational corrections have no rounding charge

***

All helper and asset filenames below refer to the `util/` and `assets/`
directories of `wiki/research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/`.

Let A_i be the literal cleared carry rows at the full chosen width K and
X=(X_0,...,X_K) the same original-source row. Work with a rational vector
v_h satisfying X dot v_h=1 and A_i v_h=0 for i<h. It represents the integer
relation obtained by clearing all denominators, with its actual source S;
it does not prescribe S=16^h. The analytic cost is exactly

    B_r(v_h)=sum_j |v_(h,j)| 3^O_j r^j.

This is the permitted actual-S normalization in L12945 and the last part
of L12946. It is not a cancellation of the source quotient in the older
finite divisibility consumer.

Choose rational r>1/16 and put W=diag(3^O_j r^j). Pad v_h with zeros when
enlarging K. Let

    V={Wz: z in R^(K+1), X dot z=0, A_i z=0 for i<h},
    pi=projection_V(W^(-1) A_h^T),
    t=-A_h v_h.

If t=0, choose z=0. Otherwise take a width where the new system is feasible;
then pi!=0. The exact minimum weighted-Euclidean correction is

    z = W^(-1) t*pi/||pi||^2.                          (RC)

Everything in (RC) is rational: V has a rational basis and projection
solves a rational Gram system. It satisfies the source-zero and previous-row
constraints and A_h z=t. Set v_(h+1)=v_h+z. Then

    ||Wz||_2 = |t|/||pi||,
    tau_h:=||Wz||_1 <= sqrt(K+1) |t|/||pi||.            (RCB)

There is no lattice rounding term. Clear the denominators of v_(h+1) only
after constructing it. If D is their common denominator, c=D v_(h+1) is
integer with actual source X dot c=D. Literal transport forces
16^(h+1) to divide D. This division and every original endpoint remain
checkable. The potentially enormous source-image quotient is retained in
D; only the already established analytic ratio is invariant under scaling.

At any hypothetical survivor, nonrationality of g implies that Y together
with any finite list of g-shifts is linearly independent. A relation among
g-shifts would make g rational. If Y were their linear combination,
applying 16L-1 would give a nonzero polynomial recurrence for g: the
resulting polynomial has value -1 at 1/16. Consequently some finite width
allows every next step. No bound on that width is obtained, and its full
weight is charged in (RCB).

If one such coherent construction has

    B_r(v_(h0)) + sum_(h>=h0) tau_h < infinity,          (RS)

then it supplies L12947 and excludes the survivor by L12945. The exact open
quantity is now the forced projected residual along a construction with
chosen widths, not a simultaneous integer-admission or covering estimate.
The Euclidean proxy with sqrt(K+1) is sufficient, not necessary; the exact
tau_h pays all coordinates.

## First test

The retained evidence helper first_tests.py reconstructs two old integer witnesses on the
unchanged ordinary source m=63728127, recomputes all original orbit records,
forms (RC), clears every denominator, and checks every transport equation
through the new height and the complete last endpoint.

| old height | full new width | bits of actual source D | approximate log2 tau_h | rounding charge |
| --- | --- | --- | --- | --- |
| 10 | 19 | 1771 | -16.66544280283984 | 0 |
| 20 | 29 | 3222 | -20.025729891241177 | 0 |

The logarithms in the table are numerical displays of the exact rational
charges. The complete rational corrections, integer vectors, actual D, D/16^(h+1),
endpoint and squared projection costs are in first_tests.json. No output
asserts that D/16^(h+1)=1. This is not an optimum census; it tests the new
exact overlapping-row construction and its source admission.

The repeated-construction first test is coherent_rational.py, which applies
(RC) successively, rather than returning to the old integer witness each
time. On that same original, from h=10 through h=26 at K_h=h+8, it retains
the initial boundary and all sixteen exact corrections. Its total charge
has log2 value approximately -14.14725913408779; the initial and final
log2 costs are approximately -15.382128666235483 and -17.507985653781432.
The final actual integer source has 44,641 bits. The exact source, final
integer vector, costs and endpoints are retained in the evidence assets, and
all intermediate transport equations are recomputed in the script.

Stepwise cost contraction is false for this construction: the cost grows
at the new heights 16, 18, 22 and 25. This refutes that proposed stronger
estimate, not boundedness or summability. These finite data do not prove
an infinite compatible bounded family.

## Attempted asymptotic bound and exact failure

In the normalized coordinates a_j=v_j 3^O_j, the crude survivor size bound
g_(h+j)<=65/16^(h+j+1) yields

    |sum_j a_j g_(h+j)| <= (65/16^(h+1)) B_r(v_h).

It gives no lower bound for the distance of that new carry row from the
span of the old carry rows and the source row. That distance is the dual
denominator of the minimum correction. Its size can decay along with, or
faster than, the numerator. Positivity of g does not give a sign to the
annihilating vectors or to this projection. Replacing the denominator by
the norm of the unprojected row is the wrong inequality: projection only
decreases that norm and would undercharge the correction.

The literal formal polynomial-growth and exponentially growing aperiodic
words both have nonrational G. On either one, any coherent normalized
chain satisfying (RS) is impossible by the linear analytic consumer.
Thus estimates using only these literal word and size properties cannot
prove (RS). The missing input must use admission of this word by one fixed
ordinary positive integer, beyond the finite-word identities shared by
those controls. This does not refute (RS) on a hypothetical admitted
survivor; that universal assertion remains a whole-target contradiction
supplier.

## The overbroad forced-term inference

The divergence in L12948 implies that the complete normalized increments of
any coherent chain cannot be summable. It does not, by itself, imply that
the forced residual/projection lower bound is nonsummable for every chain.
In the actual-S formulation one may choose each v_h to kill one additional
row in advance. Then A_h v_h=0 at every designated step, while changing
to v_(h+1) can still cost an unbounded total. On a nonrational literal
formal word those finite rational vectors exist by the independence
argument above. Their forced immediate-row term is identically zero,
even though beta_h diverges. The remaining correction is anticipatory.

This counterexample concerns the inference for arbitrary actual-S chains.
It is not a counterexample for chains constrained to source 16^h: killing
the extra row would force 16^(h+1) to divide that source, which is
impossible. Nor does it describe (RC), which chooses zero when t=0.
For (RC), the full charge bound (RCB) makes summability of its stated
right side sufficient. No such positive-source summability theorem is held.
