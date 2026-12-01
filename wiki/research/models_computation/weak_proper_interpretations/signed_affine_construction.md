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
