---
name: research/models_computation/non_well_founded_loop_exclusion
desc: |
  Excluding exact mixed-base rewrite loops without a well-founded domain.
  Finite signed max-plus certificates with a uniform dynamic margin,
  nonnegative accumulators and total-order interpretations are obstructed;
  the positive-state nonnegative matrix class is excluded in dimensions
  one and two, while higher-dimensional constructions remain open.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-01T02:13:10Z
---

# research/models_computation/non_well_founded_loop_exclusion

[[research/models_computation/_index|..]]

[[research/models_computation/non_well_founded_loop_exclusion/cone_interpretations|cone_interpretations]]: Semidefinite loop interpretations, the limits of component arguments, and a critical face obstruction.

[[research/models_computation/non_well_founded_loop_exclusion/construction_tests/_index|construction_tests/]]: Exact finite scopes, rational witnesses and unresolved cases for cone and integer-prefix interpretation repairs.

[[research/models_computation/non_well_founded_loop_exclusion/coupling_interfaces|coupling_interfaces]]: Exact component interfaces, growth tests, and the continuous failure of a positive two-state phase construction.

[[research/models_computation/non_well_founded_loop_exclusion/evidence/_index|evidence/]]: Exact finite probes, 1800 coupled and 90 other general-output completions, 48 accumulator completions, and four literal positive-integer control loops.

[[research/models_computation/non_well_founded_loop_exclusion/finite_word_rows|finite_word_rows]]: Finite integer row comparisons, exact negative-cycle tails, and a control that defeats the row-only relaxation.

[[research/models_computation/non_well_founded_loop_exclusion/periodic_rigidity|periodic_rigidity]]: Periodic integer comparisons constrain binary growth, but odd periods miss finite phases; local additive weights admit a complete rigidity proof.

[[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|reducible_couplings]]: Observable carry slack, the contracting-remainder obstruction, and the remaining critical coupled components.

[[research/models_computation/non_well_founded_loop_exclusion/signed_arctic_reading/_index|signed_arctic_reading/]]: Focused reading of dependent parity smoothing and the signed max-plus scalar obstruction.

[[research/models_computation/non_well_founded_loop_exclusion/sparse_supports/_index|sparse_supports/]]: Exact sparse-support tests and the scope of a direct rectangular transfer beside the general measure/reset obstruction.

[[research/models_computation/non_well_founded_loop_exclusion/typed_prefix_heights|typed_prefix_heights]]: Signed heights over exact integer prefixes permit shrinking margins, but rational and proper rational residue costs are obstructed.

***

The target is that every positive integer cycle of
T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n contains 1.
The argument below seeks an order that forbids a finite rewrite loop;
infinite descending chains in the interpretation are permitted.
The target remains open. All arguments and checks here are author-recorded.

## Exact loop transfer

Use the literal mixed-base rules of
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule's mixed binary-ternary construction]]:

    D: fR -> R, tR -> 2R;
    A: f0 -> 0f, f1 -> 0t, f2 -> 1f,
       t0 -> 1t, t1 -> 2f, t2 -> 2t;
    B: L0 -> Lt, L1 -> Lff, L2 -> Lft.

Read digits from left to right, starting with L=1: f(x)=2x,
t(x)=2x+1, and d(x)=3x+d for ternary digits d. R leaves the value unchanged.
The canonical numeral c(n) is L, the binary digits below n's leading 1,
and R. In particular c(1)=LR is irreducible.

For even n>=2, the first dynamic rule sends c(n) to c(T(n)).
For odd n>=3, replace the last t by the ternary digit 2, push that digit
left using A, and apply B at L. Each A rule is the affine identity
3b+d=2d'+b'; each B rule preserves the leading-unit value. The result is
pure binary with value T(n), hence equals c(T(n)). This is a finite exact
derivation. Composing around a nonterminal integer cycle returns to the
same canonical string.

