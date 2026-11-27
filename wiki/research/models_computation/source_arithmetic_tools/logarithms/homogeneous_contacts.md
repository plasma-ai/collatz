---
name: research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts
title: "Homogeneous contacts and the useful integral source image"
desc: "Complete mixed-quotient lifts and a cofinally acquired useful contact family reduce the arithmetic task to two explicit integer-metric inputs, with full original prices."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-30T01:06:39Z
---

# Homogeneous contacts and the useful integral source image

***

Fix one positive ordinary source with

    q y_(i+1)=p y_i+R e_i, e_i in {0,1},
    p=243, q=128, R=115, r=p/q, y_0=106 modulo 115.

The original is n=36t_0-5 with y_0=115t_0-9. The target is a
primitive affine form at this unchanged n that is nonzero and has
magnitude smaller than its guaranteed power-of-two divisor. The
[[research/models_computation/source_arithmetic_tools/logarithms/_index|complete source arithmetic sketch]]
keeps its selected ordinary/complementary tuple method independent of
this contact construction.

## The conditional cofinal construction

1. **Hankel acquisition, author-proved.** An infinite ordinary positive
   native path cannot have an eventually periodic correction word.
   Repeating a period of length m would force every q^(mk) to divide
   one fixed positive integer (p^m-q^m)y_s plus a nonnegative period
   toll. A bounded rational recurrence order on a finite alphabet
   would give a fixed recurrence, by stabilization of the nested
   finite-dimensional coefficient spaces, and then a periodic tail.
   Hence the recurrence orders have unbounded strict jumps.
2. **Source survival, author-proved.** At a jump to J+1, the elementary
   recurrence-profile argument in
   [[theory/models_computation/L11234_recurrence_jump_source_survival/_index|L11234 supplies the excluded plateau inequality]]:
   no prefix can have order at most J and length minus order at least
   J+1. If H_J=(e_(i+j))_(0<=i,j<=J) were singular, a nonzero
   polynomial of degree a<=J would annihilate J+1 shifts. Its prefix
   of length J+1+a violates that inequality, including the constant
   case. Thus H_J is invertible at cofinal acquired J on this same
   hypothetical original.
3. **Full images, author-proved.**
   [[theory/models_computation/L11240_homogeneous_source_images/_index|L11240 retains every rational source polynomial]]
   at D=J+1 and contact K=dJ, using the actual word through D+K.
   The dimension D near K/d^2 has no corresponding nondegeneracy
   theorem here. A rational affine image is not a useful integer
   vector with a known coefficient norm.
4. **Integral quadratic reduction, author-proved.**
   [[theory/models_computation/L11241_integral_quadratic_source_quotient/_index|L11241 lowers every leading-cancelled quadratic to an integral linear endpoint row]]:
   Q(Y)=115 L_Q(Y), with norm cost at most
   C_D=342 floor(D/2)+1/115. Its integral formal quotient uses
   3D-1 generators. At D=J+1,K=2J the mixed contact matrix is
   2J by 3J+2; its integer kernel has rank J+2, its affine image
   rank two and its source-zero kernel rank J.
5. **Useful height, open.** Find, at cofinal acquired J, an integral
   Q in this mixed kernel with Q(y_0,...,y_D) nonzero and

       ||Q||_1 <= C(y_0) 2^(epsilon*2J),
       epsilon < 7-(1/2)log2(243/128)=6.537593748... .

   The constant may depend on the one original. This is the next
   required input.
   [[theory/models_computation/L11242_lift_index_and_useful_quotient/_index|L11242 supplies two useful quotient lifts with all integer indices paid]].
   If lambda_2 is the second minimum of the full rank-two source
   quotient and R_Z is the proved nearest-plane payer for the entire
   source-zero lattice, a sufficient bound is

       ||Q||_1 <= 371 sqrt(3J+2) sqrt(lambda_2^2+R_Z^2).

   The missing input is a cofinal upper bound on this metric at the
   displayed exponential rate. No cofinal primitivity assumption is
   needed to define the full quotient. A short nonzero coefficient
   vector or a nonzero source polynomial alone is still insufficient.
6. **Original-price consumer, author-proved conditional on step 5.**
   Write q^D L_Q(Y(X))=A X+115 B and

       F_Q(n)=A(115n+251)+36*115 B,
       g_F=gcd(115A,251A+36*115 B).

   The whole cleared quadratic has content
   (36*115*q^D)g_F. Its primitive pair is F_Q/g_F and its
   precision is at least 7(K+D)+2-v2(g_F). It is strictly smaller
   than that divisor if

       (y_0+1) C_D r^D ||Q||_1 < q^K odd(g_F)/9.

   Step 5 supplies this strict inequality for large J, because y_0
   is fixed and the coefficient-rate slack absorbs C_D. A nonzero
   ordinary integer cannot satisfy it. No bound is inferred by
   changing the finite realizing source between horizons.

