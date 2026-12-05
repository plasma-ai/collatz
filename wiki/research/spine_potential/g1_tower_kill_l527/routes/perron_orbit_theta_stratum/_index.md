---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum
desc: |
  Finite S-unit approximation proves seed transcendence on the
  positive-run, positive-gap primitive-matrix stratum at tier 1. A general cluster-ratio theorem supplies the arithmetic
  step; alternative coset and Mahler imports retain their own gaps.
tags: []
sources: []
status: open
created: 2026-07-31T15:40:00Z
updated: 2026-12-05T03:44:34Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence/_index|evidence/]]: Exact finite controls for the primitive-matrix seed theorem:
literal sums, cylinder carries, signed carriers and finite-prefix
restoration at 16384 bits, with singular, bounded-gap and
outside-cone examples and mutation controls.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_interval_compression|finite_interval_compression]]: A long aggregate fails the near-unit height hypothesis, and
endpoint counts lose the needed precision. Periodic approximants
exclude infinitely constant-choice plateaus; arbitrary choices
still require height, denominator and nonvanishing control.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_unit_seed_exclusion|finite_unit_seed_exclusion]]: Combined author sketch for primitive-matrix transcendence,
the cascade tower, arbitrary bounded paired-dyadic gaps, and
near-critical linear runs. Exact normalization reaches beyond
position lacunarity; logarithmic-depth words expose the remaining gap.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/mahler_import|mahler_import]]: The alternative r=1 analytic-gauge Mahler import remains open over C_2:
admissibility (c), the exact coefficient class in Proposition 7.4,
and a prime-ideal-order issue in the auxiliary construction. These
are not premises of the direct S-unit family theorem.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive_interval_approximation/]]: Priced contact and literal-exclusion certificates, with a
height-adapted one-direction exclusion. Uniform row supply
and the full-word transfer remain open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_matrix_transcendence|primitive_matrix_transcendence]]: Conditional author proof of seed transcendence for positive-run,
positive-gap primitive-matrix schedules. The exact-unit consequence
of Corvaja–Zannier Theorem 1 is an explicit premise; the general
near-unit formulation fails. Signed restriction handles proper cosets.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/restricted_mahler_candidates|restricted_mahler_candidates]]: Unconsumed repair sketches for the identity-gauge Mahler alternative:
lacunary specialization, formal weight rigidity, and nonvanishing for
finite sums of convergent algebraic-coefficient components. The exact
AF consumer and auxiliary-ring audits remain open.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|source_audit]]: Source interface for the conditional coset argument: Corvaja–Zannier
Theorem 1 at the place above 2, its four height hypotheses, the
inspected proof chain, the common-scale counterexample to its
general near-unit formulation, and the exact-unit repair obligation.

***

**Standing.** The
[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_index|primitive-matrix
theorem L821 gives seed transcendence at tier 1]], through
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823's
finite-cluster approximation theorem]]. Its source is
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], with exact units and one distinguished S-integer.
The [[theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/_index|whole-conclusion
review and passing grade]] cover the stated class, with L823 accepted
first under its exact polynomial-boundary correction condition. The general coset-cover
premise (CZ-unit) is not an input to this proof; its source concern stays
with the alternative argument and L765's stronger independence assertion.
No result here proves the full L527 horn.

## The stratum and its value argument

Let S be a primitive nonnegative integer matrix with Perron root rho>1,
q_0 a nonzero nonnegative integer column, and a,b integer observations
with positive projections on S's positive right Perron eigenvector.
Put

```text
q_j=S^j q_0,       N_j=a^t q_j,       W_j=b^t q_j,
d_j=W_(j+1)-W_j,   g_j=N_(j+1)-N_j-d_j.
```

Whenever d_j,g_j are positive on the tail used for the literal word
w=1^d_0 0^g_0 1^d_1 0^g_1..., its 2-adic seed is transcendental.
Arbitrary finite prefixes are allowed. This includes the valid
x^5=x+1 schedules, singular primitive matrices, reducible characteristic
polynomials and bounded positive gaps. Nonprimitive matrices and
zero-projection observations are not included in L821's statement.

The editable proof sketch is the following composition, written out in
[[theory/g1_tower/L821_primitive_matrix_seed_transcendence/_proof|L821's
proof]] and [[theory/g1_tower/L823_lacunary_run_seed_transcendence/_proof|the
general arithmetic argument]]. Both are independently verified at tier 1.

1. The actual run starts are r_j=N_j−N_0. Perron asymptotics give
   r_(j+1)/r_j→rho>1, including singular matrices and bounded gaps.
