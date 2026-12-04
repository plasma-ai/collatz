---
name: research/models_computation/weak_proper_interpretations/signed_affine_construction
desc: "Signed affine states make properness structural; the construction is excluded through dimension three, and the four comparison invariants and full odd slack remain open from dimension four."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-01T02:13:10Z
---

# research/models_computation/weak_proper_interpretations/signed_affine_construction

## Whole-target sketch

The target is
[[theory/spine_potential/L529_no_divergent_orbit/_index|boundedness of every positive integer shortcut orbit]].
[[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|The canonical consumer]]
proves it from a uniformly proper finite value weak on every actual edge
n>=2, treating the 1,2 tail separately. Class-free existence is equivalent
to boundedness by maximum future length. For the specified finite affine
format, necessity is unknown; no strictly weaker keystone status is claimed.

## Signed affine maps and a nonnegative quadratic readout

The different proper class tested here is

    z(1)=s in R^d,  z(2m+b)=G_b(z(m))=A_b z(m)+c_b,
    W(n)=L(n)+||z(n)||^2.

Every such value is uniformly proper, independently of the maps. Its state
updates are ordinary affine linear algebra; squared readouts are not
min/max additive counters. Homogenization plus a symmetric square makes W
a finite signed real linear series. The quadratic form on the homogenized
state is semidefinite and the length coordinate is separate. No extension
of L5337's positive-definite full-algebra result is assumed.

The exact four-row criterion is retained. Set

    q(m)=(z(m),z(3m),z(3m+1),z(3m+2))=(a,b,c,d),
    delta(m)=(L(3m)-L(m),L(3m+1)-L(m),L(3m+2)-L(m)).

The length states are 111,112,122,222 and the maps are

    H_0(a,b,c,d)=(G_0 a,G_0 b,G_1 b,G_0 c),
    H_1(a,b,c,d)=(G_1 a,G_1 c,G_0 d,G_1 d),
    D_0(u,v,w)=(u,u,v), D_1(u,v,w)=(v,w,w).

Four sets I_delta must contain the actual initial tuple
(s,G_1 s,G_0 G_0 s,G_1 G_0 s) in I_122, be closed under these maps, and imply

    1+||G_0 a||^2-||a||^2 >= 0,
    1-delta_2+||G_1 a||^2-||d||^2 >= 0.

Those statements would prove all even and odd comparisons, respectively.
Finite unions of semialgebraic sets are one concrete certificate language.
An invariant cone on the quadratic lift is another. Neither certificate is
constructed here. Choosing maps and proving all four actual-row conditions
is the exact remaining gap, not a stand-in involving independent rows.

[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_index|L13518 excludes every start and every pair of maps in dimensions one, two and three]]:
there the value rises at some integer, so no four sets exist. The gap is
in dimension four and higher.


## Exact failures and the surviving boundary

[[theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure/_index|A retained rational model]] has structural properness and
passes 43 comparisons: 41 native edges and the two actual finite segments
27->445 in 23 steps and 41->167 in 25 steps. It fails 20->10 and a large
all-ones odd edge. Fitting selected comparisons can move failure to an
unselected edge. Its exact odd matrix-power contraction gives a structural
reason to reject it before invariant synthesis.

[[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|The bounded-odd and translation-drift theorem]] removes any
odd map with a bounded orbit of the actual initialization, and every
translation odd map whose zero linear part is invertible on the drift's
cyclic space. Its necessary norms ||F^j v||^2 are constant for j>=1,
and inner products <v,F^j v> are constant for j>=2. The invertibility
hypothesis is essential for running these equalities backward.

