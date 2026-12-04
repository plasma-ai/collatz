---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/evidence
title: "Exact moment, cofactor, trace and original-gcd controls"
desc: |
  Exact replay of moment, cofactor, interpolation and affine-trace
  identities, with integral splitting, selected tensor minors and
  signed conductor blocks, divided polynomials, affine saturation and
  integral ideal grids and ramified substitutions. Original-gcd controls
  test lost hypotheses, ordered-cut cancellation and arithmetic costs. No positive
  integral conductor estimate follows.
tags: []
sources: []
created: 2026-10-20T19:32:10Z
updated: 2026-12-04T04:00:12Z
---

# Exact moment, cofactor, trace and original-gcd controls

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/evidence/main.py|main.py]]: ...

***

These are author checks for the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/_index|whole-conductor
ideal attempt]]. They confer no independent tier and do not establish the
open estimate on the integral complement.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/evidence/main.py
```

The full deterministic run takes under a minute. It uses standard-library
integers and fractions, exact polynomial resultants and gcds in the
repository's SymPy dependency, and the repository's `Checker`. No
numerical root approximation, optimization, large-integer factorization
or external source theorem is required. A failed clause returns a
nonzero exit, including under `python -O`.

The exact finite coverage is:

- All 345 positive exponent words with \(1\le K\le5\) and
  \(K<A\le2K\), for the balanced matrix equation, full determinant,
  original denominator, coefficient valuations, signs, real bound, and
  the sharper spread inequality \(W\le A-K\).
- Degrees 2 and 3 of the full moment equations and compressed inverse on
  \((1,1,1,2,1,4)\), \((1,1,1,2,1,1,4)\), \((2)\), and
  \((2)^5\); degree 2 on \((1,2,2,2,2,2,2,2)\).
  Symmetric determinant identities are also checked in degrees 2 and 3
  at cells \((1,2),(2,3),(3,5),(4,7)\).
- Scalar jet determinants in degrees 2, 3, and 4, and full bivariate
  jet determinants in degrees 2 and 3, on those five controls.
  The arithmetic-transfer failure is tested modulo the original 5
  and 139, not modulo a substituted factor.
- The near-trivial rational family for \(8\le K\le24\), and trivial
  repetitions for \(1\le K\le24\).
- The literal two-period words at
  \((p,q)=(8,9),(9,10),(11,12),(15,16),(19,20),(31,32)\).
  The largest has \(K=5952,A=9920\). The checker reconstructs the
  words and original numerators, verifies primitivity, exact quotient,
  original gcd divisibility, coefficient spread 1, witness height below
  24, and the explicit denominator and gcd bounds.
- Complete branch-polynomial identities, branchwise shifted products,
  anchors, both homogeneous conductor exponents, Cauchy determinants,
  and translation matrices on the five small controls above. The
  negative integral control has translation denominator
  \(121225724928000\); repeated roots remain outside the squarefree
  argument.
- Eleven consecutive odd root sets, of sizes 2 through 12, for the
  exact rational spacing product, parity and factorial valuation of
  the reduced numerator, and the resulting denominator cost. Eight
  two-point sets with gaps \(2^r\), \(1\le r\le8\), check the
  translation denominator and the attained integer-valued separation
  threshold. These finite checks support the separate all-degree proofs.
- The L725 word at \(n=10\), whose original gcd and denominator share
  the prime 11, for the generic modular-lift construction. The check
  retains all 660 positive odd distinct integer lifts and every edge
  congruence, including the closing edge.
- The L725 word at \(n=64\), with \(K=24960,A=41600\), for a
  stronger scalar lift with exact common forcing \(c>1\) and
  \(c=1\pmod g\). Its literal original numerator is compared with
  the geometric formula. The checker retains the original gcd, checks
  every positive odd integer edge, distinctness and closure, and proves
  the strict proposed-budget failure from exact integer inequalities.
  It also checks the first differing exponent after the common prefix
  at positions 6 and 9 and the independent valuation 625 of their
  actual difference.
- Six signed small cofactor controls: the five small words above, plus
  the positive minus-forcing version of the negative integral control.
  Synthetic division is compared with independently propagated rational
  rows. Original gcds, denominators, all signed coefficient gaps, the
  endpoint, content, exact valuations and full power-basis index are
  checked. Exact adjacent resultants are compared with their full-norm
  formula, and the quadratic coefficient minor with the adjacent
  orbit difference. Positive minimum rotations check the annulus,
  Newton and discriminant inequalities at their stated scope.
- The relaxed cofactor controls \(T^{4096}+2^{6555}\), the trivial
  repetition at \(K=4096\), and the numerical consequence at
  \(n=512\) of L725's proved numerator bound. The last check consumes
  the family theorem; it does not expand a million-letter word.
  The exact dyadic comparison at \(K=32768\) checks only the base
  and induction increment of the conditional conductor consumer.
- Literal decorated words at \((p,q)=(2,3),(3,4),(8,9)\) for the
  exact common polynomial factor, complete-carrier multiplication rank
  and original-gcd factorization. The first two test the algebraic
  formulas outside L725's bounded-height range. The last is a primitive
  positive rational strict-cell control with rank 96, kernel dimension
  336, and original denominator of bit length 162. It verifies the
  exponential factor lost by projection to the nonvanishing factors.
  No large resultant is formed, and the control is not an integral cycle.
- The first-return orbit of 1 under the odd \(3x+9829\) map,
  with \(K=777,A=1524\), for the reduced-numerator countercontrol.
  All rows, unit-forcing rational edges, original gcd and denominator,
  primitivity, and the stated extrema are reconstructed exactly.
  The five small words above also test nested unit-translation
  commutators through depth 4 and the two-cut commutator identity.
- Moduli 5, 7, 11, 13, lengths 1 through 6, and Bernoulli parameters
  \(2/5,3/5\), for 48 independent comparisons between affine
  fixed-point enumeration and direct permutation-path propagation.
  These check double stochasticity, the Hilbert--Schmidt collision
  lower bound, and plus/minus conjugation. Explicit vectors at those
  moduli and 295 test the attained one-step mean-zero norm 1.
- The five mandatory words for binary expansion, original-gcd
  identity, exact translation order at the full conductor, and the
  primitive/repeated binary rotation count. The full-conductor trace
  census covers precisely
  \((K,A)=(3,5),(4,7),(5,8),(5,9),(6,10),(6,11),(7,12),
  (7,13),(8,13),(8,14),(8,15)\). Separate controls retain the
  eleven returning binary words at the negative cell \((7,11)\),
  the sixty returns modulo 5 versus zero modulo 295 at \((6,10)\),
  and the vacuous modulus-1 test. No full trace is enumerated above
  binary length 15.
- The exact integer bases and monotonic increments for the conditional
  trace consumer and norm-majorant obstruction at \(A=16384\).
  The universal tails use the displayed proofs and qualified L328
  width input, not sampling. The trace lower bound at L725 parameter
  \(n=128\) consumes its family theorem and checks the exact
  comparison \(3456^8>2\,3125^8\) and exponent 1557. It does
  not expand a 99072-letter word or a matrix at that original gcd.
- The five mandatory signed words for literal rank-two branch products,
  rational diagonalization, exact projector denominators, every cut
  identity, and integral centralizers. The commutation comparison
  enumerates diagonal and upper-right entries from \(-2\) to 2 and
  lower-left entries from \(-1\) to 1. Formal split matrices at
  \(9\le K\le24,A=2K-1\) check the exact eighth-power margin
  comparison and conjugators of heights 1, 5 and 21. The general
  counterfamily and matrix non-power result use their written proofs.
- Principal and mixed transpose/tensor minors in degrees 1 through 3,
  when enough states are available, on the five mandatory controls.
  Direct exact determinants are compared with their Vandermonde
  factorization, original-denominator bound and numerator scaling.
  The integral minus control additionally tests every degree from 1
  through 6: all six nonzero determinants are units modulo original
  139. Repeated trivial states give zero minors. No degree or height
  conclusion is inferred from these finite tests.
- All 210 binary words at \((K,A)=(6,10)\) and all 792 at
  \((7,12)\), for the exact original-gcd histograms and signed
  traces at every conductor divisor. Independent polynomial reduction
  modulo each cyclotomic polynomial checks the primitive-character
  sums, including the positive full-conductor trace \(T_{1909}=240\).
  The 70 words at the repeated-trivial boundary \((4,8)\) test both
  5-adic layers, since \(25\mid2^8-3^4=175\). Every mandatory
  word also retains its original-modulus identity and its different
  translation trace at the full modulus. A specified residue-multiset
  pair tests the information lost by keeping only proper-divisor counts;
  its alternative multiset is not asserted to consist of word values.
- The five mandatory controls for full-carrier integer-valued degrees,
  original quotients, and the first marked-lift annihilators. Their
  finite-field minimal degrees are \(3,7,2,2\) at the original
  primes \(5,139,11,71\). The rank-7 Krylov determinant is 129
  modulo 139; the exact lifted polynomial is evaluated at both
  \(\gamma\) and \(\gamma+139\) to test the failed transfer.
  Globally integral characteristic-polynomial certificates are checked
  on the denominator-one controls, with separate nonzero minus and
  zero repeated-trivial outcomes. Rational controls keep their
  original denominator and are not assigned a global certificate.
  The positive integral height comparison checks only the exact
  \((10/3)^4<2^7\) inequality and the base and doubling increment
  at \(K=32768\). Its universal conclusion uses the written
  proof and qualified L328 width input, not a census of cycles.
- All 25 elements and all 625 pairs of \(\mathbb F_{25}\), for
  the null polynomial and repaired divided difference. The ramified
  repeated-trivial cell \((K,A)=(20,40)\) retains the exact
  third 5-adic conductor layer. Its local factor
  \(\mathbb F_5[\epsilon]/(\epsilon^5)\) is checked on all
  3125 elements and the 3125 pairs of an element with its constant
  residue, not all pairs. Mutations omit the nilpotent power or
  the extra divided-difference multiplicity and fail explicitly.
- The literal coprime-denominator words \((r,s)=(8,9),(64,81)\),
  with \((K,A)=(432,720),(31104,51840)\). Every exponent,
  affine edge and normalized witness coordinate is retained.
  The original gcd is computed from the literal numerator and
  checked coprime to the complete reduced denominator. The second
  member has gcd bit length 50399 and denominator bit length 1442;
  the exact inequality \(g^8>2^{7A+8}\) forbids the proposed
  relation margin. Positive odd inverse lifts are checked at
  original-conductor precisions 1, 2 and 3. The all-parameter and
  all-precision claims use the written proofs.
- The five mandatory words for complete affine adjugate identities,
  primitive marked denominators, and clearing by the original gcd.
  Exact integer Smith forms compare ordinary homogeneous ideal
  pieces and their full ideal powers in degrees 1 through 4 at
  \((2)^2\), degrees 1 through 3 at \((2)^3\), and degree 2
  at the attained minus word. Every invariant factor is retained;
  these finite checks support the separate all-degree saturation proof.
- Every coordinate of the literal coprime-denominator words at
  \((r,s)=(8,9),(64,81)\) for their exact four-term zero relations,
  complete marked equations, denominators and original gcds. The
  second again forbids the relation margin. The repeated-trivial
  word at \(K=9\) supplies a separate integral zero control and
  the same strict margin comparison, retaining its two exceptions.
- Affine ideal grids in degrees 1 through 3 on all five mandatory
  words. Literal determinants over the complete balanced algebra are
  compared with their Vandermonde products, normalized full norms,
  Newton entries and original quotient classes. Degree-3 nonlinear
  grids on the attained minus and repeated-trivial controls check
  the full residual norm, a nonintegral cubic Newton entry, and the
  reduced denominator \(3^5\) of the factorial-normalized norm.
  The repeated-trivial residual is zero. The trace of \(h\) at
  the minus control is checked to be a unit modulo original 139.
- Scalar integer-valued repairs at scalar parameters \(n=1,3,5\) and
  degrees 1 through 4. Integer binomial determinants are compared
  with exact Vandermonde quotients, their positive residual and its
  stated height bound. Full rank-3 carrier norms retain the entire
  conductor exponent and residual factor. No positive integral
  survivor or uniform saving is inferred from these finite values.
- Quadratic and cubic substitutions on all five mandatory words.
  Exact cofactor polynomials, original quotients, integral reduction
  errors, first-layer residues and second-layer tests are compared
  with literal multiplication by \(h^{-1}\). Both ordered cut
  equations are checked. Full multiplication determinants test the
  single-cut correction and two-cut cancellation, including the named
  quadratic residual norm and bit length at the minus control.
  The two rational controls retain norm denominators \(59^6\)
  and \(26207^8\); identical trivial cuts give zero elements.
  All ten word/degree pairs satisfy the explicit substitution
  coefficient bound. The positive real-component nonvanishing,
  qualified tail and simultaneous-height results use the written
  proofs, not a numerical root test or finite extrapolation.

The first large-gcd word has its exact rational quotient pinned in the
checker as a mathematical witness value. This is not a file hash.
Deleting its decoration changes that quotient and destroys primitivity;
the corresponding mutation is checked. The four distinct obligatory
controls also distinguish conductor loss, original gcd 1, negative sign,
and the actual trivial exceptions.

The large scalar control is defined canonically by its word, original
\(g\), denominator \(q_w\), and the least positive odd inverse of
\(q_w\) modulo \(g\). This witness recipe is retained in
`util/shifted_resultants.py`; it does not depend on a discovery file.
The common forcing is checked to be 1 neither as an integer nor modulo
\(\Delta\). Replacing \(g\) by \(\Delta\), or describing the
lift as an integer \(3x+1\) cycle, would fail these checks.
No polynomial or resultant of degree 24960 is expanded. The proven
spacing bound and the checked original-gcd lower bound give the stated
budget contradiction. Similarly, the degree \(2^{625}\) is the
proved consequence of the checked valuation, not a polynomial computed
at that degree.

The input families are constructed directly by the displayed formulas
on [the family page](../large_gcd_families.md); they need no external
assets or discovery log. The new cofactor checks are in `util/cofactor.py`;
their universal arguments and exact failure scopes are on
[the unit-gap page](../unit_gap_cofactor.md) and
[the cyclic elimination page](../cyclic_cofactor_elimination.md).
All-parameter statements rely on the retained proofs. The finite replay
neither enumerates positive integral survivors nor proves the desired
short relation or minimum estimate by sampling.

The new rational witness, affine maps and finite trace calculations are
in `util/affine_trace.py`. Their scopes are stated on
[the unit-forcing tests](../unit_forcing_tests.md) and
[the affine trace page](../affine_trace.md). The operator-norm result
rules out the displayed majorants; it is not a failed computation of
the still-unproved direct trace upper bound.

The integral-splitting, tensor-minor and signed-block controls are in
the local helper util/integral_cancellation.py. Their complete arguments
and failure scopes are on [integral splitting](../integral_splitting.md),
[selected tensor minors](../selected_tensor_minors.md), and
[conductor trace cancellation](../conductor_trace_cancellation.md).
The character calculations use exact cyclotomic remainders, not
numerical phases. No full-modulus matrix at dimension 1909 or larger
is built. These tests reject specified suppliers; they do not prove
the open relation, an eventual cancellation theorem, or exhaustion of
all nonlinear operations.

The divided-polynomial and coprime-denominator checks are in
`util/divided_calculus.py`. They use literal quotient multiplication
over finite fields, exact fractions in the full power basis, and
integer characteristic polynomials. The proofs on
[division on the full carrier](../integer_valued_carrier.md) and
[conductor-local integrality](../conductor_local_integrality.md)
include all components and prime-power layers. A local integral value
is never promoted to a globally integral lift. These controls settle
the stated degree, transfer and relaxation failures; they supply no
quantitative improvement on the positive integral complement.

The coordinate and ideal-grid checks are in `util/auxiliary_points.py`.
The proofs on [coordinate saturation](../coordinate_polynomial_saturation.md)
and [ideal interpolation](../ideal_interpolation_grids.md) distinguish
the polynomial coordinate ring from the original algebra quotient.
The ring calculations retain every balanced basis coordinate and use
exact rational arithmetic. The degree-3 failed-division witness and
its norm factors are specified in the proof and reconstructed by the
checker. A coordinate zero is never declared a binomial, and neither
an integral determinant nor its nonzero norm is declared to have the
unproved height saving.

The substitution checks are in `util/ramified_substitution.py`.
The [complete argument](../ramified_substitution.md) distinguishes
operations on canonical representatives from ring endomorphisms.
Its error is tested before its correction, so formal multiplicity
cannot pass in place of actual divisibility. The original gcd and
signed cofactor remain explicit, and every norm uses the whole
rank-\(K\) rational algebra. The tests do not establish the
unproved conductor estimate or a binomial consequence of a zero norm.

`util/README.md` describes the files in `util/`.
