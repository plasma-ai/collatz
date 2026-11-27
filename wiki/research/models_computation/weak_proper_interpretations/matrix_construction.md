---
name: research/models_computation/weak_proper_interpretations/matrix_construction
desc: "Signed matrix construction outside the full-algebra and complex two-state exclusions, with its exact invariant-cone gap."
tags: []
sources: []
created: 2026-10-26T19:20:00Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/matrix_construction

***

## The object to construct

Assign real matrices A_a to a in {f,t,0,1,2}, a nonzero initial vector s,
and a finite positive readout R. Read a word from left to right, so
z(w)=A_(last)...A_(first)s. The target certificate is

    V(w)=R(z(w)),
    V(x l y)>=V(x r y) for every canonical instance l->r,
    min_(binary |w|=N) V(w) -> infinity.

[[theory/models_computation/weak_proper_interpretations/L5300_weak_properness_consumer/_index|The consumer]] then bounds each fixed integer orbit. Both
quantifiers are required in the same object. A fixed finite format is a
sufficient condition, at least as strong as the target; its strict strength
is unknown. No strict weakening is claimed.

## Reduced alternative and conventions

The [[research/models_computation/weak_proper_interpretations/reduced_construction|canonical joint-state construction]]
uses row states and drops the demand for finite mixed-word matrices until
a certificate requires them. Its reduced consumer already suffices for
boundedness. The full mixed-rule obligations below remain a stronger
option. Transpose the digit matrices to move between these row and column
conventions; do not reuse a numerical pair without that change.

[[theory/models_computation/weak_proper_interpretations/L5325_frozen_quadratic_readout_obstruction/_index|Two specified four-dimensional row-state pairs]]
have exact readout infeasibility witnesses. This does not settle the
two-coordinate necessary problem below. Likewise the
[[theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction/_index|two-state nonnegative carry-comparison obstruction]]
does not exclude signed quadratic interpretations. Their hypotheses differ. [[theory/models_computation/weak_proper_interpretations/L5337_signed_quadratic_algebra_obstruction/_index|The quadratic algebra theorem]]
does exclude the full-matrix-algebra case and every two-dimensional
complex odd digit, with H positive definite. Those restrictions apply
before any further synthesis in this class.

## A held properness certificate

For R(z)=z^T H z, H>0, choose a second form G>0, a block length B and
lambda>1. The finitely many inequalities

    A_u^T G A_u >= lambda G,   every binary |u|=B,

imply uniform properness by [[theory/models_computation/weak_proper_interpretations/L5315_block_norm_properness/_index|L5315]]. The proof supplies
the bound eta gamma lambda^floor(N/B) s^T G s, including shorter residues.
H need not equal G. Requiring every single letter to increase the
observed value is impossible by [[theory/models_computation/weak_proper_interpretations/L5322_strict_extension_obstruction/_index|the 27-to-445 extension witness]].
Replacing scalar output weakness by internal state order is also
impossible by [[theory/models_computation/weak_proper_interpretations/L5311_full_state_order_obstruction/_index|the state-order sandwich]]. Neither stronger
requirement may be smuggled into the intended construction.

## The exact finite necessary problem

In two dimensions with B=2, normalize G=I,s=e1 and H=((1,h),(h,k)).
L5315 proves that this loses no member of that architecture. Let the
eight entries of F,T and the two entries h,k be arbitrary reals. Impose

    k>h^2;
    P^T P-I positive definite for P in {FF,FT,TF,TT};
    V(b(n))>=V(b(C(n))) for n=2,...,17;
    V(b(27))>=V(b(445)).

The two Sylvester inequalities for each Gram matrix give 26 scalar
constraints in ten variables. `evidence/produce_norm.py` generates this
exact nonlinear-real problem. Its outcome is unresolved: no exact model
or infeasibility certificate is retained. A solver timeout is unknown,
and unsuccessful integer boxes or continuous fits do not exclude the
real problem. Adding V(41)>=V(167) is another valid necessary test.

