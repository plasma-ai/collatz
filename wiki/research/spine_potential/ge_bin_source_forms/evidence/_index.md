---
name: research/spine_potential/ge_bin_source_forms/evidence
title: "Exact finite evidence for binary source forms"
desc: "Exact source pencils, periodic Hankel minima, sign repairs and complete unchanged-source controls with retained mathematical inputs."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-29T00:47:11Z
---

# Exact finite evidence for binary source forms

[[research/spine_potential/ge_bin_source_forms/_index|..]]

[[research/spine_potential/ge_bin_source_forms/evidence/main.py|main.py]]: ...

***

This is author computational evidence for the
[[research/spine_potential/ge_bin_source_forms/_index|source-form argument]].
It checks finite instances and exact algebra, including the stated exact
periodic last minima. It proves neither GE_bin nor a universal supplier,
and makes no optimality claim for arbitrary selected forms.

From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/ge_bin_source_forms/evidence/main.py
~~~

The complete check runs in the prepared repository environment and is
intended to finish within several minutes. It uses Python integers, exact fractions, and python-flint
for integral Hermite and Smith forms and determinants. It makes no
network requests, writes no output files, and has no private inputs.
There is no reduced quick mode. Every obligation is explicit and
remains active under Python optimization; a failure exits nonzero.

## Inputs and coverage

The retained input `assets/fixtures.json` contains seven literal positive
sources and their digit words, 25 selected integer form rows, eleven
quotient cases, seven unit-evaluation rows, four integral corrections,
six cofactor rows, and the constant/rational/control-map fixtures.
Words and sources are retained as exact inputs, not regenerated from
randomness when checking. The selected forms were found by integer
lattice reduction with coefficient and rational-evaluation pricing;
the checker evaluates them directly and does not rerun that search.
The correction witnesses come from integral Hermite right inverses.
No search output banner or floating score is used as a certificate.

The input [assets/sign_selection.json](assets/sign_selection.json)
retains the common all-order difference-cone separator, its primitive
height-one tail repair, the complete ternary, sign-reversed and
quinary finite sources, the short-degree tail separator, and the
seven-square inverse-bound counterexample. It also holds the 186-digit
strict-potential word, two second-difference repairs, six exact rational
dual witnesses for structured unbalanced kernels, three degree-256
positive-tail forms, and the affine zero-line fixture with its original
public source path. These inputs came from finite lattice and cone
searches; the checker does not trust or rerun their discovery procedures.

The program checks:

- Both seven-step parity words, their affine endpoints, and their legal
  boundary-to-boundary residue classes for multipliers 3 and 5. It
  retains the next boundary condition as well as the seven parity guards.
- The unchanged ordinary source and every legal state needed for each
  selected row; literal zero residuals, exact evaluation, complete real
  height, source-coset or next-residual nonvanishing, and the horizon ceiling.
- Saturated integer kernels using a verified unimodular Hermite
  transformation; image congruences and indices under integral
  onto-ness; next-residual escape indices. All 512 length-nine words
  at degree 5 and fit length 3 are included as a finite algebra test.
- Unit evaluation at degrees 1, 2, 8, 32, 64, 126 and 256, and the
  full integral correction price on the fixed 18-digit source.
- Exact cofactors at sizes 4, 8, 16, 32, 64 and 96, including the
  zero minor; the determinant bound is checked as an integer inequality
  after squaring.
- The false nonzero-residual variant, the 11-cylinder correction
  obstruction, the two different past lifts, eight one-term sign
  cases, positive constant cylinders, and the source-preserving sign
  identity on nonconstant cylinders.
- The rational period-13 control in coset 106, the integer controls
  0 and -1, ternary sign reversal and quinary multiplier replacement.
- All eight exact forbidden-pattern inequalities for the smaller arc,
  and the periodic-root product valuation through word length seven.
- Rational rank and nonvanishing versus integer onto-ness on all
  512 length-nine words, including the nononto Smith witness.
  The period-63 XOR control separates window uniqueness from onto-ness.