2. The literal telescope is −nu(w)=1+Σ(X_j−Y_j), with
   X_j=2^r_(j+1)/3^A_(j+1), Y_j=2^(r_j+d_j)/3^A_(j+1),
   and A_j the cumulative ones. Their valuations strictly interlace.
3. The rational prefix has height at most 3^r_k. If the seed were
   algebraic of degree D, the moving tail would have logarithmic
   height at most r_k log3+O(1), at a place normalized by |2|=2^(−1/D).
4. Fix J large enough that rho^J>D log_2(3). Apply the published
   finite-unit theorem to that tail and the next 2J signed units.
   The approximation is too good. Every forbidden subsum is nonzero
   by the strict valuation order, giving a contradiction.
5. A rational affine prefix identity restores all discarded letters.
   The transcendental seed has infinitely many nonzero binary digits,
   including for every member that separately satisfies DIV*/TENDING.

No independence of the two separate series values, escape from proper
cosets, or p-adic Masser analogue is needed. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_matrix_transcendence|conditional
coset argument]] retains its precise (CZ-unit) premise, signed restriction
proof, and examples. It is an alternative argument, not L821's warrant.

For a nonvacuous DIV*/TENDING family beyond L765's cone, take
B=(30,35,41,48,56), extend B by x^5=x+1, and set W=7B,N=11B.
That page's separate word-level calculation proves membership using
3^7>2^11, positive eventual clearances, and decreasing anchor scores.
Its stream 3W−2N=−B has negative first differences on every tail.
The membership calculation is included in the
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/evidence/verify/_index|independent
whole-conclusion examination]]; it is not required to prove the seed
transcendental.

## The finite cone and its stronger conclusion

Choose positive integer initial columns W,N of length five and extend them by
U_{j+5}=U_{j+1}+U_j. Set

    d_j=W_{j+1}-W_j,  g_j=N_{j+1}-N_j-d_j,
    Q_j=3d_{j+1}-2g_j,  D_j=5d_j-Q_j,  h_j=3W_j-2N_j.

The stated finite cone consists of the choices for which d, g, D, Q,
the first difference of Q, and the first difference of h all have positive
entries at indices 0 through 4. These are finite, explicit linear
inequalities. The word is literally

    w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}... .

For W=(30,35,41,48,56) and N=(40,47,55,64,75), the first runs are
5,6,7,8,9,11 and the first gaps are 2,2,2,3,3,4. Every simultaneous
positive integer dilation of the two initial columns is in the family.
L765's stronger statement includes linear independence of 1 and the
two individual series values, together with word-level DIV*/TENDING
membership throughout this cone. The general theorem above proves
transcendence of the signed value for every valid schedule and does not
extend that individual-value independence beyond the cone.

## The finite cone's joint carrier

Let M shift a recurrence state:
M(u_0,...,u_4)^t=(u_1,u_2,u_3,u_4,u_0+u_1)^t. Let T=diag(M,M)
act monomially on ten variables z=(x,y), and put

    q_j=e_1^t M^j,
    F_1(z)=sum_{j>=0}x^{q_j},  F_2(z)=sum_{j>=0}y^{q_j},
    alpha_{i+1}=2^{N_{i+1}}/3^{W_{i+1}},
    alpha_{i+6}=2^{N_i+d_i}/3^{W_{i+1}}  (0<=i<=4),
    c=3^{W_0}/2^{N_0}.

This is one system, r=1, with n=10 and f=(1,F_1,F_2).
All coordinates lie in the open 2-adic unit polydisc. The functions and
their unipotent analytic gauge converge there, and the functional matrix
and its inverse have determinant 1 everywhere. The exact identity is

    -nu(w)=1+c(F_1(alpha)-F_2(alpha)).

The [[theory/g1_tower/L765_perron_schedule_seed_transcendence/_proof|proof
supplies the finite telescope and its vanishing boundary term, the gauge
convention, and functional linear independence]]. It uses a support-gap
argument valid over any characteristic-zero coefficient field, not a
truncated rank computation. The independent blocks have equal Perron
radius and are not an r=2 distinct-radius purity interface.

## The finite-cone composition

L765's proposed stronger composition has the following conditional
implications. Its appeal to the general analytic theorem fails on the
[[theory/g1_tower/L765_perron_schedule_seed_transcendence/_refutation|common-scale
family]], leaving the needed exact-unit coset conclusion unproved.
L821 establishes the seed corollary without that inference, but not
the stronger independence assertion.