[[theory/models_computation/weak_proper_interpretations/L5317_proper_rational_norm_counterexample/_index|An exact rational pair and quadratic readout]] satisfy the
stronger one-letter G expansion and all literal sources 2 through 18,
yet fail at 19 and the longer endpoints. Therefore a finite sample that
kills a matrix box is not a class exclusion. This exact model is not a
solution of the displayed problem with its 27 endpoint.

## Readout-independent tail separation

When T has a nonzero simple real dominant eigenvalue mu and left
eigenvector ell, [[theory/models_computation/weak_proper_interpretations/L5316_spectral_tail_necessary_condition/_index|the spectral tail condition]] requires

    |ell z(3m+2)| <= |mu| |ell z(m)|,  every m>=1.       (ST)

This follows from the actual suffix family b(m)t^k, not from empirical
frequencies. It holds for every continuous positive even homogeneous
readout. The rational example fails already at m=2; changing H or raising
readout degree cannot repair that pair. An odd matrix with scalar square,
including trace-zero two-by-two matrices, is independently excluded by
[[theory/models_computation/weak_proper_interpretations/L5320_scalar_square_odd_matrix_obstruction/_index|the 41-to-167 path]].

For a different projective encoder, [[theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/_index|finite homogeneous interpolation]]
fits every selected finite comparison and has an explicit uniform lower
bound, but fails at 31. [[theory/models_computation/weak_proper_interpretations/L5319_weighted_encoder_obstruction/_index|Its all-ones tail obstruction]]
excludes every positive homogeneous readout on the entire weighted encoder
family. These first tests require a different matrix pair, not merely a
more elaborate readout on either failed pair.

## Three-carry arithmetic and the next missing certificate

Read the bits of m from least significant to most significant. Start
carry c=2 and use

    output=(3 bit+c) mod 2,
    next carry=floor((3 bit+c)/2).

The carry set {0,1,2} is closed. After r bits, the exact invariant is

    3(m mod 2^r)+2 = emitted_low_output + 2^r c.

Flush the final carry to emit exactly 3m+2. The invariant proves the
arithmetic for every positive integer; `evidence/main.py` additionally
checks it through 10000. To evaluate canonical word products, omit the
actual leading 1 on each side. In least-significant-first reading the
letter matrices multiply on the right. A final boundary operation handles
the input leading digit and the one or two carry-output bits, omitting
the output leading 1. Matrix boundary checks through 128 use an explicit
noncommuting pair so reversal errors cannot hide.

For fixed ell the paired rows (ell P_input,ell P_output) have four real
coordinates, together with the three carry states and these boundary
operations. A finite union of invariant cones with terminal condition

    |row_output s|<=|mu| |row_input s|

would certify ST for all m. **No such cones or matrix pair are supplied.**
This is a concrete synthesis gap. The exact m=2 failure of L5317 is a
negative control for any proposed synthesis. The two-dimensional complex odd-digit case is excluded by L5337.
Tied real eigenvalue moduli and reducible higher-dimensional algebras
are not automatically classified by ST or that theorem.

A continuation of this signed route must first choose an algebra/readout
class outside L5337, then parameterize a pair satisfying block Gram
properness and the applicable tail conditions, and synthesize the finite
invariant description. Its potential benefit is
removing the infinite all-ones suffix quantifier from subsequent fitting;
it is not sufficient for the whole target.

## Remaining all-context obligation

Even universal ST leaves the other rules open. For a quadratic readout,
the exact carry obligation is

    z(x)^T [A_l^T H_y A_l-A_r^T H_y A_r] z(x)>=0,
    H_y=A_y^T H A_y,

for all mixed prefixes x and suffixes y. B requires empty prefix and D
requires empty suffix. A finite certificate must control both reachable
states and suffix readout forms while respecting those boundaries.
No candidate or invariant cone presently closes this requirement.
General triangular signed series remain open at their separate gap.
Real max-plus is excluded by [[theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_index|L5336]], and arbitrary-support real min-plus by [[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|L5342]]. The [[research/models_computation/weak_proper_interpretations/counter_construction|mixed counter construction]] is excluded separately, by [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|L8281]]. The format exclusions do not classify all values.