The explicit singular map F(a,b,c)=(a+c,-b+c,0), G1(z)=z+(0,0,1),
s=0 passes every leading-tail condition, even weakness and properness,
yet fails 3->5 with slack -1. Lower-order odd slack is indispensable.
[[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|Nilpotent and finite-period transfers]] and
[[theory/models_computation/weak_proper_interpretations/L8285_period_three_covariance_obstruction/_index|the period-three covariance certificate]] exclude nilpotent
zero maps and translation models with F^(q+1)=F for q=1,2,3,4.
For q=1,2,4 the transfer excludes every proper readout of (L,z); for
q=3 the theorem is specific to the quadratic readout.

All these are author statements. The covariance replay is exact and
solver-free, but the feature-to-state bridge and its whole-statement use
have not received independent examination. They do not extend the
positive-definite homogeneous theorem L5337 to an affine, semidefinite,
length-augmented representation without proof.

## Tested repairs and next construction input

The [[research/models_computation/weak_proper_interpretations/affine_search/_index|retained discovery tools]]
test complete windows through n=64 with necessary long-ones inequalities
through m=48. Translation, expanding and singular mixed-mode parameter
families yielded no successful certificate in their finite searches. Local
solver failure supplies no exact infeasibility theorem.

For an odd affine map with a simple dominant real eigenvalue |mu|>1,
write its homogenized left eigenvector as ell. Actual long-ones suffixes
give the necessary comparison

    |ell z_tilde(3m+2)| <= |mu ell z_tilde(m)|, m>=1.

Only the dominant exponential term gives this filter; the full edge
comparison still needs the length term and lower modes. Nontranslation
critical Jordan maps require their own polynomial-leading comparison.
The immediate construction task is a rational or algebraic map outside
the excluded families, satisfying complete finite windows and these
necessary tail filters, followed by all four invariant sets above.
No feasible map or invariant sets are supplied. Finite unions of
semialgebraic sets or an invariant cone on the quadratic lift are explicit
languages for the remaining certificate, not established solutions.

The critical class has a further exact boundary.
[[theory/models_computation/weak_proper_interpretations/L8287_binary_subsequence_degree_four_obstruction/_index|Subsequence states through degree four]]
cannot supply this quadratic readout, even if only the native odd
comparisons are imposed. Positive rational covariance identities force
the leading long-ones profile to be constant; sixteen weighted scalar
comparisons then contradict the next coefficient. The result applies in
particular when the homogeneous digit maps are I+N_b and every product
of five N-matrices vanishes. Its proof avoids assumptions about the
binary digit statistics of powers of three. [[theory/models_computation/weak_proper_interpretations/L8299_jointly_nilpotent_all_degree_obstruction/_index|The all-degree exclusion]] removes every finite subsequence degree by a
different endpoint-moment argument. Its conclusion is failure of some
native edge, which need not be odd. Individual unipotence does not imply
joint nilpotency, and other critical affine maps remain open.

The singular repair also has a dimension-independent boundary.
[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_index|A unipotent odd linear part and rank-one zero linear part]]
cannot supply the quadratic format, without joint triangularity or an
aligned image assumption. An initialized carry and an explicitly visible
suffix allow periodic-block growth to be compared despite singularity.
The resulting polynomial identity forces the zero image to be fixed by
the odd linear part. A transfer preserving the actual first-zero prefix
then closes the remaining translation case. This removes a tested
singular construction route; zero maps of higher rank and nonunipotent
odd maps still need their own construction or argument.

In dimension two,
[[theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/_index|every unipotent odd linear part is excluded]],
with no rank restriction on the zero map. The mixing case reduces to one
exceptional matrix pair, rejected by a five-bit block transition. The
triangular case forces the odd drift onto a fixed point or a two-cycle,
where an explicit state change reduces to the translation theorem.
Thus a unipotent construction in this quadratic format requires at least
three state dimensions and zero rank at least two. This is a necessary
boundary, not a feasible construction or a solution of the four-row gap.