The auxiliary rules terminate: order first by the number of ternary digits
and then by the number of binary-before-ternary pairs. A decreases the
second count; B decreases the first. A loop in a canonical block must
therefore contain a dynamic rule. The numerical value increases at every
odd dynamic step and decreases at every even dynamic step, so any loop
contains both. This also explains why either dynamic rule alone may be
required strict if the other is weak.

Integrality enters through the finite canonical numeral and its leading
unit. No finite positive numeral is supplied by an arbitrary rational
fixed word or by a periodic 2-adic itinerary.

## Soundness and the remaining construction

Suppose every reachable canonical block has a value in a set carrying a
preorder and an irreflexive strict relation. Require a weak-strict-weak
chain to imply strict comparison of its endpoints. Require weak descent
for A/B and contextual validity of the comparisons; require strict
descent for both dynamic rules, or one strict and the other weak.
The finite loop above would give a value strictly greater than itself.
Well-foundedness is not needed for this contradiction.

For a checkable max-plus class, assign affine maps over the real numbers
with -infinity adjoined to all digits and R, and a vector to L. Require
the first coordinate of L to be finite and each map to preserve that
condition, for example through a finite first diagonal entry or a finite
first constant. Compare the A composites entrywise and the B values at L
componentwise. Compare the first rows of dynamic composites strictly,
where equal -infinity entries are permitted. Since the right scalar is
finite, some finite maximizing term gives actual strict scalar descent.
All suffix maps preserve weak comparison. Dynamic rules occur next to R
and require no further strict propagation through a suffix.