This conditional construction would terminate only the specified native
binary language. The original source-credit task and the other native
ratios, full reset sums, nonunit endpoints, H1 tapes and universal
occurrence retain their separate implications. No new logarithmic-form
theorem has been used to supply step 5.

## Exact failures and the remaining repair

Products of two contact-J linear forms prove full rational image in
step 3, but an affine degree-d product factors as C^(d-1)L with C
a primitive zero-slope combination. Its constant value c is nonzero
and divisible by q^J. The whole original polynomial factors by
[(36q^D)c]^(d-1); after full primitive division its pair is just
the pair of L. Thus products alone give no extra affine precision.

The pure toric part of step 4 is also insufficient. Its first J
contact rows have determinant of absolute value |det H_J|. A pure
toric form of contact J therefore has zero formal and source image.
Both failures leave the mixed generators available; neither refutes
the useful-height input on that larger space.

There is no free final image saturation. At J=2 and word 0110110,
the normalized image q^D Q/R=A X+R B has an integer basis (B,A)

    (128,11807154548009), (0,17592186044416).

Its determinant is 2^51, while the necessary native congruence has
index q^(D+K)=2^49. An uncharged factor four remains. The exact
evidence of L11241 retains and recomputes this example.

The complete integer elimination is explicit in L11242. If B
is the entire 2J by J toric block, the omitted congruence index
divides the gcd D_B of its maximal minors, not a product of charges
for each inverse coordinate. The J=5 word 0010110111000101 has
D_B=3 and actual lift index three despite an odd Hankel determinant.
When D_B=1 an integral left inverse L gives the full graph
(-LCc,c), with monomial cost at most (371+2||LC||_(1 to 1))||c||_1.
Its remaining useful-vector height is not supplied by integrality.

The whole mixed lattice also gives a quotient construction without
assuming D_B=1. Its two independent affine images ensure one useful
evaluation at the same fixed source, and the metric pays both its
shape and the lift through the source-zero lattice. Seven retained
quotient examples, including the index-three word, produce fourteen
useful rows; all fail the strict contradiction price. This is a
finite source payment, not a cofinal useful-height theorem. Cramer's
J log J ceiling remains an inadequate upper bound, not a lower
obstruction to every useful row.

The
[[research/models_computation/source_arithmetic_tools/logarithms/lattice_scope|transverse lattice scope calculation]]
also distinguishes endpoint divisibility from membership in a linear
q-ary window lattice. All 37 retained lowered quadratic rows fail
that proposed membership while retaining their actual conductor.
The generic nonzero-integer lower bound therefore neither identifies
the two lattices nor retires the mixed quadratic attempt.

Exact retained rows through J=64 pass all complete native prices.
Their finite native sources vary, and their large original sizes
prevent a contradiction. These are displayed basis upper bounds, not
shortest-vector claims. On the fixed ceiling-3/2 source 7, two
nonzero affine images at K=32,64,128 vanish at the original while
a third is useful. That control forces useful coefficient rate at
least 1-(1/2)log2(3/2) asymptotically. Algebraic rank and the
lowering map hold there; the native quantitative margin is the
missing discriminant.

## A polynomial-image repair and its actual-source gap

[[theory/models_computation/L11243_integral_source_zero_division/_index|L11243 divides universal source zeros integrally]]
by q-pz, preserving the same D+1 endpoint variables and contact.
The operation stays inside the saturated formal quadratic image.
At most 2D divisions remove every universal factor, and one final
reconstruction pays the entire coefficient cost. For D=J+1,K=2J,
the resulting pigeonhole bound is

    ||Q||_1 <= B_J,
    B_J=6(J+1)(J+2)^2(4J+5)[12J(J+1)+1]^2.

The source polynomial is nonzero. The first D digits must contain
a one, but no Hankel hypothesis is needed for this existence result.
Leading cancellation can be lost, so the general quadratic original
price is required:

    P_Q(n)=(36q^D)^2 Q(Y(n)), g_Q=content(P_Q),
    precision >= 7(K+2D)+4-v2(g_Q),
    (y_0+1)^2 r^(2D)||Q||_1 < q^K odd(g_Q)/81.

This would contradict integrality only if the selected value at the
unchanged original were nonzero. The polynomial B_J has sufficient
rate slack, but actual nonvanishing remains open. At the positive
native original n=9195131161000615, a retained contact-four row
has nonzero source polynomial, no remaining universal factor, and
actual value zero. Four short general quadratic images on the
fixed ceiling-3/2 source 7 likewise vanish there. Neither image
survival nor a small coefficient norm can replace the useful guard.