The higher-rank projection test is also resolved under an explicit
odd-orbit hypothesis.
[[theory/models_computation/weak_proper_interpretations/L8290_cyclic_odd_idempotent_obstruction/_index|An idempotent zero linear part cannot coexist with maximal odd polynomial degree]].
If (J-I)^(d-1)c1 is nonzero, the actual odd orbit spans the state space.
That supplies singular spectral visibility, while adjacent block radii
force a constant characteristic polynomial. A reset of rank below d
then has insufficient polynomial degree on an actual native comparison.
The rank-versus-degree conclusion still requires maximal odd degree;
zero matrices that are not idempotent require a separate spectral argument.

There is a sharper visibility statement for the reached space.
[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_index|Unipotent odd updates force both modulo-three prefix spans zero and one to equal the whole reached span]].
The residue-two span may be smaller, but contains every mixed block's
image. Explicit carry suffixes therefore give periodic spectral transfer
on that reached span even for singular zero maps and lower-degree odd
orbits. This visibility input does not by itself compare the odd degree with the
reset rank. The exact covariance hierarchy below handles nilpotency orders
through four without a visibility hypothesis; higher orders remain open.

A lower-degree instance is also closed:
[[theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/_index|three-dimensional idempotent zero maps with a rank-one odd shear and quadratic odd growth]].
After exact normalization, eight parameter-independent features cover
the remaining family. Twenty-eight positive rational native-edge
weights remove its two quadratic features from any positive semidefinite
readout; a transfer preserving the initial 10 then contradicts properness.
The complementary zero-drift case is included in
[[theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/_index|the three-dimensional square-zero shear exclusion]].
Its scalar squared tails force a constant coordinate after the first
zero. On that actual invariant affine hull the odd map is a translation,
so the common-prefix transfer applies even if the initial all-ones
states lie outside it.

The size-three odd Jordan block is covered as well by
[[theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/_index|the full three-dimensional unipotent projection exclusion]].
Constant periodic trace forces the last coordinate to reset. Keeping
the initial one run in the remaining coordinate formula makes two
explicit numeral families incompatible with the scalar tail inequalities.
The dimension-independent
[[theory/models_computation/weak_proper_interpretations/L8303_projection_cube_zero_obstruction/_index|cube-zero projection exclusion]] also removes every dimension when
(A_1-I)^3=0, even for a PSD readout. It uses three positive native
covariance identities, with only literal readout-kernel substitutions.
The same weights fail at order four; their reuse is not a justified
induction. Different exact weights give the
[[theory/models_computation/weak_proper_interpretations/L8308_projection_fourth_power_zero_obstruction/_index|fourth-power-zero projection exclusion]],
again in every dimension and for arbitrary PSD readouts. Four positive
native identities force the four odd binomial coefficients into the
readout kernel, using starts at most 2047. Those weights have a positive
covariance on an explicit size-five example. Nilpotency orders above four
with an idempotent zero map, and general nonidempotent zero maps, remain
open. No all-order induction is supplied.

The nontriangular family with zero map
((1,-1,0),(0,a,-1),(a-1,1-a,0)), 0<a<1, odd map I+J3
and c1=e3 is
[[theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/_index|excluded for every PSD readout and arbitrary affine initialization]].
Its exact periodic obstruction includes the exceptional parameter
a=2/3. Varying the zero translation or the readout rank does not
repair this family; other nonidempotent maps remain open.