This drops the lower bound used for well-foundedness in
[[../library/koprowski_waldmann_2009_max_plus_tree_automata_termination/_index|Koprowski and Waldmann's arctic termination method, Remark 8.5]].
It aims only at loop exclusion. The stated finite max-plus inequalities
nevertheless give a uniform positive dynamic margin. Binary values grow
at most linearly in digit length, so a successful certificate with both
rules strict would also bound the length of every terminating trajectory
by a constant times the starting binary length plus a constant. This is an
additional consequence to prove through the certificate, not evidence of
strict logical strength over the cycle target.

The missing link is an ordinary real construction with an invariant domain
and valid contextual inequalities whose strict margins may shrink, or an
order outside the scalar classes treated here. The finite max-plus
coefficient construction is excluded by the uniform-drop obstruction below.
The soundness implication is complete; the remaining construction is not.
Its existence would imply the whole cycle target, so it is not a strictly
weaker sufficient subproblem.

The [[research/models_computation/non_well_founded_loop_exclusion/finite_word_rows|finite-word row filter]]
keeps exact positive-integer offsets, but admits a native sign control when
the carry and boundary conditions are omitted. The
[[research/models_computation/non_well_founded_loop_exclusion/cone_interpretations|semidefinite replacement]]
permits signed correlations; its critical two-by-two face family is
excluded, while the full cone construction remains open.

The [[research/models_computation/non_well_founded_loop_exclusion/typed_prefix_heights|typed prefix-height construction]]
keeps the actual integer prefix and permits signed, size-dependent costs
with shrinking margins. L5384 excludes rational costs and universally
strict proper rational costs with a finite residue phase. The construction
still has no supplier outside those classes. L5385 closes a signed affine
repair of one fixed semidefinite phase, and L5386 shows that decaying
modulo-three corrections cannot make a concrete transient-growth height
strict on a cycle. These are scoped construction obstructions; they do
not settle existence of an interpretation in the unrestricted frame.

A calibration distinguishes this loop criterion from termination. Keep
A/B and replace the dynamic rules by R -> 1R. Assign every digit the
scalar translation by -1/4, assign R the identity, and give L value 0.
Every A rule is equality, B is weak, and the dynamic rule decreases by
1/4. The corresponding positive integer map is n -> 3n+1, whose orbits
diverge. The certificate excludes finite loops while permitting those
infinite descending rewrite sequences.

[[theory/models_computation/non_well_founded_loop_exclusion/L5352_arctic_coefficient_bound/_index|L5352 gives a concrete cost of the uniform max-plus margin]].
The trajectory from 63728127 to 1 has 235 even and 357 odd steps. If all
finite coefficients have absolute value at most B, and the respective
step margins are delta_e and delta_o, then

    235 delta_e + 357 delta_o <= 29 B.

Thus integer coefficient searches with both rules strict need a weight
of absolute value at least 21, independently of dimension. With only the
even or only the odd rule strict, the corresponding bounds are 9 and 13.
Boxes below these bounds cannot decide whether a larger dimension repairs
the construction. There is no known upper bound making a bounded search
exhaustive.

## Exact obstructions and surviving cases

On a totally ordered prefix domain, both dynamic rules cannot be strict.
Write a for L and q=F(a). Strict fR forces R(q)>R(a), hence q>a.
Monotonicity gives R(T(q))>=R(T(a)), whereas tR followed by L2->Lft
requires R(T(a))>R(T(q)). This contradiction uses the leading unit and
does not cover arbitrary vector partial orders.

[[theory/models_computation/non_well_founded_loop_exclusion/L5350_affine_arctic_dimension_obstruction/_index|L5350 excludes affine max-plus scalar-output interpretations in dimensions at most three]],
including sparse signed coefficients, restricted reachable domains, and
either one-strict-rule variant. Its prefix/suffix factorization produces
a graph coloring; the affine constant is excluded at each selected cell
by a same-suffix orbit comparison. The retained finite graph requires
four coordinates. No nonnegative-weight or spectral hypothesis enters.

The graph argument itself leaves dimensions at least four outside its
scope. A four-coloring of its finite comparison graph is not an
interpretation. Pointwise strict max-plus scalar values with irrational
weights and no uniform margin also remain outside the following theorem.
Neither graph coloring nor the max-plus theorem obstructs ordinary
sum-product arithmetic: the finite real probe below is an explicit
distinction.

[[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_index|L5355 excludes every finite max-plus scalar automaton with a uniform positive drop on either parity]],
allowing arbitrary signed real weights, affine coordinates and sparse
supports. A finite AZ coefficient certificate always supplies that margin.
The proof adds a common constant to transition weights only to apply a
nonnegative support-rate comparison, then subtracts the resulting word-length
term. It applies the dynamical inequality to the original signed value.

[[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354 supplies the biased-parity block mixing used in that comparison]].
Adjacent parity swaps give exact residue translations; an interval energy
removes a translation that may depend on the early odd count. The argument
matches the source and endpoint suffixes and selects a minimum support
rate. An expanding integer segment contradicts a nonnegative rate; a
contracting one contradicts a negative rate. Uniform strictness also
excludes rate zero. These are author-recorded arguments, without
independent review.

The earlier
[[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_index|nonnegative arctic deletion obstruction]]
and
[[theory/models_computation/guarded_mod8/L1207_natural_live_rule_removal_obstruction/_index|natural-matrix live-rule obstruction]]
have different support, positivity and deletion hypotheses. They are
comparisons, not premises of L5350. Likewise,
[[theory/g2_divergence/L1310_exit_deletion_automaton_mask/_index|the residual automaton mask]]
explains why a value after rule deletion needs its own transfer argument;
it supplies no certificate for this undeleted system.

The signed affine certificate over the natural numbers, strict in its
constant, is closed in every dimension.
[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_index|L13517 shows that a weak assignment has equal constants on the two sides of every rule]],
for natural matrices, rows and vectors of any size and integer
constants of any sign on the first coordinate. This is a class with
signed affine constants, which the trace reduction below leaves aside,
and it includes right markers that read the natural coordinates. The
argument is author-recorded and has one adversarial reading on record;
it goes through the proofs of L1202 and L1205 and uses L5354 as stated,
and dimensions two, three and four also have direct proofs by finite
orbit segments. What remains for a certificate lies outside that
format: strictness carried by a row and required only at the states
reached, as in the positive class of the last section from dimension
three; entries that are not integers; negative entries off the first
row; cones that are not the natural orthant; nonlinear maps; and
max-plus values with no uniform margin.

## Ordinary real carry representations

Write F,T for the binary digit matrices and A,B,C for the ternary ones.
[[theory/models_computation/non_well_founded_loop_exclusion/L5351_invertible_exact_carry_obstruction/_index|L5351 rules out invertible exact-carry matrices in every finite dimension]].
The exact identities

    AF=FA, BF=TA, CF=FB, AT=TB, BT=FC, CT=TC

force, with U=T F^{-1}, the conjugacies F U F^{-1}=U^2 and
A U A^{-1}=U^3. All eigenvalues of U are roots of unity of orders coprime
to 6. The canonical value has a finite expansion in powers of n, powers
of its binary length, mantissa factors, phase factors and finite residue
factors. The two weak Collatz comparisons force every nonconstant term
to vanish. This allows arbitrary signed real coefficients and does not
assume a positive cone or a lower bound. It requires invertibility,
exact carries and scalar linear output.

For nonnegative matrices, summing all six weak carries gives

    (A+B+C)(F+T) >= (F+T)(A+B+C).

The traces of all powers of these two products agree. A positive closed
walk cannot contain a strict entry of the comparison, since its trace
contribution would then be larger. If the left product is irreducible,
every carry slack is zero, so the invertible case is covered by L5351.
In particular, strictly positive invertible digit matrices cannot supply
the certificate. Without irreducibility, slack can remain between support
components. Signed affine constants need a separate domain argument and
are not covered by this nonnegative trace reduction.

Irreducibility of S=F+T is another sufficient condition for exactness:
positive left and right Perron vectors annihilate the nonnegative
commutator VS-SV, forcing every entry to vanish. This argument, given in
L5351's proof, does not require V or the digit matrices to be invertible.
For an accumulator with an irreducible transient binary sum it makes
the transient carries exact, while leaving slack in the output row.

The singular boundary is real: maps of residues modulo 3 satisfy the
exact carry identities and give the nonconstant weak scalar value
1_(3 divides n). Their ternary matrices have rank one. This value is
strict only at odd multiples of 3, and hence supplies no target
certificate. Singular representations, reducible carry slack, and output
orders outside the scalar class retain their own construction gaps.

One concrete singular repair assigns a positive weight to each residue
transition j -> bj+d modulo m, with exactly one nonzero entry per column
and a strictly positive scalar output row. The aggregate carry support
is irreducible, so weak carries are exact even when the digit maps are
singular. In logarithms they become finite linear equations.
[[theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/_index|L5353 classifies their solutions at fourteen specified moduli]]:

    w_(b,d)(j)=alpha_b+h(bj+d)-h(j).

The leading-unit and dynamic comparisons then force both strict margins
to zero. This excludes the positive weighted residue family at
m=1,2,3,4,6,9,12,18,27,36,54,81,108,162. The classification for arbitrary
m is open here. Several contributing real paths, other supports, or
output rows with zero or signed entries are not covered. This distinction
matters: a canonical one-coordinate state becomes a max-plus value after
taking its logarithm, whereas general sum-product evaluation does not.

[[theory/models_computation/non_well_founded_loop_exclusion/L5356_positive_diagonal_triangular_real_obstruction/_index|L5356 excludes the nonnegative triangular accumulator with common positive binary diagonals in every finite dimension]].
Its binary diagonal is (1,alpha_1,...), its initial transient coordinates
are positive, and the first coordinate is the output. Within this
accumulator family, positive triangular weak carries force the binary
diagonals to agree. Observable diagonals greater than one are impossible.
Contracting blocks give a continuous binary boundary limit; weak odd
descent forces it to be constant, and matched-suffix expanding segments
contradict the decaying remainder. In the critical case, a finite path
expansion sums the contracting occupations geometrically. The remaining
ordered visits to unit-diagonal coordinates give a polynomial in length
with a continuous positive boundary coefficient. Odd descent makes that
coefficient constant, and normal expanding segments give the contradiction.
No uniform dynamic margin is assumed. Its proof concerns the specified
triangular class; the finite obstruction below also covers nontriangular
and singular nonnegative accumulators.

## A positive binary product and a sparse singular case

[[theory/models_computation/non_well_founded_loop_exclusion/L5363_positive_binary_product_obstruction/_index|L5363 excludes every supplier whose binary semigroup contains one entrywise positive product]],
including singular matrices, zero columns, and weak carries. Contraction
in mean turns periodic growth into a bounded additive coboundary. Norm
bounds and finite prescribed-parity segments then contradict a strict
dynamic row. The remaining nonnegative construction must have a zero
entry in every binary product; a positive word need not occur at a
bounded distance in every input for this obstruction to apply.

[[theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/_index|L5364 also excludes exact carries with either binary matrix of rank one]].
These supports can lack a positive product. The carries force geometric
moments on the positive reset ray. Dynamic comparisons bound the output
on integers prime to 3, and finite segments force recurring strict
steps from that bounded range. The general construction retains binary coupling and reducible carry
slack. L5381 separately excludes every irreducible binary aggregate at
author standing, including nontrivial phase blocks, through a
measure/reset argument with its own focused-review obligations.

## Local signed outputs and periodic phases

[[theory/models_computation/non_well_founded_loop_exclusion/L5362_local_window_potential_obstruction/_index|L5362 excludes every finite binary window-sum potential]],
with arbitrary signed weights and finite top/bottom tables, even when
strict margins are only pointwise. Periodic integer alignment forces
a constant plus a local coboundary; long even and odd segments then
force a finite-valued output, incompatible with either strict parity.
General finite automata and nonnegative matrix products lie outside
this local class. The
[[research/models_computation/non_well_founded_loop_exclusion/periodic_rigidity|periodic comparisons and phase counterexamples]]
show why odd-period multiplication-by-3 invariance alone cannot extend
the result: a two-state phase passes every odd-period comparison but
fails a directed even-period comparison. The all-period extension and
the higher-dimensional certificate construction remain open.

## Finite numeral embedding obstructions

[[theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction/_index|L5358 excludes the entire nonnegative accumulator class]]
by the exact segment T^22(27)=890. It contains five even and seventeen odd
steps, while bin(890) is bin(27) followed by 11010. Nonnegative accumulator
increments make every appended binary digit weakly increase the output;
the trajectory makes it strictly decrease when either dynamic rule is
strict. This argument covers all dimensions, arbitrary transient supports,
singular blocks, weak carry coupling and shrinking margins. It uses no
asymptotic or spectral premise.

[[theory/models_computation/non_well_founded_loop_exclusion/L5359_total_order_potential_obstruction/_index|L5359 excludes monotone interpretations on every total order, with either dynamic rule strict]].
The trajectory 6->1 forces its state above the leading-unit state by
totality. The below-leading-bit words satisfy c(107)=c(6)c(27), so digit
monotonicity forces h(107)>=h(27). The trajectory 27->107 instead forces
h(27)>h(107). Both trajectories contain both parities. No continuity,
linearity, well-foundedness or uniform margin is used. In a vector partial
order, the state of 6 can be incomparable with the initial state, so this
argument does not apply.

These are author-recorded obstructions to specific construction links.
They do not prove cycle exclusion. They replace a local-defect strategy
for nonnegative accumulators: a proposed strictly negative universal
bound on the sum of the three leading-unit defects is false at the
zero transient. Take every transient scalar zero, the initial transient
equal to 1, and every first-row increment equal to 1. All carries and
odd comparison are equalities; all leading-unit defects vanish, while
the initial even increment is 1. Strictness disappears after the first
digit, so this is no certificate. The finite prefix obstruction needs
strictness on the actual trajectory and has no such degeneracy.

## Finite real probes and controls

In ordinary sum-product arithmetic, start at a=(0,0), read f and t by
F_b(x)=M_b*x+c_b, and output the sum of the coordinates. Take

    M_f = [[241/256, 8], [1/8, 8]],       c_f = [10000, -177],
    M_t = [[0, 509/64], [35/256, 8]],     c_t = [35905, -627].

Both matrices preserve the componentwise order. The resulting finite
probe has g(n)>g(T(n)) for every 2<=n<=17 and fails at n=18.
These are composite binary comparisons only; no A/B interpretation or
universal descent is claimed. The local evidence checks every comparison
with exact rational arithmetic.

A separate exact linear probe fixes a four-dimensional accumulator's two
binary matrices and leaves all entries of its three ternary matrices
free. Each matrix has first column (1,0,0,0), and the initial state is
(0,1,1,1). The transient binary blocks are weighted permutations, mapping
source columns by f:(0,1,2)->(1,2,0) and t:(0,1,2)->(1,0,2).
The f weights range over (2,1,1/2), (1/2,2,1), (1,1,1); the t weights
are (1/2,2,1). The f first-row increment is each coordinate unit vector
or (1,1,1); the t increment is (1,1,1) or that vector with one entry
raised to 2. All 48 fixed binary choices are infeasible, with no bound
on ternary entries, under the six weak carries, three leading-unit
comparisons, weak odd comparison and positive transient ternary row sums.
The local evidence reruns these exact linear queries. Their finite scope
does not itself exclude other binary weights, increments or supports;
L5358 separately excludes the entire nonnegative accumulator family.

A further 90 exact rational completion queries retain block matrices
M_d=((1,u_d),(0,H_d)) with u_d>=0 but free the output to (1,c), c>=0.
The transient dimensions are 1, 2 and 3; F'=lambda*P for the cyclic
permutation, T'=lambda*Q for reversal, and A'=B'=C'=mu*J, with
lambda in {1/3,2/3,1,3/2,2}. The initial transient is either all ones or
(1,2,...,d), and mu=max(lambda,lambda^2)*max(a)/sum(a) times one of
{1,3/2,2}. The increments and c are unrestricted nonnegative real
variables. Besides weak carries and leading-unit comparisons, require
rT>=rC and rF-r nonnegative with its transient entries summing to 1.
Every fixed transient has positive row sums, so this normalization
ensures strict even descent throughout the positive transient domain.
All 90 exact linear queries are UNSAT. This excludes those fixed
transients with arbitrary output row of the stated form; it does not
exclude all nonnegative matrices or all parameter values.

A further exact test uses three-coordinate block matrices
M_d=((alpha_d,u_d),(0,H_d)), with all ten entries of the rows u_d
and both coefficients of the output r=(1,c) free and nonnegative.
The initial state is (1,a), with a=(1,1) or (1,2). Put

    P=((0,1),(1,0)), J=((1/2,1/2),(1/2,1/2)),
    K=((1/3,1/3),(2/3,2/3)), V=((2/3,2/3),(1/3,1/3)).

The fixed lower blocks (H_f,H_t,H_0,H_1,H_2) are one of

    (lambda J,lambda P,mu J,mu J,mu J),
    (lambda P,lambda J,mu J,mu J,mu J),
    (lambda K,lambda V,mu I,mu P,mu I),
    (lambda I,lambda P,mu J,mu J,mu J).

All satisfy exact carries. Take lambda in {1/3,2/3,3/2}; for each
family and initial a, mu is the smallest positive scalar satisfying
the three lower-block boundary comparisons, multiplied by 1,3/2 or 2.
The top diagonal tuple is (alpha,alpha,beta,beta,beta) with
alpha in {1,3/2,2} and beta in {0,1/2,1,2,4}; or (1,tau,0,0,0)
with tau in {0,1/2,2}; or (1,0,beta,0,0) with beta in {1/2,1,2,4}.
The completion imposes every comparison in the sufficient class below,
including the strict condition that the two nonnegative dynamic rows
have positive combined sum. All 1584 unrestricted rational linear completion queries
are UNSAT. This includes general output, singular exact lower blocks,
and arbitrary nonnegative coupling entries at the specified scalar
parameters. Other scalar values, lower blocks and support patterns are
outside this finite result.

A different exact lower-block construction has three distinct positive
rank-one ternary maps. Let P exchange the first two coordinates, Q
exchange the last two, and, for q>0, put

    u=(1,1,q), v=(1,q,1), w=(q,1,1), p=(1,1,1)/(q+2),
    H_f=lambda P, H_t=lambda Q,
    H_0=mu*u*p, H_1=mu*v*p, H_2=mu*w*p.

Here lambda,mu>0, the vectors u,v,w are columns and p is a row.
P fixes u and exchanges v,w; Q exchanges u,v and fixes w. The row p
is fixed by both. These identities verify all six carries exactly.
For any positive initial a, a sufficiently large mu satisfies all
three lower-block boundary comparisons. For q!=1 the three ternary
images are distinct; replacing all three maps by a common averaging
matrix would change the construction.

Couple this block to one leading coordinate with binary diagonal 1
and all three ternary diagonals beta. Take q in {1/2,2,3}, lambda in
{1/3,2/3,3/2}, a=(1,1,1) or (1,2,3), beta in {0,1/2,1,2}, and mu
equal to its least lower-boundary value times 1,3/2 or 2. Start at
(1,a), allow all fifteen coupling entries and all three output
coefficients c in r=(1,c) to vary over the nonnegative reals, and impose
the full sufficient system with either dynamic row strict. All 216
specified four-coordinate completion problems are exact UNSAT.
[[theory/models_computation/non_well_founded_loop_exclusion/L5365_coupled_permutation_obstruction/_index|L5365 excludes this entire continuous coupled family]].
Its unit-scale proof retains exact symbolic duals for every cycle in
its six-state permutation graph, including both kinds of backtrack.
The other scales follow from actual all-odd integer segments. The binary
argument leaves every ternary parameter unrestricted; other binary
blocks and couplings remain outside its scope.

The same evidence replays exact canonical rewrite loops for the positive
3x-1 cycles through 5 and 17 and the positive 5x+1 cycles through 13 and 17.
Any proposed sound certificate must reject their corresponding rule systems.
For 3x-1 the changed rule is tR->1R; the carry and leading-unit rules are
unchanged. For 5x+1 use quinary digits and tR->3R. No sign-blind argument
that certifies these loops can be valid.

## Next mathematical link

The remaining real branch uses a vector partial order and an output
that can decrease when a binary digit is appended. A concrete sufficient
class has nonnegative matrices F,T,A,B,C, a positive initial vector a,
and a nonnegative nonzero output row r. Require the six entrywise weak
carry comparisons above, Aa>=Ta, Ba>=F^2 a, and Ca>=TFa.
Require the two rows rF-r and rT-rC to be nonnegative, at least one
nonzero, and F,T to have positive row sums. The three boundary
comparisons then imply positive row sums
for A,B,C as well. All canonical and mixed states remain positive,
so at least one parity of dynamic comparisons is strict. This is a finite
polynomial feasibility problem with a complete invariant-domain and
contextual soundness argument.

[[theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction/_index|L5360 excludes this entire sufficient class in dimensions one and two]].
In dimension two the sum of the carry defects is a nonnegative
commutator. Its support either forces simultaneous triangularity or
makes every carry exact. The singular exact cases reduce to a common
positive right eigenvector or a pair of rank-one binary matrices with
scalar outer ternary matrices; both contradict the boundary and dynamic
conditions. The invertible exact case has a short two-dimensional
unipotence argument. The triangular case uses a binary-mantissa limit
and irrational rotation, with its dyadic discontinuities allowed.

The next unrestricted dimension is three. The 1584 three-coordinate tests above
have no feasible completion; their finite scope does not classify general
parameters or couplings. The separate author-level
[[theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction/_index|L5381 measure/reset argument excludes irreducible binary aggregates]],
including singular representations. Its
[[theory/models_computation/non_well_founded_loop_exclusion/L5382_completely_reducible_binary_obstruction/_index|L5382 extension excludes completely reducible binary aggregates]].
Both retain their focused-review qualifications; genuine binary coupling
remains open. The distinct-image rank-one construction
gives a further exact family of auxiliary blocks to couple; its 216
four-coordinate first tests are subsumed by L5365 for their continuous
binary family. Other block structures remain open.

The [[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|reducible-coupling argument]]
isolates observable carry slack. L5368 excludes every rate-one
accumulator over a jointly contracting block, with general nonnegative
output and in arbitrary dimension. L5369 gives a common triangular
decomposition using the union of all five letters; carries are exact
inside each joint component. Critical and noncontracting couplings
between these components remain open. L5370 treats a common-output
phase driven by one scalar coordinate at every positive pair of rates;
L5371 excludes a scalar clock attached to the power-of-two detector.
L5373 constructs exact inverse integer trajectories along contracting
periodic clock words, and L5374 uses them to exclude the detector's
arbitrary vector-clock extension when the even matrix and binary
mean contract. L5375 excludes a stochastic phase over such a remainder
whenever the phase aggregate is irreducible, including two individually
reducible binary letters. L5376 covers accumulator and detector clocks
with a negative logarithmic block average and critical or larger mean.
L5377 reduces a scalar accumulator over a stochastic critical clock
to L5355's finite-automaton obstruction. L5378 excludes a bounded
remainder funding a zero observed ternary phase row. General coupled
critical components remain open; none of these results supplies a
strict loop certificate.

[[theory/models_computation/non_well_founded_loop_exclusion/L5361_exact_rank_one_binary_obstruction/_index|L5361 excludes exact carries with both binary matrices of rank one in every finite dimension]].
Their positive canonical states reduce to a common length factor times
one of four first/last-bit profiles. The exact odd segments from
2^k-1 to 3^k-1 exclude an expanding length factor; a finite-state argument
excludes factor one. This uses neither signed max-plus mixing nor the
general invertible-representation argument. At least one binary rank
must therefore be at least two in an exact-carry construction. The stronger
[[theory/models_computation/non_well_founded_loop_exclusion/L5364_one_rank_one_binary_obstruction/_index|L5364 excludes either rank-one binary letter]],
so both ranks must be at least two under exact carries. Weak
carries with genuine slack remain outside this result. The distinct
rank-one ternary images above do not impose rank one on the binary maps.

[[theory/models_computation/non_well_founded_loop_exclusion/L5366_singleton_phase_obstruction/_index|L5366 excludes binary matrices exchanging a singleton coordinate with a positive block]],
including rank-two letters with zero columns. Odd-period comparisons
pin three of the two-step growth factors; a directed even-period
comparison removes the remaining phase discrepancy. Uniform state
bounds then contradict either strict parity. This argument allows weak
carries and requires no positive binary product.

The hardest link is a feasible universal certificate in this partial-order
class or a specified replacement. Boundary states with zero coordinates,
non-simplicial cones and nonlinear partial-order maps are outside the
displayed sufficient class; none is claimed constructed. Universal A
inequalities, the three B inequalities at the leading unit, and strictness
on the full invariant domain remain necessary for any replacement.

The [[research/models_computation/non_well_founded_loop_exclusion/sparse_supports/_index|sparse-support continuation]]
retains the complete three-dimensional Boolean carry census, its
necessary diagonal filter, and six exact coefficient reductions.
[[theory/models_computation/non_well_founded_loop_exclusion/L5367_sparse_three_coordinate_obstruction/_index|L5367 closes one explicit sparse support family]]
by forcing a common positive eigenvector and vanishing dynamic rows.
The retained finite support test leaves 87 pairs with a product positive
on all rows and a common column set, and 47 pairs with a common phase
partition. A direct rectangular-product extension of L5363 still has
an unproved projective and periodic/Fourier transfer. That transfer is
not required by L5381, whose different measure/reset argument excludes
all these irreducible supports at author standing. Neither the finite
enumeration nor either class obstruction supplies the universal
certificate needed by the whole-cycle sketch.

The positive one-coordinate weighted residue models have only one
contributing path on each numeral. Taking logarithms makes their canonical
value a finite max-plus automaton, and finite strict coefficient comparisons
give a uniform logarithmic drop. L5355 therefore excludes a strict
certificate in that family for every modulus, without needing the open
general-modulus state-potential classification. Several contributing
ordinary real paths cannot be replaced by their maximum, so this argument
does not exclude that repair.
