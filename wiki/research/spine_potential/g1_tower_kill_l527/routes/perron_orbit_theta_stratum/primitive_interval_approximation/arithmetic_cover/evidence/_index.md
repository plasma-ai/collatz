---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence
title: Arithmetic-profile finite controls
desc: |
  Exact contact, sign and ordered-past checks for a shifted proper
  rational row, tied-face and common-root cancellation controls,
  a small sparse-contact word count, and evaluated-divisor repair
  controls. Graded-image delay and primitive polynomial replacements
  distinguish true membership from height. These finite witnesses
  do not supply the uniform cover.
tags: []
sources: []
created: 2026-10-20T19:50:33Z
updated: 2026-10-20T21:35:21Z
---

# Arithmetic-profile finite controls

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/main.py|main.py]]: ...

***

The author-recorded evidence by Plasma AI checks the finite
witnesses in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/profile_comparison|the
full-profile comparison]]. The original degree-five coefficients
and actual plateau depth are the proper wrong-sign control in
the enclosing primitive-approximation construction. The shifted
row and its full past comparisons are derived here. All required
constants are retained literally in `main.py` and
`util/denominator_controls.py`, `util/repair_controls.py` and
`util/joint_image_controls.py`, `util/root_descent_controls.py` and
`util/graded_lift_controls.py`,
which it imports. Their other
runtime imports are Python's standard library, python-flint,
and the repository's `tools.Checker` and evidence parser.

From the repository root run:

```sh
uv run --no-sync python -B -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/main.py
```

The default and `--quick` have the same finite coverage.
There are 211 checks, using Python exact fractions and
python-flint integers and polynomials, on one thread.
Expected runtime is under one minute.

The checks verify the contact-ten source row, its
contact-nine shift, coprimality, exact signs at depth
1990028, the normalized unit profile, and the valuation
`v_3(K)=2d` for the correct preceding bit. At depths
6,8,12 they verify all nine ordered internal past
comparisons and reject the opposite first bit. A
separate example distinguishes a tied least Newton
face from its evaluated sum.

The proper backward numerator transition accepts
the known internal predecessor and rejects both
possible bits at the first external step. Two
constant-bit periodic fractions remain admissible,
so this check does not reject every input.
Another control has residual valuation t=1: its
integer leading carry passes but its predecessor
is not 3-integral, verifying the need for the
additional normalized residue test.

The denominator controls exhaust the binary words only
at (M,L,s)=(10,3,2) and (12,4,3), finding respectively
56 of 512 and 172 of 2048 with the specified sparse
contact row. They compare these counts with the strict
upper bounds 128 and 1040. Boundary and fixed-prefix
checks distinguish automatic choices from affine
dimension cuts and include a nonzero least exponent.
The retained contact-twelve word
`(0,0,0,0,1,0,1,1,1,0,0)` has a degree-seven
denominator space of dimension four but no denominator
with at most two nonzero coefficients.

Polynomial controls remove a double common root
independently from two exponent bands and check its
coefficient-height price. A separate example with
coefficients of size D^12 permits cancellation between
singleton bands and produces a dense quotient; it is
outside the small-height hypothesis. Thus the checks
do not treat every pair of bands as valuation-separated.

The repair controls check centered integer representatives
at depths 6 and 8 and denominator degrees 0,1,2,5,12,
including negative, zero and large integer numerators.
Two binary-period examples retain contact eight after
the exact correction, check the full evaluated gcd
and a valid 3-part-only divisor, and recover the
literal model's exact reduced denominator from Bstar.
Scaling both rows by nine does not create an extra
denominator certificate. Fixed-degree numerator changes
preserve Bstar even when contact falls; a proper binary
backward step preserves its outside-{2,3} part and the
specified increased contact.

A separate large 3-unit rational model checks the
real-value discount; no binary contact is asserted
for that input. A nonbinary rational-point conductor
at (M,p,d)=(32,12,8) checks a costly correction and
its upper bound. Its first Taylor coefficient is -x.
A double-root variant stays collinear after the first
correction and pays more at the second. Its Sh is
zero, so the first-derivative denominator certificate
is correctly empty. A numerator-only modification
splits that double root while leaving the certificate
empty, at its reduced contact. These are algebraic controls,
not counterexamples in the actual binary word class.

Saturated integer-kernel calculations at M=11,16,24,32
check the ramp/plateau/final-jump family's exact
constant-coefficient ideal, an attaining primitive
row, and its explicit later-leading sparse escape.
The contact-fourteen degree-seven input checks the
two-row lattice whose every first nonzero coefficient
is even. Each kernel uses a checked unimodular HNF
transformation and full rank; a modular nullspace
is never substituted for the integer lattice.

Eight prescribed binary words compare the normalized
common-root image with the saturated integer kernel
obtained by appending both exact homogeneous evaluation
equations. They include constant words, a binary period,
the retained degree-seven even-leading example at degrees
seven and eight, and the proper wrong-sign input. The
matrix identity and both coefficient-norm bounds are
checked. This is an equality-of-lattices control, not a
new word census.

Six polynomial pair changes check outside-prime
certificate monotonicity, including strict loss from
71239 to 10177 when both rows are multiplied by seven.
Actual affine prefix steps at depths 6,8,10 and four
unit changes of evaluation point preserve the literal
certificate. Numerator carries and a repeated root
check the two relevant boundaries. Two prescribed pairs,
one binary-period input and one nonbinary conductor,
check the two-multiplier repair at extra degrees
0,1,3,8, with exact contact, determinant and height.
These checks do not certify contact or affordability
for arbitrary transported pairs.

