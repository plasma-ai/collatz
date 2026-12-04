---
name: research/models_computation/weak_proper_interpretations/arithmetic_continuations
desc: "Actual carry variance, literal readout-kernel identities and conditional expanding boundaries leave precise construction tests open."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T06:30:11Z
---

# research/models_computation/weak_proper_interpretations/arithmetic_continuations

[[research/models_computation/weak_proper_interpretations/_index|..]]

[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/evidence/_index|evidence/]]: Exact finite potential identities, arithmetic moment evaluator, periodic products and nonidempotent native dual witnesses.

***

## The construction that remains

The [[research/models_computation/weak_proper_interpretations/signed_affine_construction|whole-target sketch]] still seeks one set of actual affine digit maps and
four companion invariant sets proving every weak comparison. Properness of
W=L+Q(z), Q>=0, is automatic, but no such weak maps and sets are supplied.
The following results change which construction classes can remain live.

[[theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/_index|All finite subsequence degrees are excluded]] by a positive Walsh-degree
argument. This goes beyond any fixed degree test, while retaining joint
nilpotency as an essential algebraic hypothesis. The actual failure need
not be an odd edge.

[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/_index|Idempotent zero maps with N^3=0 are excluded in every dimension]], including
PSD readouts and arbitrary alternating P,N words. Three positive covariance
identities force every nonconstant odd binomial coefficient into the readout
kernel. The separate square-zero derivation preserves the distinction between
a literal kernel vector and its images under the digit maps.
[[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_index|Four different identities exclude N^4=0]],
with the same literal-kernel discipline and native starts at most 2047.

[[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_index|Strict carry cross-moment contraction excludes orthogonal maps]] in any
dimension. [[theory/models_computation/weak_proper_interpretations/L8302_three_dimensional_orthogonal_obstruction/_index|Every O(3) pair is excluded]] by that theorem and a direct reducible argument.
[[theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift/_index|Nonzero mean drift on the common fixed space is also excluded]] in every
dimension, without a strict-contraction hypothesis.
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|The balanced carry-martingale exclusion]]
covers every remaining finite-dimensional orthogonal pair, retaining the
initialized support even on peripheral covariance sections.

All these results are author-recorded. They restrict certificate formats;
they neither solve boundedness nor prove that a sufficient finite format
must exist. The earlier qualified finite-phase and feature-state bridges
are not premises of these arguments.

## Higher nilpotency and nonidempotent zero maps

The natural extension of the covariance hierarchy sets

    H_j=N^j s+N^(j-1)c_1,  1<=j<=r,  N^r=0,

and tries to force Q(H_r),...,Q(H_1) to zero by positive native identities,
using only already proved literal readout relations. It succeeds at r=2,3,4.
At r=4 the same r=3 weights do not extend: with P=I_4, N the size-four
nilpotent Jordan increment, s=e_1,c_0=e_2,c_1=e_4, the first identity's
residual is -9/2. Its negative-semidefinite relaxation also fails: take
P=0, the same N, s=e_4,c_0=c_1=0 and Q(x)=x_1^2. The weighted
source-minus-target readout is 79023/498634>0. Both are replayed with L8303.

These are counterexamples to reusing the weights, not to weak properness.
The fourth-power-zero theorem uses new lists of 335,324,293,282 native
starts. They force H4,H3,H2,H1 into the readout kernel in that order.
Its first list also fails the negative-semidefinite test at r=5: with
P=0, N the size-five Jordan increment, s the last coordinate vector,
c0=c1=0 and Q the square of the first coordinate, its covariance is
4153048176070803889851910817449/50478125301206868534347143399040>0.
The all-orders positive-identity mechanism remains unproved; increasing
the order does not follow by reusing a successful finite list.

Nonidempotent zero maps also remain open. Selected rank-two rational examples
fail full finite native comparisons; their [exact dual witnesses](evidence/_index.md)
are retained. In these three witnesses A_1=I+N is the size-three Jordan
unipotent matrix, A_0=((1,-1,0),(0,1/2,-1),(0,0,0)), s=0,
c_1=e_3 and c_0 is respectively e_2,-e_2,e_3. Positive sums of native
and PSD-direction inequalities give 0>=1 for each specified affine map,
for every PSD readout. These fixed examples do not classify the
nonidempotent branch.
A candidate must pass actual reached-space spectral comparison, then full
PSD native covariance, and finally the four invariant sets.

The nontriangular rotating family
A0=((1,-1,0),(0,a,-1),(a-1,1-a,0)), 0<a<1, with
A1=I+J3 and c1=e3, is
[[theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/_index|excluded for arbitrary seed, zero translation and PSD readout]].
Its two nonzero zero-map eigenvalues lie on the unit circle.
Three-bit periodic comparisons force the zero image into the
readout kernel, with a five-bit repair at a=2/3. Even weakness
then forces the whole readout to vanish. This family fails before
finite-window or invariant-set synthesis; it does not classify
other nonidempotent maps.

## Resonant orthogonal pairs

For the carry operator A of L8301, rho(A)=1 can occur already in dimension
four. Start from the five residue permutations

    R_0 e_r=e_(2r+1 mod5),  R_1 e_r=e_(2r mod5),

and restrict to the sum-zero subspace in the basis e_i-e_4, 0<=i<4.
Its positive metric is Q=I+J. The restrictions of the permutations
Z_h:e_r -> e_(2r+2h+1 mod5) satisfy

    R_b Z_h=Z_k R_e

on every reverse carry edge. The actual covariance sections are Z_h Q^(-1),
so they give an eigenvalue-one section for A. These identities, retained
in L8301's evidence, certify the exception independently of a failed rank
test. Conjugating by Q^(1/2) makes the pair Euclidean orthogonal and
transports the same nonzero covariance section. L8295's full native certificate excludes this fixed pair after lifting
back to five coordinates; it does not classify all exceptional pairs.

