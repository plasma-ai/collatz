---
name: research/models_computation/weak_proper_interpretations/reduced_construction
desc: "Canonical weakness as joint-state positivity, with exact dimension tests and the limits of finite fits and averages."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/reduced_construction

***

## Finite construction to solve

Use row states z(n)=alpha A_b(n), with A_0=F,A_1=T. A linear readout is
W=z beta; a quadratic readout W=zHz^T is a linear series on the symmetric
square. Unlike the column convention of
[[research/models_computation/weak_proper_interpretations/matrix_construction|the mixed-rule matrix note]], products here
are written in the actual most-significant-first reading order on a row.
Transpose every digit matrix when transferring a particular representation.

[[theory/models_computation/weak_proper_interpretations/L5326_reduced_joint_carry_system/_index|The exact joint recursion]] keeps z(m),z(3m),z(3m+1),z(3m+2).
For a d-dimensional linear series it has 4d coordinates. For a quadratic
readout on d coordinates it instead has 4h coordinates, h=d(d+1)/2.
The two weak differences are linear functionals on this reachable system.
The closed reachable conic hull proves the abstract cone equivalence, but
no theorem makes it polyhedral or finitely describable.

The exact rank examples in L5326 have dimensions 12,24,40 for original
dimensions 2,3,4. In particular ten rays cannot contain the indicated
two-coordinate model's reachable quadratic states. Special parameter
strata can have smaller rank, and nonpolyhedral cones remain available.

## Quadratic readout and properness

[[theory/models_computation/weak_proper_interpretations/L5315_block_norm_properness/_index|A finite block Gram certificate]] gives uniform properness
in a second form G; the observed form H need not increase on every digit.
For row states its inequalities are A_u G A_u^T>=lambda G. This is the
transpose of the displayed column-state criterion. Weakness still requires
both joint functionals to be nonnegative on every reachable state.

[[theory/models_computation/weak_proper_interpretations/L5325_frozen_quadratic_readout_obstruction/_index|Two fixed rational four-coordinate pairs admit no positive H]]
even for the finite window m<=128. Their exact nonnegative separation
identities disprove a readout-only repair. Unsuccessful local changes to
the matrices and H are not an infeasibility theorem. A new pair must face
the exact finite comparisons and the infinite cone obligation together.
[[theory/models_computation/weak_proper_interpretations/L5337_signed_quadratic_algebra_obstruction/_index|The quadratic algebra theorem]] excludes every full-algebra
pair with positive definite readout, and every two-state pair with nonreal
odd-digit eigenvalues. These are universal exclusions beyond the fixed
examples; reducible algebras and other readouts are not classified.

## Dyadic sums are only necessary

Define S(N)=sum_(2^N<=n<2^(N+1)) W(n). Adding the even and odd weak
comparisons for 2^(N-1)<=m<2^N gives, for N>=1,

    S(N)>=S(N-1)+sum_(2^(N-1)<=m<2^N) W(3m+2).

For the joint linear system, the latter sum is obtained by applying the
sum of its two transition matrices repeatedly to J(1). This is an exact
finite-matrix expression, not proof of its nonnegativity at every N.
Even a proof of all these averaged inequalities need not prove the
individual reachable inequalities. Constant W obeys the averaged equality
and is not proper; the corresponding exponent-zero drift is exactly one.

## Finite observables and representation barriers

[[theory/models_computation/weak_proper_interpretations/L5323_finite_observation_obstruction/_index|The finite-observation obstruction]] assumes factorization
through length, fixed leading and trailing windows and finitely many
initial parity runs. It does not exclude exact n^c factors or arbitrary
weighted automata. [[theory/models_computation/weak_proper_interpretations/L5333_quasipolynomial_value_obstruction/_index|The quasipolynomial argument]] separately
handles a specified exact arithmetic-value class.

Long periods in rational two-adic targets arising from iterated valuations
do not by themselves prove that a weighted automaton cannot compute an
adequate value. The missing input is an exact rank or distinguishability
lower bound for a specified input/output model. Numerical Hankel singular
values are not exact ranks and do not exclude all finite dimensions.
No continuation depends on that unproved automata barrier.

The underlying arithmetic is exact. In coordinates u=n+1 the shortcut
map is u->3u/2 for even u and u->(u+1)/2 for odd u. For odd positive Y,
put k=nu_2(3Y+1). Starting at 2Y, the orbit reaches 3Y, then
(3Y+1)/2, then makes k-1 even increases to the odd integer

    Y'=3^(k-1)(3Y+1)/2^k.

Thus nu_2(3Y+1)=nu_2(Y+1/3), and

    nu_2(Y'+1)=nu_2(Y-tau_k)-k,
    tau_k=-(3^(k-1)+2^k)/3^k.

Both identities follow by multiplying by the odd unit 3^k and expanding
the numerator. They concern congruences of actual finite integers. The
changing rational targets supply no finite-dimensional automaton lower
bound without the additional argument just identified.

[[theory/models_computation/weak_proper_interpretations/L5324_reduced_subsequence_degree_five_obstruction/_index|Reduced subsequence duals]] use the necessary sign of the
leading all-zero coefficient. A finite constraint W(n)>=|b(n)| after
setting W(1)=0 is not justified by properness: binomial(|b(n)|,2) defeats
it at n=2. The all-degree reduced exclusion remains an open problem.

## Next construction link

The L5327 nonnegative carry criterion is impossible by
[[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_index|L5335]].
The joint comparison formulation survives. Real min-plus, including
sparse and algebraic tuples, is excluded by
[[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|L5342]].
The [[theory/models_computation/weak_proper_interpretations/L5346_counter_joint_state_criterion/_index|length-clock counter criterion]]
retains the four actual rows and adds an exact four-state length control.

A certificate in that format would be one choice of mixed counter maps
and invariant sets on which the odd slack is nonnegative. Properness and
the even comparison have structural proofs in this format, but no floored
min/max choice exists: [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]]
excludes them all. The
[[research/models_computation/weak_proper_interpretations/counter_construction|construction note]]
keeps the failed fits, their exact integer counterexamples, and the tested
zero-credit repair.