Three constant-span saturation controls use exact unimodular
coordinate changes and centered parallelogram replacements.
They check full lattice indices 49,7,29, contact, determinant
scaling and no increase in coefficient height. The index-seven
input has both rows individually primitive and improves its
certificate from 10177 to 71239. Saturating the nonbinary
rational-point control still leaves certificate one. Thus
coefficient-lattice saturation is distinguished from removing
a determinant root or forcing denominator growth.

The iterated-root controls check three prescribed one-jump
binary words at M=12,20,32. Their true integer kernels have
the stated full ranks, and their exhibited evaluated pairs
have determinant -8*x^(2ell). Literal functionals compatible
with either preceding bit have primitive 3-adic image, giving
the full index at moduli 3, 3^d and 3^(3d).

Complete binary descents remove multiplicities 1,3,5. Every
intermediate contact, determinant identity, root multiplicity,
degree and product height price is checked. The arithmetic
lower and upper bounds for the relation charge use the actual
homogeneous values and their gcd. Boundary inputs include a
common-row root, a numerator pivot when both denominator values
vanish, an empty descent, D-x=1, and a signed degree-zero
multiplier whose charge is exactly four.

At shifts s=3,6,10, the binary degree-gap examples require
constant relation denominator D^s but are repaired by the
polynomial multiplier z^s at price one. A second-derivative
counterexample with common eleven-parts 11, 11^4 and 11^9 retains
a model denominator prime to eleven, and its coefficient-span
index is also prime to eleven. The literal column scaling is
also a unit at eleven. Its complete two-step repair is
checked separately. Three nonbinary conductors with p=7,12,19
retain the necessary scale D^p-x^p in their graded relation
and have large charges. Their first Taylor coefficient is -x;
they are not binary inputs or logarithmic-family counterexamples.

A retained contact-fourteen binary word also tests division
of evaluated common content by five. Its degree-seven numerator
functional is an explicit contact-row combination modulo five,
while the proposed divided numerator value is nonzero modulo
five. The normalized integer image indices are 5*2^106 and 2^102 at
degrees seven and eight. An exact HNF membership check rejects
the divided pair at the first degree and accepts it at the
second. No asymptotic height bound for such lifts is inferred.

The graded-image controls use prescribed periods 1^t 0^t at
(d,t,M)=(6,4,32),(8,8,48),(12,12,80). They check the exact
integer identities defining the reduced model modulo five,
its coprimality, divisibility of the original values by five,
and the divided target's nonzero line residual. At each input,
two saturated integer kernels, at degrees floor(5M/8) and
M-t-3, reject that target by an exact image-HNF membership
test. A displayed degree-M construction is checked as a positive
lifting control, without a small-height claim. Every cyclic
rotation passes its actual same-depth preceding-run comparison
and has a bounded real literal model. The cases t=20 and
q=3 modulo five test the limits of the exclusion hypothesis.

The relative-content controls use (d,p,s,mu)=(6,12,2,1),
(8,24,4,2),(10,48,8,4), all with degree cap 5M/8. They
check the determinant-root multiplicity and the entire
coefficient span's saturation by its minors. The exact leading
coefficient that forces a large constant-span lift is checked
at four positive and negative Bezout solutions. The proof,
not that sample, covers all solutions. Polynomial gcd extraction
then gives the stated primitive row, and every division through
the last root is checked for contact, cap, determinant and total
height price. The fixed-cap arithmetic scale is two, whereas
the actual-gap scale is 2D^mu; the corresponding exact lower
and centered upper relation bounds are checked separately.
The large divisor D^s-x^s is prime to six. These are construction
controls on an already covered binary word, not an all-profile
supplier or a new word census.

At (d,s,r)=(6,8,3),(8,16,7),(10,24,11), a third one-jump
binary construction tests the limitation of constant-combination
factor extraction. Its determinant has only z and R as factors,
and the coefficient span is saturated. The unique primitive
constant relation that produces R is checked against its
coefficient-height lower bound. Five other prescribed combinations
check the constant/monomial boundary. The polynomial elimination
and subsequent R-division recover independent rows of height two
at the unchanged cap. Again the universal scope comes from the
written argument, not these finite controls.

There is no external input or cached success result.
An incorrect coefficient, sign,
preceding-bit order or valuation causes a failed
obligation and nonzero exit, including under
`python -O`.

This evidence refutes the asserted positivity
inference at its finite scope. It does not establish
an infinite rational seed, a logarithmic-window
counterexample, or uniform arithmetic coverage.
The unbounded arguments for
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766]],
[[theory/g1_tower/L767_structured_denominator_evaluation/_index|L767]],
[[theory/g1_tower/L768_structured_denominator_model_exit/_index|L768]],
[[theory/g1_tower/L769_sparse_dyadic_contact_count/_index|L769]],
[[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|L770]],
[[theory/g1_tower/L771_literal_denominator_transport/_index|L771]],
[[theory/g1_tower/L772_iterated_evaluation_root_repair/_index|L772]],
and [[theory/g1_tower/L782_binary_graded_image_delay/_index|L782]]
are mathematical proofs and do not depend on these finite checks.