The other critical and expanding branches have separate exact filters.
[[theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/_index|Orthogonal affine obstructions]]
exclude commuting pairs, all pairs in dimension at most two, and three
specified higher-dimensional pairs by full native covariance certificates.
The [[theory/models_computation/weak_proper_interpretations/L8296_complement_tail_shared_drift/_index|five-dimensional complement-tail counterexample]]
shows that a shared fixed drift cannot be inferred from the leading
complement-tail inequalities alone. The full native inequalities exclude that fixed pair.
[[theory/models_computation/weak_proper_interpretations/L8301_native_carry_variance_obstruction/_index|The native carry-variance theorem]] excludes every pair with strict
cross-moment contraction, and
[[theory/models_computation/weak_proper_interpretations/L8302_three_dimensional_orthogonal_obstruction/_index|the O(3) classification]] excludes all pairs in dimension three.
[[theory/models_computation/weak_proper_interpretations/L8306_common_fixed_mean_drift/_index|Nonzero mean translation on the common fixed space]] is excluded in every
dimension. An exact dimension-four peripheral section shows that strict contraction
cannot simply be assumed beyond dimension three. The
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|balanced carry-martingale argument]]
excludes these exceptional pairs in every finite dimension as well. Its
initialized covariance support lemma makes every centered carry reward
vanish, and a signed multiplication-by-three cycle contradicts nonzero odd
drift. This is an author proof; the construction must leave the orthogonal
class, whose peripheral sections remain valid counterexamples to strict
contraction.

[[theory/models_computation/weak_proper_interpretations/L8297_periodic_transport_and_phases/_index|Actual periodic transport and residue phases]]
retain the prefix needed to expose a spectral mode. Equality follows on
combined block/phase cycles, with residue blindness an additional condition.
[[theory/models_computation/weak_proper_interpretations/L8298_uniform_expansion_reduction/_index|Uniform expansion and conformal-layer reduction]]
exclude or reduce the format under quantitative bounds on products and
all-ones source states. A common conformal layer with no such bounds is
insufficient for the retained argument. The
[[research/models_computation/weak_proper_interpretations/affine_growth_boundaries|growth-boundary sketch]]
states the exact surviving rigidity, phase and orthogonal gaps, including
the limits of the finite weighted-permutation test.
[[theory/models_computation/weak_proper_interpretations/L8305_expanding_fourier_boundary/_index|The explicit Fourier-boundary theorem]] supplies the arithmetic lower
bound under its separate decay and observability hypotheses, forcing its
Perron radius into 1<rho<=2. It does not establish those hypotheses for
every expanding pair. The
[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|arithmetic continuation page]] retains the tested repairs, exact
counterexamples and remaining construction inputs.

[[theory/models_computation/weak_proper_interpretations/L8310_compact_normalized_prefix_obstruction/_index|A compact normalized irreducible quotient]] is also excluded when
the full source has the stated exponential-polynomial upper bound,
the normalized fair exponent is zero and the actual readout
dominates that quotient. Singular maps are allowed. These
hypotheses are not consequences of the presently held periodic
filters: the
[[research/models_computation/weak_proper_interpretations/necklace_boundaries|odd-period padding and readout counterexamples]] keep the general
expanding branch open. Zero fair exponent alone also does not
imply polynomial bounds on all products.

[[theory/models_computation/weak_proper_interpretations/L8311_cyclic_phase_rate_rigidity/_index|Common cyclic weighted-permutation linear pairs]] are excluded
in every dimension with arbitrary nonzero real signed weights,
arbitrary seed and a positive-definite quadratic readout. Their
actual support supplies visibility, and phase-compatible even
periods yield a sparse digit-count rigidity argument. This uses
no normality input. Different digit permutations, affine
translations and singular readouts remain outside that result;
general matrix products lack its additive phase-count formula.

An attempted semidefinite completion by finitely many directional cuts
fails for the exact reason in [[theory/models_computation/weak_proper_interpretations/L8286_finite_psd_direction_counterexample/_index|the constant-value escape]].
The period-three proof instead uses a positive covariance identity and the
full positive semidefinite form. Further direction sampling alone cannot
repair that step.

## Integrality and controls

All four rows come from the same maps, actual leading state, and finite
integer m. Independently chosen comparison rows or 2-adic tails do not
satisfy the consumer. Equality-transfer pumps may change the represented
integer, so they prove a format obstruction without a divergent native
orbit. A constant value is weak on each bounded 3x-1 or 5x+1 cycle.
No finite growing prefix is used to claim 5x+1 divergence.