One tested repair targets a whole family: require its source images
to have no common zero at the actual positive native y_0 and pay
the integer preimages. Requiring the once-divided universal-zero
image to have rank three is false; at J=4, word 0000100001000,
it has rank one and gcd X(268435456+7068946705X), whose roots
are nonpositive. The weaker positive-root guard is unrefuted by
6793 exact finite tests, but is not proved.

The adjacent-product reduction in L11243 restricts any common root
to the roots of two independent affine contact filters A and B.
It proves neither their positive-native exclusion nor their useful
integer height. A targeted rational-recurrence continuation probe
tests 3057 binary continuations and finds no positive B-root; it
does not cover every A-candidate or every word. Even a universal
common-root theorem would still need affordable preimages: the
polynomial bound above produces one surviving image, not a small
family with a prescribed gcd.

## A cofinally acquired useful family

[[theory/models_computation/L11244_cofinal_useful_contact_families/_index|L11244 gives an explicit useful family after a constant contact loss]].
Set D=J+1 and K=2J-1. For t with e_(t-1)=1 let
L_i=Y_i-e_(i-1)Y_t, i!=t, and use all products P_a=L_iL_j.
Their first K contact rows form a full-rank binary matrix C at every
normal H_J. The identities zL_i(phi)=L_i^-(phi) and
L_i^-(Y)=beta L_i(Y) implement one jet shift integrally.

Choose a fully integral right inverse CA=delta I. If S is the
nilpotent lower shift, the complete family

    F_a=delta P_a-sum_b(AC)_(b,a)P_b,
    G_a=delta L_i^-L_j-sum_b(ASC)_(b,a)P_b

has contact K and coefficient bound

    B=4[delta+max_a{norm1((AC)_a),norm1((ASC)_a)}].

Its common source zero set is exactly the boundary plane
span((1,0,...,0),(0,e_0,...,e_(D-1))), which no positive expanding
source meets. Thus some member is useful at the unchanged source.
L11244 acquires these families cofinally, even at odd normal blocks;
there is no additional product-rank or common-positive-root premise.
This refines the construction, not L11240's already proved abstract
source-image existence.

The **open metric** is B<=C(y_0)2^(epsilon K), with
epsilon<log2(128^2/243)=6.075187496..., or a weaker bound after
the actual primitive contents of useful members. The exact strict
price is

    81(y_0+1)^2 r^3 norm1(Q) < (128/r)^K odd(g_Q).

Odd normality removes binary image torsion, not all integer indices
or real coefficient costs. The odd-index-three nonperiodic fixture,
periodic inverses with unrefunded scalar cost, and the unchanged
ceiling-3/2 source constrain proposed metric repairs. Generic
Hadamard upper bounds retain K log K; this does not refute a better
source-conditioned bound.

[[theory/models_computation/L11245_sparse_native_source_separation/_index|L11245 supplies a separate bounded-support nonvanishing guard]].
For ternary coefficients and support at most twelve, contact K and
degree D with D+K>=32 guarantee usefulness under an infinite native
source. No such sparse family is acquired here, and its support bound
does not pay the dense quadratic metric.

The two main options are the full rank-two quotient metric in step 5
and the explicit family metric above. They need not be equivalent at
each finite horizon. Both retain source-dependent constants, positive
endpoint growth and the complete original content. Neither supplies
the selected ordinary/complementary tuple estimate, arbitrary H1
tapes, other native ratios, full reset terms or universal occurrence.

## Controls

The 3x-1 cycles through 5 and 17 have the opposite-sign fixed-point
chart and zero homogeneous expanding coordinate, so the positive
source acquisition argument fails. The 5x+1 cycles through 13 and
17 have full ratio 125/128<1 and periodic words. This says nothing
about arbitrary 5x+1 orbits. The total-floor 243/128 control uses a
larger digit alphabet, whose magnitudes must enter the lowering cost.

## Structured inverse obstruction and filtered repair

[[theory/models_computation/L11246_periodic_inverse_square_ideal/_index|L11246 refutes the unqualified first-power Hankel-pair transfer]]
by a periodic square-ideal family, also at odd-normal indices. Its finite
positive originals vary, and its period row remains separately useful.
[[theory/models_computation/L11247_commuting_filter_inverse_bound/_index|L11247 prices a complete inverse through a commuting unit filter]]
and proves a uniform rate for sparse periods with late defects. That
restricted class already has a cheaper linear period-row exclusion.
The [[research/models_computation/source_arithmetic_tools/logarithms/inverse_filters|rational-filter repair]]
retains an exact mean-energy counterexample and minimax witnesses, while
the cofinal source-conditioned radius and whole-image metric remain open.