A tested repair separates coherent sections from their additive drift. For
each q in {5,7,11,13,17}, use states (h,r) reachable from (2,0), and for
each input b put

    e=(3b+h) mod2,  s=3r-h+2 mod q,
    (h',r')=(floor((3b+h)/2),(r-1+b)/2 mod q).

Ask whether rewards c_e[s]-c_b[r] that equal a potential difference
p(h',r')-p(h,r), with sum_r c_b[r]=0 for each b, can have c_1[0]!=0.
They cannot in these five finite systems. Exact signed row-space certificates
with supports 13,18,32,33,47 prove this, and are replayed in the evidence.
They do not prove that every peripheral representation is such a residue
model, nor that weak tails force a potential difference in every exceptional
case. The separate
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|balanced carry-martingale proof]]
excludes every finite-dimensional orthogonal pair without this residue
classification. Centering makes the exact native difference a martingale;
its one-sided bound forces zero rewards on the initialized support, even
with a peripheral section. An odd signed multiplication cycle then forces
the required odd drift to vanish. This all-dimensional result is
author-recorded and does not establish the potential-classification
assertion tested above.

## Parity-dependent gain

[[theory/models_computation/weak_proper_interpretations/L8300_isometric_arithmetic_boundary/_index|The Fourier-contracting arithmetic boundary]] gives the necessary inequality

    gain(B)+j-(1+sigma^2)o(B)log_2 3 >= -M.

The unresolved input is a suffix family or distribution with gain below its
parity climb cost. [[theory/models_computation/weak_proper_interpretations/L8304_fixed_cycle_gain_averaging/_index|Averaging the four points of one balanced rational cycle fails]]: every
period product in the exact example has nonzero fixed-axis drift and the
average gain is quadratic. A family varying the periods is outside that
counterexample. For a parity-biased distribution with parameter 3/4, its
residue weights are 3^o/4^j. Finite first tests give small primitive Fourier
coefficients, while the exact average primitive squared coefficient is
(1/4)(5/8)^(j-1). Indeed the two residues differing by 2^(j-1)
share their first j-1 parities and have opposite final parity. Their weight
difference has magnitude one half of the (j-1)-step residue weight.
Parseval on the odd frequencies therefore gives one quarter of the squared
weight sum, and parity bijectivity makes that sum (5/8)^(j-1).
That average does not bound the maximum Fourier coefficient or a
matrix-valued gain. No decorrelation estimate is proved here. The
native carry theorem bypasses this gap for its strict-contraction class.

## Expanding maps retain an arithmetic hypothesis

[[theory/models_computation/weak_proper_interpretations/L8305_expanding_fourier_boundary/_index|Explicit twisted Fourier decay and a positive Perron form]] provide a genuine
actual-offset lower bound. They force 1<rho<=2 for any surviving weak
format. The decay is not inferred from the ordinary spectral radius or
residue-span dimension, and the interval 1<rho<=2 remains open.

The rational pair

    A_0=((6/5,1/20),(1/20,11/10)),
    A_1=((11/10,1/20),(1/20,6/5))

fails its exact periodic test. For t the order of two modulo D, use the
t-bit block a(2^t-1)/D. Products for a=1 and a=3 have equal
determinants but trace differences -12121/400000 at denominator 31 and
-28037/10000000 at denominator 17. The products are positive, so their
Perron rates differ, and every positive actual prefix sees them. Multiplication
by three runs through a cycle of nonzero residues, so weak comparisons would
force equality of rates throughout that cycle. This excludes this pair for
positive seed and zero translations. The denominator-11 comparison is equal
because multiplication by three merely rotates its binary period; that
equality supplies no conformal rigidity.

An observability qualification cannot be dropped. Let
X(n)=2^L(n)e_(n mod3), with digit maps twice the residue permutations, and
read only its residue-zero coordinate squared. The fair moment radius is
four, with a positive definite Perron form, but q(3m+1)=0 for every m.
Thus an arithmetic lower bound fails without comparability of the readout
to that form. The [exact carry evaluator](evidence/_index.md) retains the
actual top prefix and checks this example, without residue blindness.

The missing all-length implication from periodic rates to a common conformal
layer with the required quantitative product bounds remains unknown. A
finite successful filter cannot supply it.

[[theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction/_index|Compact normalized quotients give a different conditional exclusion]],
including singular semigroups, with an explicit full-source upper
bound, zero normalized fair exponent and comparable readout. A
persistent leading-prefix interval replaces an arithmetic lower
estimate on a fixed class. The
[[research/models_computation/weak_proper_interpretations/necklace_boundaries|necklace-boundary analysis]] preserves counterexamples to inferring
these hypotheses from odd-period rates or ordinary observability.

The [[research/models_computation/weak_proper_interpretations/tilted_segments/_index|tilted finite-segment argument]]
gives a different conditional test. Cesaro normality of every fixed binary
block bounds the tilted expected log operator norm from above by its fair
exponent; no mixing or equality of exponents is needed for that direction.
An elementary arithmetic-window count and uniform positive-cone contraction
supply the far-end estimate for strictly positive matrices with a
comparable readout. For signed matrices the actual arithmetic readout can
vanish despite cyclic observability. That lower bound and tilted block
normality are separate open inputs. Local block laws also fail to control
the proposed critical second moments.

## Integrality and scope

All comparisons and covariances use actual finite numerals, initialized by
the same leading state. Every properness contradiction is a contradiction
for a proposed value on finite native segments. No family of growing starts
is called a divergent trajectory. Native 3x-1 and 5x+1 targets change the
identities; bounded cycles are allowed, and no divergence assertion for
either control is made.