1. The finite cone propagates through the recurrence. Anchor scores decrease
   by D_j, the next-anchor clearance is exactly Q_j, and a point of run
   depth a is pd exactly when 5a>=Q_j. Since Q_j tends to infinity,
   this proves the eventually-always TENDING form of H1. Positive
   increments of h imply P_t tends to infinity, and hence DIV*.
2. The two signed streams give the exact joint carrier above.
   The degree-five Perron eigenvector has rationally independent
   coordinates. For every nonzero character of the joint orbit,
   either its 3-adic valuation or its 2-adic valuation has a nonzero
   Perron leading term. Each proper torus coset therefore meets the
   orbit only finitely often.
3. An algebraic linear relation among 1,F_1(alpha),F_2(alpha) would
   make a nonpolynomial algebraic-coefficient series take S-integer
   values of height O(rho^k) at T^k alpha. The coordinate height sum
   and the local contraction have matching bounds. A ratio of two
   coordinates proves the separate projective-height lower bound.
4. [[../library/corvaja_zannier_2005_ens/_index|Corvaja–Zannier's
   Theorem 1 at an arbitrary place]] is the proposed input. If its
   exact-unit coset conclusion is independently established, it covers the orbit by
   finitely many cosets on which that series is polynomial. The
   coset calculation forces one of them to be the full torus,
   contradicting the formal support argument.
5. Thus the three values are linearly independent over Qbar.
   The seed identity makes nu(w) transcendental, so its binary
   expansion does not terminate.

The source is a published arbitrary-place theorem, with all four of its
height assumptions checked in the proof. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/source_audit|source
audit records the chosen version, proof reading, and imported lemmas]].
This route needs no transposition of its analytic estimates from C to C_2.
This finite-cone composition remains conditional on the exact-unit
replacement. L765 is open with no tier; the original general-source
inference does not prove its whole statement. Its proper-coset avoidance proof
is the interface proposed for L765. The alternative general coset
argument uses nonpolynomiality on the returned coset itself.

## The Mahler import and its surviving obligations

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/mahler_import|separate
AF import account]] preserves the r=1 analytic-gauge interface and its
unresolved general nonvanishing and auxiliary-construction steps.
Theorem 3 of the one-variable AF 2023 paper, the several-variable AF 2018
lifting theorem, and the later rewrite are different inputs.
None can be substituted for another or have its completion silently changed.

In particular, AF admissibility condition (c), quantified over arbitrary
convergent C_2-coefficient series, is not proved here. The direct value
argument only uses algebraic coefficients, because it starts from a
putative algebraic value relation. Functional independence, geometric
contraction, and finite scans alone would not discharge condition (c).
No claim that the generic AF transposition is complete survives.

## Boundaries and next move

The primitive-matrix stratum is countable. Nothing here closes the generic-word complement
of [[theory/g1_tower/L601_tape_infinitude_form/_index|L601's
tape-infinitude formulation]] or proves the full L527 horn.
L577(E) is tier 0 and is stated for positive realized orbits; L765 proves
the required word-level clearance calculation directly. The
[[theory/g1_tower/L602_quasi_affine_reach_package/derivation/_index|quasi-affine
reach boundary]] and L687 are contextual comparisons, not proof premises.

For the finite-cone recurrence, write rho for the Perron root and ell for
a positive left eigenvector of M. The ones proportion at block starts tends to
theta=(ell^t W)/(ell^t N). It is not a density limit of the entire
word: at run exits it tends to rho theta/(1+(rho-1)theta).
This follows by applying the Perron asymptotic to W_{j+1} and
N_j+d_j; positivity of the gap stream gives 0<theta<1, so the
second limit is strictly larger. Thus any truncation
criterion stated in terms of a single global ones-density needs a
separate hypothesis. Elementary rational-truncation tests, general
Sturmian or sector-quadratic comparisons, and a complete stratification
of the collapse complement are not conclusions of this proof.

The primitive-matrix value implication is written out without (CZ-unit).
The filed whole-conclusion review covers this implication. L823 also covers every bounded-gap
paired-dyadic word, including aperiodic gap sequences. L822 separately
proves the literal cascade tower's seed irrational, at tier 1.
These exclusions do not depend on a finite Mahler representation.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/finite_unit_seed_exclusion|combined
finite-unit sketch]] composes that position-ratio bound with
L824's normalized bound, which reaches a near-critical linear-depth
family outside position lacunarity. A logarithmic-depth family
satisfies DIV*/TENDING and both bounds; the full horn remains open.
The generic AF import and L765's independence assertion retain their
separate obligations; none follows from these value theorems.