- Every supported first Hankel determinant jump among length-12 words:
  3,748 jumps, with their intervening zero determinants.
- Strict separation of every degree-allowed finite-difference cone
  on the retained normal five-square example, the exact repair
  identity, the geometric short-degree separator, and the failed
  inverse estimate. All comparisons use exact arithmetic.
- Saturated integral kernels and rational dual pairings certifying
  intrinsic last-minimum lower bounds at sizes 16 through 128.
  Cheap positive forms on these same words show that selecting one
  useful direction differs from controlling an entire basis.
- Literal rejection of both root and nonroot vanishing forms,
  positive replacements, the identity between the two descriptions
  of the affine source, and the negative rational periodic control.
  The finite terminal-shadow checks keep the complete source.

The proofs of compactness, the probability-one assertion, the infinite
small-arc consequence, and the universal quotient and correction lemmas
remain mathematical arguments on their claim pages. Their retained
finite tests are not substitutes for those arguments or independent
adversarial verification. The same limitation applies to the unbounded
normal-index theorem and the general tail-cone existence argument:
their proofs are on L10501 and L10504. Neither the useful degree bound
nor the integral coefficient-price supplier is established by this evidence.

## Source-pencil inputs and checks

The input [assets/source_pencil.json](assets/source_pencil.json) retains the
18-digit affine source and its zero form, seven diagonal zero forms, six
fixed source windows with sign, boundary and short-form witnesses, a literal
96-digit word with cofactor witnesses, the period-plus-one-error modular
lifting obstruction, and root-division, wrong-sign and native control-map
inputs. These are exact mathematical inputs selected from finite lattice,
cofactor and direct polynomial constructions, not saved success logs.
Computed price scores and floating logarithms are not certificate inputs.

The additional checker recomputes pencil and formal-product identities,
Wronskians, coprimality, rational completions and complete source prices.
It verifies the primitive denominator obstruction by an exact matrix-vector
identity and a gcd, then checks both modular and sign repairs. It also
replays constant, sign-reversed and quinary controls with their native
moduli, verifies licensed root division and the price inequalities, and
checks all 4,680 binary words of lengths 3, 6, 9 and 12. For that small
complete domain it constructs saturated kernels and reduces them to obtain
an explicit short witness. It does not assert that lattice reduction finds
such a witness universally. Large discovery searches are not rerun.

The proofs of L10506--L10508 and L10511--L10512 are written mathematical
arguments. The finite tests do not prove their infinite clauses or the
remaining joint sign/content supplier. The exact finite witnesses are the
refutations of the stated local inferences L10509--L10510, with their
restricted scope preserved on the claim pages.

## Hankel and separated-support inputs

The input `assets/hankel_skew.json` retains the exact last minima for the
quadratic-residue periods 31,127,503,2039,4091,6007, three literal words
with eight distinct dependent blocks, and ordinary 3/2 sources and shifts.
The checker reconstructs each full primitive cyclic null vector by a
quadratic polynomial inverse, checks its actual content and correlation,
and verifies the decisive GE-rate comparison by integer arithmetic. The
period-6007 positive coset lift is reconstructed and all its transitions
are checked with its full source height. It is not an infinite source.

The same module checks source recovery at a common bound, the unchanged
large lifts with identical prefixes, and the exact shifted-state identities.
It checks the denominator-zero counterexample to unqualified Pade accuracy,
the six-defect fixed-period obstruction, its doubled-period repair, the
large five-defect endpoint and the eight-block positive forms. Constants
0,-1 and the sign-reversed constant 1 retain zero values. The probability
countermodel has a written proof; the executable leg checks its exact
rational inequalities and overlapping-match counts. All decisive checks
are integer or rational and remain active under optimization.

The proofs of L10513--L10515, L10517--L10518 and the probabilistic
refutation L10519 are mathematical arguments on their claim pages.
The explicit inverse and minimum comparison certify L10516's finite
counterexample. Neither this evidence nor the rank and probability controls
supply the unresolved source-conditioned multiscale implication.
