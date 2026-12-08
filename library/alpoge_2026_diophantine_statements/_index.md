---
name: alpoge_2026_diophantine_statements
title: "Alpöge: Forty-one Lean 4 statements in Diophantine geometry and analytic number theory"
desc: |
  A statements-only Lean 4 archive (41 files, 7,424 lines, each ending in
  sorry) presenting explicit effective formulations of major conjectures in
  Diophantine approximation, Diophantine geometry, analytic number theory,
  additive combinatorics, and linear recurrences. Provisional conditional
  premises only: proofs are unreleased and nothing has been rebuilt here.
tags: []
sources: []
license: unstated
created: 2026-12-08T04:01:52Z
updated: 2026-12-08T06:51:44Z
---

# Alpöge: Forty-one Lean 4 statements in Diophantine geometry and analytic number theory

[[_index|..]]

[[alpoge_2026_diophantine_statements/abc_inequality_fields|abc_inequality_fields]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (AbcInequalityFields.lean). Conjunction of three effective
number-field abc inequalities: all-degree and fixed-degree sharp forms
with explicit tower constants, plus an all-degree form with radical slope
1 + 1/(t+1) and polylogarithmic degree error.

[[alpoge_2026_diophantine_statements/abc_inequality_rationals|abc_inequality_rationals]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (AbcInequalityRationals.lean). Effective Masser-Oesterlé abc
inequality over Z with explicit triple-exponential constant
tower(3, 12n + 90) at exponent 1 + 1/(n+1).

[[alpoge_2026_diophantine_statements/abc_inequality_relative|abc_inequality_relative]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (AbcInequalityRelative.lean). Conjunction of three number-field abc
inequalities: fixed-relative-degree form over a base field k, all-degree
slope 2 + 1/(t+1) form with single-exponential additive constant, and
all-degree slope 1 + 1/(t+1) form with doubly exponential discriminant slope.

[[alpoge_2026_diophantine_statements/artin_holomorphy|artin_holomorphy]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(ArtinHolomorphy.lean, 62 lines, theorem statement : Statement := sorry;
proofs unreleased). States Artin's holomorphy conjecture: for every finite
Galois extension L/K of number fields and every nontrivial irreducible
finite-dimensional complex representation rho of Gal(L/K), local Euler
factors exist at every nonzero prime v of O_K and their Euler product on
Re(s) > 1 extends to an entire function on C.

[[alpoge_2026_diophantine_statements/bogomolov_miyaoka_yau|bogomolov_miyaoka_yau]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (BogomolovMiyaokaYau.lean). Effective arithmetic Bogomolov-Miyaoka-Yau
and orbifold Miyaoka-Yau-Tan inequalities for smooth curves of genus g >= 2
over number fields, with Turing-computable constant A(g, d, n) and six
structural consistency/non-vacuity conjuncts.

[[alpoge_2026_diophantine_statements/bombieri_lang_conjecture|bombieri_lang_conjecture]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (BombieriLangConjecture.lean). Conjunction of four theorems: weak
Bombieri-Lang, effective Bombieri-Lang with ack(17, g+5) height and
exceptional-locus bounds, strong Lang-Vojta over finitely generated rings
of characteristic 0, and Lang's finiteness conjecture for Brody-hyperbolic
projective varieties.

[[alpoge_2026_diophantine_statements/bombieri_lang_heights|bombieri_lang_heights]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (BombieriLangHeights.lean). Conjunction of 10 effective height
theorems (WithForms, FromEquations, ExplicitlyComputed): projective and
logarithmic general-type, special-locus, and Kobayashi-hyperbolic height
bounds (ack 17 to ack 21) plus a partial-recursive hyperbolic height
algorithm.

[[alpoge_2026_diophantine_statements/bombieri_lang_hypersurface|bombieri_lang_hypersurface]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (BombieriLangHypersurface.lean). Effective single-hypersurface
Bombieri-Lang bounds packing all F-rational points over all number fields
with [F:Q] <= d and |Delta_F| <= D into one explicit integer hypersurface
Psi, plus GeneralOver and SizedDataExist.

[[alpoge_2026_diophantine_statements/class_groups_and_fields|class_groups_and_fields]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(ClassGroupsAndFields.lean, 142 lines, theorem statement : Statement := sorry;
proofs unreleased). Simultaneously states explicit tower-5/6 upper bounds for
five arithmetic-statistics conjectures: number fields unramified outside m,
discriminant multiplicity, nearly-linear degree-d field counting, the weak
Malle upper bound, and the l-torsion conjecture for ideal class groups.

[[alpoge_2026_diophantine_statements/dedekind_conjecture|dedekind_conjecture]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(DedekindConjecture.lean, 26 lines, theorem statement : Statement := sorry;
proofs unreleased). States both Dedekind's conjecture (zeta_K(s)/zeta_k(s)
extends to an entire function for every extension K/k of number fields) and
the compositum quotient (zeta_{KM}(s) zeta_{K cap M}(s) / (zeta_K(s)
zeta_M(s)) extends to an entire function for all finite subfields K, M of
Qbar).

[[alpoge_2026_diophantine_statements/effective_faltings|effective_faltings]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (EffectiveFaltings.lean). Effective height bound for rational points
off infinite translated abelian subvarieties on subvarieties of abelian
varieties, with Turing-computable constant a(b) <= ack(17, b + 5) and
non-vacuity witness AdditionLawsExist.

[[alpoge_2026_diophantine_statements/effective_faltings_cosets|effective_faltings_cosets]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (EffectiveFaltingsCosets.lean). Effective integral-point height
bounds off cosets (CosetsUniform, <= ack 16), explicit coset decomposition
with height-bounded basepoints (CosetListWith, <= ack 18), and
single-exponential coset-defining degree bounds (g + 2)^(2(g + 2)^2) for abelian
and semi-abelian varieties (including tori G_m^d).

[[alpoge_2026_diophantine_statements/effective_mordell|effective_mordell]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(EffectiveMordell.lean, 123 lines, theorem statement : Statement := sorry;
proofs unreleased). States the Effective Mordell Conjecture for arbitrary
(possibly singular) geometrically irreducible affine plane curves G(X, Y) = 0
of geometric genus >= 2 over number fields K of degree d, with explicit
coordinate height bound (15 delta d)^(2*10^9 d)(1 + H + log |Delta_K|) +
(15 delta d)^(4*10^16 d), together with equivalence of valuation-theoretic
and scheme-theoretic genus.

[[alpoge_2026_diophantine_statements/effective_mordell_sharp|effective_mordell_sharp]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(EffectiveMordellSharp.lean, 126 lines, theorem statement : Statement :=
sorry; proofs unreleased). States four sharp effective height theorems:
SmoothPlane, Superelliptic, AllDegrees.Mordell, and AllDegrees.Siegel
(2g + n > 2), with elementary polynomial-in-delta (delta^(2^420)),
polylogarithmic-in-degree ((1 + log [K:Q])^(2^55)), and linear-in-S/H bounds.

[[alpoge_2026_diophantine_statements/effective_ridout|effective_ridout]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (EffectiveRidout.lean). Effective Ridout bound for S-adic
rational approximation to real algebraic irrationals of degree d >= 2,
with explicit threshold ridoutExplicit(d, t).

[[alpoge_2026_diophantine_statements/effective_roth|effective_roth]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (EffectiveRoth.lean). Effective Roth theorem for real algebraic
irrationals of degree e >= 2 with single-exponential threshold
rothExplicitThreshold(e, n) = 2^(2^64 * (n+1)^6 * (floor(log_2(e(n+1))) + 2)^5).

[[alpoge_2026_diophantine_statements/effective_shafarevich|effective_shafarevich]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(EffectiveShafarevich.lean, 104 lines, theorem statement : Statement :=
sorry; proofs unreleased). States the Effective Shafarevich Conjecture for
smooth proper geometrically integral curves C/F of genus g >= 2 with good
reduction outside a finite prime set S: F(C) admits a birational plane model
of total degree <= 8g - 8 and coefficient-height sum <= ack(28, g + [F:Q] + 5) *
conductorSize(F, S).

[[alpoge_2026_diophantine_statements/effective_subspace|effective_subspace]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (EffectiveSubspace.lean). Effective Schmidt Subspace Theorem with
single-exponential height threshold singleBound(r, R, d, n) and explicit
hyperplane height bound h_proj(y) <= 4^r (r+1)^2 (1 + h(L)) independent of
T, D_K, and n.

[[alpoge_2026_diophantine_statements/erdos_szemeredi|erdos_szemeredi]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (ErdosSzemeredi.lean). Effective 3-set asymmetric and h-fold
Erdős-Szemerédi sum-product inequalities over number fields of degree <= d,
with explicit tower-9 thresholds and constants.

[[alpoge_2026_diophantine_statements/extended_riemann_hypothesis|extended_riemann_hypothesis]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(ExtendedRiemannHypothesis.lean, 16 lines, theorem statement : Statement :=
sorry; proofs unreleased). States the Extended Riemann Hypothesis together
with Hecke's analytic continuation: for every number field F, (s - 1)
zeta_F(s) extends from Re(s) > 1 to an entire function Z : C -> C whose zeros
in Re(s) > 0 all satisfy Re(s) = 1/2.

[[alpoge_2026_diophantine_statements/four_term_equation|four_term_equation]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (FourTermEquation.lean). Uniform effective height bound for
sum_{i=0}^3 c_i x_i^N = 0 off the trivial lines over any number field F
for all N >= 7 with N != 8, using Ackermann level-13 constants.

[[alpoge_2026_diophantine_statements/fueter_polya_conjecture|fueter_polya_conjecture]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(FueterPolyaConjecture.lean, 284 lines, theorem statement : Statement :=
sorry; proofs unreleased). States five results: the Fueter-Pólya conjecture
(Cantor polynomials are the unique polynomial bijections N^2 -> N), no
f in Q[X,Y] maps Z^2 onto N, no polynomial bijection Z^2 -> Z or Q^2 -> Q,
and injectivity of (x, y) |-> x^n + 3 y^n on Q^2 for all odd n > 24 + 2 *
termsConst.

[[alpoge_2026_diophantine_statements/fueter_polya_explicit|fueter_polya_explicit]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(FueterPolyaExplicit.lean, 21 lines, theorem statement : Statement := sorry;
proofs unreleased). States that for every odd natural number n >= tower(6,
421), the polynomial map (x, y) |-> x^n + 3 y^n from Q x Q to Q is injective,
resolving Harvey Friedman's problem with a single-expression explicit bound.

[[alpoge_2026_diophantine_statements/height_conjecture|height_conjecture]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(HeightConjecture.lean, 312 lines, theorem statement : Statement := sorry;
proofs unreleased). States the Faltings Height Conjecture (generalized Szpiro
conjecture) for abelian varieties A/K of dimension g with sharp leading slope
g/2 + 1/(n+1) and additive constant ack(28, g + n + d + 5), together with
Néron-model stability, semiabelian stability, SlopeSharp, and
AllVarietiesOccurInFamilies.

[[alpoge_2026_diophantine_statements/lang_silverman_conjecture|lang_silverman_conjecture]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(LangSilvermanConjecture.lean, 381 lines, theorem statement : Statement :=
sorry; proofs unreleased). States the uniform higher-dimensional
Lang-Silverman Height Lower Bound Conjecture, unstable ground-field Néron
height and regulator bounds (OverGround), and uniform non-torsion height gap
and lattice-point count (HeightGap), with polynomial-in-degree constant
B(g, d) = (2 d)^(ack(32, g)) uniform over all ample projective embeddings.

[[alpoge_2026_diophantine_statements/mordell_plane_curves|mordell_plane_curves]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(MordellPlaneCurves.lean, 72 lines, theorem statement : Statement := sorry;
proofs unreleased). States the Effective Mordell coordinate height bound
max(h(x), h(y)) <= (15 delta [K:Q])^(2*10^9 [K:Q])(1 + eta + log |Delta_K|) +
(15 delta [K:Q])^(4*10^16 [K:Q]) for geometrically irreducible affine plane
curves of valuation-theoretic genus >= 2 over number fields K.

[[alpoge_2026_diophantine_statements/polynomial_values|polynomial_values]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (PolynomialValues.lean). Conjunction of three bivariate polynomial
theorems: O(N / sqrt(log N)) value density for polynomials bounded below on
Z^2, degree-2 rigidity for bijections from any real lattice sector onto N,
and rational-slope rigidity for sector packings y <= alpha x.

[[alpoge_2026_diophantine_statements/serre_uniformity_question|serre_uniformity_question]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(SerreUniformityQuestion.lean, 113 lines, theorem statement : Statement :=
sorry; proofs unreleased). States four explicit uniformity bounds for the
mod-p Galois representation of non-CM elliptic curves over number fields F:
SL_2(F_p) containment (and GL_2(F_p) surjectivity when p does not divide D_F)
above 2^(2^(2^20)) * d^4, a doubly-exponential-in-d^2 strong uniformity
bound, a discriminant-dependent bound, and GL_2(F_p) surjectivity over Q for
all primes p > 2^(2^161).

[[alpoge_2026_diophantine_statements/shafarevich_varieties|shafarevich_varieties]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(ShafarevichVarieties.lean, 245 lines, theorem statement : Statement :=
sorry; proofs unreleased). States effective Shafarevich height and count
bounds for smooth projective hypersurfaces of degree d >= 3
(Javanpeykar-Loughran) and higher-dimensional projective varieties of general type
(birational finiteness, plus isomorphism finiteness for canonically polarized
varieties and minimal surfaces of general type), with existential computable
exponent G.

[[alpoge_2026_diophantine_statements/sharp_mordell_conjecture|sharp_mordell_conjecture]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(SharpMordellConjecture.lean, 787 lines, theorem statement : Statement :=
sorry; proofs unreleased). States Vojta's Sharp Mordell Conjecture /
Arakelov-Vojta psi-class discriminant-height inequality across 8 packages
with sharp leading slope 1 + eps and explicit Ackermann constants ack(16,
s + 5) (genus 0, including sharp ABC over number fields via LineHeightWith 3)
and ack(19, s + 5) (genus >= 1).

[[alpoge_2026_diophantine_statements/skolem_positivity|skolem_positivity]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(SkolemPositivity.lean, 215 lines, theorem statement : Statement := sorry;
proofs unreleased). States 10 results on integer linear recurrence sequences:
class-form existence and multiplicity bound modulo skolemPeriod(k), an
effective sign-dominance threshold for all integer LRS, decidability of
positivity and ultimate positivity for all simple LRS (arbitrary order), all
simple-dominant LRS, all order-<=5 LRS, and all tame LRS outside the exact
Ouaknine-Worrell critical class (dominantCount = 6 and IsCriticalClass 7).

[[alpoge_2026_diophantine_statements/skolem_problem|skolem_problem]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(SkolemProblem.lean, 183 lines, theorem statement : Statement := sorry;
proofs unreleased). States 7 results resolving the Skolem Problem and
effective Skolem-Mahler-Lech theorem for all orders N (with explicit
height-polynomial, tower-6-in-N! bound skolemExplicit) and the Simple
Positivity Problem for all orders k (with explicit threshold
signsExplicit(k, H) = tower(7, k! + H + 490)).

[[alpoge_2026_diophantine_statements/szpiro_conjecture|szpiro_conjecture]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (SzpiroConjecture.lean). Effective Szpiro inequality over number
fields (tame conductor, computable tower constant) and over Q (exact
Tate/Ogg conductor, modified Frey-Szpiro bound on max(|c_4|^3, c_6^2, 1728|Delta|)).

[[alpoge_2026_diophantine_statements/szpiro_conjecture_sharp|szpiro_conjecture_sharp]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (SzpiroConjectureSharp.lean). Double-exponential number-field Szpiro,
j-invariant height, and generalized Szpiro bounds, plus rational modified
Szpiro, Faltings height, and Tamagawa product bounds.

[[alpoge_2026_diophantine_statements/torsion_conjecture|torsion_conjecture]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(TorsionConjecture.lean, 90 lines, theorem statement : Statement := sorry;
proofs unreleased). States a uniform hexation-exponent polynomial-in-d bound
(ack(6, g + 9) * d)^(ack(6, g + 9)) on the torsion subgroup of every abelian
variety A/K of dimension <= g over K * Q^CM (and hence over K) whenever
[K : Q] <= d, together with CMFieldProperties for roots of unity and totally
real / CM fields.

[[alpoge_2026_diophantine_statements/uniform_bombieri_lang|uniform_bombieri_lang]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (UniformBombieriLang.lean). Completely coefficient-independent
uniform Bombieri-Lang bounds (Uniform, Lang, Count) with B = ack(23, sigma + 1)
over arbitrary extensions K / Q(t) of degree <= sigma and arbitrary
transcendence degree.

[[alpoge_2026_diophantine_statements/uniform_mordell_count|uniform_mordell_count]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(UniformMordellCount.lean, 75 lines, theorem statement : Statement := sorry;
proofs unreleased). States the Effective Uniform Mordell Conjecture: for
every number field F and every smooth proper geometrically integral curve C/F
of genus g >= 2, |C(F)| in N_infty is bounded by degreeBound(g + [F:Q]),
where degreeBound = jump^[16] (fun b => ack (4*b + 21) (b + 5)).

[[alpoge_2026_diophantine_statements/uniform_mordell_count_sharp|uniform_mordell_count_sharp]]: A provisional statements-only premise from Alpöge's statements_only.tar.gz
(UniformMordellCountSharp.lean, 118 lines, theorem statement : Statement :=
sorry; proofs unreleased). States both Sharp Uniform Mordell (|C(F)| <=
ack(11, g + [F:Q] + 5) for every smooth curve C/F of genus g >= 2) and
Effective Strong Uniformity / Caporaso-Harris-Mazur (if |C(F)| > ack(18,
g + 5), then C admits an explicit bivariate model of bidegree <= ack(18,
g + 5) and height <= ack(18, g + [F:Q] + 5) * (1 + log |Delta_F|)).

[[alpoge_2026_diophantine_statements/vojta_conjecture|vojta_conjecture]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (VojtaConjecture.lean). Effective 1-truncated Vojta conjecture for
smooth proper varieties with reduced normal-crossings boundary and big
divisor, giving elementary tower-5 / tower-3 constants (no Ackermann
functions), sharp coefficient 1 on d(F) for bounded degree, and an
all-degree inequality with a single F-independent exceptional locus.

[[alpoge_2026_diophantine_statements/zilber_pink_conjecture|zilber_pink_conjecture]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (ZilberPinkConjecture.lean). Full qualitative and effective
Zilber-Pink conjecture for both pure and mixed Shimura varieties (including
the pure algebraic torus G_m^d), bounding the count and defining weight of
all optimal subvarieties by ack(22, delta + s + 1) (pure) and
ack(26, delta + s + 1) (mixed).

[[alpoge_2026_diophantine_statements/zilber_pink_heights|zilber_pink_heights]]: Provisional statements-only premise from Levent Alpöge's statements_only
archive (ZilberPinkHeights.lean). Effective height and count bounds for
optimal subvarieties in pure Shimura varieties (sub-polynomial D^(1/e)
counts, polynomial D^kappa special complexity, model-independent
AnyModelBounds for 3 | M) and mixed Shimura varieties (including tori
G_m^d, CutOutOverIntegers at ack(26, b + s + 1)).

***

Levent Alpöge, a statements-only Lean 4 archive hosted at
<https://alpo.ge/statements_only.tar.gz> (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
containing 41 standalone `.lean` files totaling 7,424 lines, each
declaring `def Statement : Prop` and `theorem statement : Statement := sorry`.
No proofs, Lake build artifacts, or paper accompany the archive. No file
of this source is held in this repository: no license on record permits
its redistribution, and this card and its child pages cite only the
archive URL and SHA-256 digest above.

## Source and terms

**Archive and contents.** The tarball unpacks 41 Lean 4 statement files
(`AbcInequalityFields.lean` through `ZilberPinkHeights.lean`) built
against Mathlib 4 (`NumberField`, `Height`, `IsDedekindDomain`,
`WeierstrassCurve`, `AlgebraicGeometry.Scheme`, `Representation`,
`Computability.ack`, and related libraries).

**Terms.** The archive prints no license or rights notice; the term
recorded here is therefore `unstated`. Following the repository's policy
for unlicensed Lean declarations (as in
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the November 2026 Riemann hypothesis card]]),
child result pages quote only Lean declaration headers (never raw
definition or structure bodies) and restate every definition and
proposition in ordinary mathematical prose and LaTeX.

## Standing

**Provisional statements-only premise.** Every file in
`statements_only.tar.gz` terminates with `theorem statement : Statement := sorry`.
Proofs are unreleased, no local build or kernel replay has verified any
proof, and no independent verification record exists. Within this
repository, the 41 statements are recorded as provisional conditional
premises (`L13636`–`L13676` under
[[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/_index|theory/spine_potential/alpoge_2026_diophantine_statements]])
solely to support conditional Collatz research. Every downstream theorem
or research claim that depends on any of `L13636`–`L13676` holds
conditionally on the corresponding statement(s) unless and until proofs
are released and independently verified.

**Read status: claims checked.** All 41 files (7,424 lines) were audited
line by line against Mathlib 4 definitions, height normalizations,
division coercions, and junk-value edge cases (`finsum`, `sInf`,
`ENat.card`, `Module.rank` vs. `finrank`, `WithZero.exp`/`log`,
`HahnSeries.order`, and `ack`). The audit found **0 defective, vacuous,
or broken statements**, **30 `CLEAN`**, and **11 `MINOR QUIRK`** (all
mathematically sound and usable downstream, subject to the recorded
naming, indexing, or regime notes below).

## Scope and statement-fidelity register

All 41 statements are indexed below in alphabetical order by source
filename, with their provisional theory IDs (`L13636`–`L13676`), child
page slugs, line counts, audit verdicts, and concise content/quirk
summaries.

| ID | Source file | Child slug | Lines | Verdict | Summary and recorded quirks |
|---|---|---|---:|---|---|
| `L13636` | `AbcInequalityFields.lean` | `abc_inequality_fields` | 89 | `MINOR QUIRK` | Effective number-field $abc$ (all-degree and fixed-degree). Quirk: conjunct 2 strictly implies conjunct 1; conjunct 3 (`BoundedDegree.InequalityFixedDegree`) quantifies over all degrees. |
| `L13637` | `AbcInequalityRationals.lean` | `abc_inequality_rationals` | 51 | `CLEAN` | Effective rational $abc$: coprime $a + b = c$ satisfies $c \le \operatorname{tower}(3, 12n + 90)\,\operatorname{rad}(abc)^{1 + 1/(n+1)}$. |
| `L13638` | `AbcInequalityRelative.lean` | `abc_inequality_relative` | 72 | `CLEAN` | Fixed-degree relative $abc$ plus all-degree `SlopeTwoExplicit` (single-exponential log constant at slope $2 + \frac{1}{t+1}$) and `SlopeOneExplicit` (slope $1 + \frac{1}{t+1}$). |
| `L13639` | `ArtinHolomorphy.lean` | `artin_holomorphy` | 62 | `CLEAN` | Artin's holomorphy conjecture: entire continuation of the Artin $L$-function of every nontrivial irreducible complex Galois representation of a finite Galois extension of number fields. |
| `L13640` | `BogomolovMiyaokaYau.lean` | `bogomolov_miyaoka_yau` | 331 | `CLEAN` | Arithmetic Bogomolov–Miyaoka–Yau / Parshin–Moret-Bailly inequalities for stable nodal models of smooth curves of genus $g \ge 2$ over number fields, with computable constant $A(g, d, n)$. |
| `L13641` | `BombieriLangConjecture.lean` | `bombieri_lang_conjecture` | 228 | `CLEAN` | Bombieri–Lang and Lang–Vojta over finitely generated rings, with explicit exceptional-locus degree/count bounds (`ack 17`). |
| `L13642` | `BombieriLangHeights.lean` | `bombieri_lang_heights` | 428 | `MINOR QUIRK` | Explicit height bounds and algorithms for varieties of general type and logarithmic pairs (`ack 17`–`ack 21`). Quirk: helper `truncCount`/`count` use `finsum` returning $0$ on $D$ (harmless to `Statement`), and sections mix relative vs. absolute `logHeight`. |
| `L13643` | `BombieriLangHypersurface.lean` | `bombieri_lang_hypersurface` | 194 | `CLEAN` | Explicit Bombieri–Lang bounds specialized to smooth projective hypersurfaces of general type across bounded-degree/discriminant fields (`ack 17`/`ack 19`). |
| `L13644` | `ClassGroupsAndFields.lean` | `class_groups_and_fields` | 142 | `MINOR QUIRK` | Explicit $\ell$-torsion class-group bounds, unramified extension counts, and Malle upper bounds. Quirk: counts subfields in $\overline{\mathbb{Q}}$ (stronger than isomorphism classes); `fiveExponentialsConstant` is tower-6 in $d$; `NearlyLinearWith` is redundant with `MalleUpperWith` at $a = 1$; `UnramifiedOutsideWith` uses $m$ in place of $\operatorname{rad}(m)$. |
| `L13645` | `DedekindConjecture.lean` | `dedekind_conjecture` | 26 | `CLEAN` | Entire continuation of $\zeta_L/\zeta_K$ (`Quotient`) and $\zeta_{KM}\zeta_{K \cap M}/(\zeta_K\zeta_M)$ (`Compositum`) for number fields. |
| `L13646` | `EffectiveFaltings.lean` | `effective_faltings` | 124 | `CLEAN` | Effective Faltings height bound for rational points on subvarieties of abelian varieties without translates of positive-dimensional abelian subvarieties (`ack 17`). |
| `L13647` | `EffectiveFaltingsCosets.lean` | `effective_faltings_cosets` | 433 | `CLEAN` | Effective semi-abelian Mordell–Lang / Faltings coset decomposition (`CosetsUniform`/`CosetListWith`, covering $\mathbb{G}_m^d$, `ack 16`–`ack 18`). |
| `L13648` | `EffectiveMordell.lean` | `effective_mordell` | 123 | `CLEAN` | Effective Mordell height bound for affine plane curves of geometric genus $\ge 2$, plus valuation/scheme genus equivalence (`PlaneGenus`). |
| `L13649` | `EffectiveMordellSharp.lean` | `effective_mordell_sharp` | 126 | `CLEAN` | Sharp effective Mordell (plane, superelliptic, all-degree) and all-degree effective Siegel $S$-integral height bound ($2g + n > 2$) with elementary poly-$\delta$, polylog-$d$, linear-in-$H$ and linear-in-$\sum_{v \in S}\log N(v)$ scaling. |
| `L13650` | `EffectiveRidout.lean` | `effective_ridout` | 55 | `CLEAN` | Effective $S$-adic Ridout bound for real algebraic irrationals of degree $d \ge 2$ (`ridoutExplicit`). |
| `L13651` | `EffectiveRoth.lean` | `effective_roth` | 29 | `CLEAN` | Effective Roth bound for real algebraic irrationals of degree $d \ge 2$, with single-exponential / quasi-polynomial-in-$d$ cutoff. |
| `L13652` | `EffectiveShafarevich.lean` | `effective_shafarevich` | 104 | `MINOR QUIRK` | Effective Shafarevich height bound for smooth curves of genus $g \ge 2$ with good reduction outside $S$ (`ack 28`). Quirk: `conductorSize` divides $\sum_{l \in S}\log N(l)$ by $[F:\mathbb{Q}]$ while leaving $\log|\Delta_F|$ unnormalized. |
| `L13653` | `EffectiveSubspace.lean` | `effective_subspace` | 77 | `MINOR QUIRK` | Explicit effective Schmidt Subspace Theorem over any number field $K$, $r \ge 2$, with `singleBound` height cutoff and explicit hyperplane height $h_{\mathrm{proj}}(y) \le 4^r(r+1)^2(1 + h(L))$. Quirk: `relativeLogHeight` is multiplicative and `affineHeight` is actually projective absolute log height; `singleBound (n R d t)` swaps parameter names (`n` = vector dim $r$, `t` = precision $n$). |
| `L13654` | `ErdosSzemeredi.lean` | `erdos_szemeredi` | 65 | `CLEAN` | Effective three-set and $h$-fold Erdős–Szemerédi sum-product bounds over number fields (`tower 9` constants). |
| `L13655` | `ExtendedRiemannHypothesis.lean` | `extended_riemann_hypothesis` | 16 | `CLEAN` | Extended Riemann Hypothesis for every number field $F$: $(s - 1)\zeta_F(s)$ extends to an entire function whose every zero in $\operatorname{Re}(s) > 0$ lies on $\operatorname{Re}(s) = 1/2$. |
| `L13656` | `FourTermEquation.lean` | `four_term_equation` | 39 | `MINOR QUIRK` | Explicit height bound for off-diagonal solutions to the Fermat-type diagonal equation $\sum_{i=0}^3 c_i x_i^N = 0$ ($N \ge 7, N \ne 8$, `ack 13`). Quirk: omits $N = 8$ explicitly and allows one coordinate $x_i = 0$ (yielding 3-term generalized Fermat). |
| `L13657` | `FueterPolyaConjecture.lean` | `fueter_polya_conjecture` | 284 | `MINOR QUIRK` | Fueter–Pólya pairing-polynomial conjecture and related diagonal-equation bounds. Quirk: wraps `RatInjective` in a redundant equality quantifier; unsimplified `kappa1`–`kappa41` chain (~tower 8–9, subsumed by `L13658`); mixes $\mathbb{R}$ and $\mathbb{Q}$ rings losslessly. |
| `L13658` | `FueterPolyaExplicit.lean` | `fueter_polya_explicit` | 21 | `CLEAN` | Explicit `tower(6, 421)` bound for the diagonal equation $x_1^n + 3y_1^n = x_2^n + 3y_2^n$ (sharpening `L13657`'s fifth conjunct). |
| `L13659` | `HeightConjecture.lean` | `height_conjecture` | 312 | `CLEAN` | Effective Faltings Height Conjecture for $g$-dimensional abelian varieties with sharp slope $g/2$ and `SlopeSharp` (`ack 28`). |
| `L13660` | `LangSilvermanConjecture.lean` | `lang_silverman_conjecture` | 381 | `CLEAN` | Uniform Lang–Silverman canonical-height lower bound, height gap, lattice point count, and regulator bound for abelian varieties (`(2d)^(ack 32 g)`). |
| `L13661` | `MordellPlaneCurves.lean` | `mordell_plane_curves` | 72 | `CLEAN` | Effective Mordell bound for affine plane curves of geometric genus $\ge 2$ (exact reformulation of `L13648`'s `Plane` conjunct). |
| `L13662` | `PolynomialValues.lean` | `polynomial_values` | 58 | `CLEAN` | Landau $O(N/\sqrt{\log N})$ value-count bound for binary polynomials and Fueter–Pólya sector packing. |
| `L13663` | `SerreUniformityQuestion.lean` | `serre_uniformity_question` | 113 | `CLEAN` | Effective Serre uniformity over $\mathbb{Q}$ (`2^2^161`) and uniform $O(d^4)$ Galois-image bounds over all number fields (`2^2^2^20`) for non-CM elliptic curves. |
| `L13664` | `ShafarevichVarieties.lean` | `shafarevich_varieties` | 245 | `MINOR QUIRK` | Effective Shafarevich finiteness for smooth hypersurfaces ($d \ge 3$) and general-type/rigid projective varieties (existential `Computable G`). Quirk: `SmoothCase.IsSmooth` requires linear nondegeneracy; `GoodOutside` requires embedded smooth reduction; `General` allows reducible $\chi = 0$ containing the birational model among $\le \kappa$ components. |
| `L13665` | `SharpMordellConjecture.lean` | `sharp_mordell_conjecture` | 787 | `CLEAN` | Vojta's sharp Mordell / $\psi$-class height inequality on $\overline{\mathcal{M}}_{g,n}$ with leading slope $1 + \varepsilon$ (`ack 16`–`ack 19`, `nestedBound 22`–`24`). |
| `L13666` | `SkolemPositivity.lean` | `skolem_positivity` | 215 | `CLEAN` | Effective sign-dominance thresholds and decidability of the Positivity Problem for simple, tame, and order-$\le 5$ integer linear recurrences (carving out the exact Ouaknine–Worrell critical class at `dominantCount = 6`, `IsCriticalClass 7`). |
| `L13667` | `SkolemProblem.lean` | `skolem_problem` | 183 | `MINOR QUIRK` | Decidability of the Skolem Problem, explicit Skolem zero bound (`skolemExplicit`, polynomial in height $M$, tower-6 in $N!$), and explicit simple positivity (`tower 7`). Quirk: mixes reversed coefficient indexing (`recSeq`/`recSeqList` via `Fin.rev`) with forward indexing (`IsLinearRecurrence`/`listRecurrence`) in one file; `progression.2 = 0` encodes singletons; `recSeqList` zero-pads/truncates initial vectors. |
| `L13668` | `SzpiroConjecture.lean` | `szpiro_conjecture` | 195 | `CLEAN` | Effective Szpiro conjecture over number fields (tame conductor) and $\mathbb{Q}$ (exact char-2/3 Tate/Ogg conductor; `tower 3` over $\mathbb{Q}$). |
| `L13669` | `SzpiroConjectureSharp.lean` | `szpiro_conjecture_sharp` | 255 | `MINOR QUIRK` | Sharp double-exponential field Szpiro, $j$-height, generalized Szpiro, Faltings height, and Tamagawa product bounds. Quirk: `GeneralisedSzpiroFieldSharpWith C` strictly implies the other two field bounds in `OverField`, wrapped in a redundant equality quantifier. |
| `L13670` | `TorsionConjecture.lean` | `torsion_conjecture` | 90 | `CLEAN` | Uniform torsion bound for abelian varieties of dimension $g$ over $K \cdot \mathbb{Q}^{\mathrm{CM}}$ (`(ack 6 (g+9) * d)^(ack 6 (g+9))`). |
| `L13671` | `UniformBombieriLang.lean` | `uniform_bombieri_lang` | 104 | `CLEAN` | Coefficient-independent uniform rational-point count bounds on families of varieties of general type (`ack 23`). |
| `L13672` | `UniformMordellCount.lean` | `uniform_mordell_count` | 75 | `CLEAN` | Explicit uniform upper bound on $\#C(F)$ for smooth curves of genus $g \ge 2$ (`jump^[16]` of `ack`). |
| `L13673` | `UniformMordellCountSharp.lean` | `uniform_mordell_count_sharp` | 118 | `MINOR QUIRK` | Sharp uniform Mordell count (`ack 11`) plus effective Caporaso–Harris–Mazur strong uniformity (`Model`, `ack 18`). Quirk: `Model` triggers only when $|C(F)| > \operatorname{ack}(18, g + 5)$, so it is vacuous over $\mathbb{Q}$ and small degrees where `Count` already bounds $|C(F)| \le \operatorname{ack}(11, g + d + 5)$, becoming non-vacuous for large $d$. |
| `L13674` | `VojtaConjecture.lean` | `vojta_conjecture` | 390 | `CLEAN` | Explicit effective Vojta Conjecture (elementary `tower 5` / `tower 3` constants, sharp coefficient $1$ on truncated counting function and discriminant, plus all-degree Vojta). |
| `L13675` | `ZilberPinkConjecture.lean` | `zilber_pink_conjecture` | 315 | `CLEAN` | Effective Zilber–Pink unlikely-intersection bounds for pure (`ack 22`) and mixed (`ack 26`) Shimura varieties (including pure multiplicative tori $\mathbb{G}_m^d$). |
| `L13676` | `ZilberPinkHeights.lean` | `zilber_pink_heights` | 397 | `CLEAN` | Effective height and count bounds on atypical intersections in pure (`iteratedTower`) and mixed (`ack 26`) Shimura varieties (including $\mathbb{G}_m^d$). |

## Summary of recorded minor quirks

None of the 11 `MINOR QUIRK` flags invalidates any theorem statement. Downstream conditional proofs should respect the following exact conventions:

1. **`L13653` (`EffectiveSubspace.lean`):** `relativeLogHeight` is the multiplicative relative projective height $H_K(x)$, and `affineHeight` is the **projective** absolute logarithmic height $h_{\mathrm{proj}}(x)$ (only `formHeight l = affineHeight (Fin.cons 1 l)` is affine). In `singleBound (n R d t)`, `n` denotes vector dimension $r$ and `t` denotes the precision parameter $n$.
2. **`L13667` (`SkolemProblem.lean`):** Coefficient lists are reversed (`Fin.rev`) in `recSeq`/`recSeqList` (`SkolemDecidable`, `SkolemZeroSet`, `SkolemBound`, `SkolemZerosPeriodic`) and forward-ordered in `IsLinearRecurrence`/`listRecurrence` (`positivityDecision`, `positivity_explicit`); never pass the same list across both halves without reversing it.
3. **`L13656` (`FourTermEquation.lean`):** Explicitly excludes degree $N = 8$ (`7 ≤ N → N ≠ 8`), and allows one coordinate $x_i = 0$ (giving 3-term generalized Fermat).
4. **`L13642` (`BombieriLangHeights.lean`):** Helper `Pair.truncCount` and `HeightTransfer.count` use Mathlib's `finsum`, which returns $0$ when $y \in D$; this is benign inside `Statement` (`Exceptional` or $y \notin D$ guards it), and `WithForms` vs. `FromEquations` use relative vs. absolute height normalization.
5. **`L13673` (`UniformMordellCountSharp.lean`):** `Model` (strong uniformity) triggers above $\operatorname{ack}(18, g + 5)$ and is therefore vacuous for small degrees $d$ where `Count` gives $\le \operatorname{ack}(11, g + d + 5)$, becoming genuinely non-vacuous at large $d$.
6. **`L13636` (`AbcInequalityFields.lean`):** Conjunct 2 (`SharpInequalityFixedDegree`) strictly implies Conjunct 1 (`SharpInequalityAllDegrees`); Conjunct 3 (`BoundedDegree.InequalityFixedDegree`) quantifies over all degrees.
7. **`L13644` (`ClassGroupsAndFields.lean`):** Counts subfields in $\overline{\mathbb{Q}}$ rather than isomorphism classes; `fiveExponentialsConstant` is tower-6 in $d$; `NearlyLinearWith` is redundant with `MalleUpperWith` at $a = 1$; `UnramifiedOutsideWith` writes $m$ instead of $\operatorname{rad}(m)$.
8. **`L13652` (`EffectiveShafarevich.lean`):** `conductorSize` normalizes $\sum_{l \in S}\log N(l)$ by $[F:\mathbb{Q}]$ while leaving $\log|\Delta_F|$ unnormalized.
9. **`L13657` (`FueterPolyaConjecture.lean`):** Redundant equality wrapper on `RatInjective`; unsimplified `kappa1`–`kappa41` chain subsumed by `L13658`; mixed $\mathbb{R}$ and $\mathbb{Q}$ coefficient rings (lossless).
10. **`L13664` (`ShafarevichVarieties.lean`):** Requires linear nondegeneracy in `SmoothCase.IsSmooth` and embedded smooth reduction in `GoodOutside`; `General` allows reducible $\chi = 0$ containing the birational model among $\le \kappa$ components.
11. **`L13669` (`SzpiroConjectureSharp.lean`):** `GeneralisedSzpiroFieldSharpWith C` strictly implies the other two bounds in `OverField`, wrapped in a redundant equality quantifier.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/_index|L13636–L13676 provisional import cards]]: holds the 41 theory import cards and their verification scripts.
- [[../wiki/theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706 master 41-of-41 coverage matrix and global obstruction synthesis]]: consolidates the 30 downstream tier-0 conditional theorem cards (`L13677`–`L13706`, anchored by [[../wiki/theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]), achieving **41-of-41 (100%) non-vacuous coverage** of `L13636`–`L13676` (`13` Tier-1 irreplaceable + `19` Tier-2 specialized + `9` Tier-3 dominated/target-slice + `0` Tier-4 vacuous) while establishing the global multi-pillar walls keeping `L526`, `L527`, `L528`, `L529`, `(LF_c)`, `L1152`, and `DEN(c, C)` open.
- [[../wiki/theory/spine_potential/L13701_positive_summand_and_adaptive_all_orbit_gap_floor/_index|L13701]], [[../wiki/theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|L13702]], [[../wiki/theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703]], [[../wiki/theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_index|L13704]], and [[../wiki/theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_index|L13705]] (summarized alongside `L13677`–`L13700` in [[../wiki/research/kills_and_linear_floor/_index|research/kills_and_linear_floor]]): flagship downstream conditional theorems delivering the positive-summand & adaptive all-orbit gap floor (`> 7/20`), effective & growing-$R(n)$ Tao black-triangle crossing budget, arbitrary-circuit cycle radical/smoothness floors (alongside unconditional $\omega(C) \ge 3$ and $\omega(C) = 3$ finiteness), effective finiteness of primitive $m$-circuit $3x + d$ cycles over all small-radical shifts $\operatorname{rad}(d) \le d^\theta$ ($\theta < 1$), and exact rank-2 Kummer hit-lattice prime densities.
- [[../wiki/theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]] and [[../wiki/theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]: `L13653` (`EffectiveSubspace`) supplies explicit constants and hyperplane height bounds to effectivize the fixed-dimension $S = \{\infty, 2, 3\}$ rational Subspace Theorem steps throughout the occupation-exponent and band-residence chain.
- [[../wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]], [[../wiki/theory/g0_cycles/L10321_abc_three_ascent_cost/_index|L10321]], and [[../wiki/theory/g0_cycles/L10347_conditional_first_cost_tail/_index|L10347]]: `L13653` effectivizes fixed-circuit cycle bounds, while `L13637` directly discharges the `abc` premises of `L10321` and `L10347`.
- [[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/_index|L580 bounded-bank S-unit exclusion]] and [[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|the S-unit ascent path under L526]]: `L13653`, `L13647`, `L13649`, and `L13674` supply fixed-dimension effective height and moving-GCD bounds while leaving growing-rank barriers intact.
- [[../wiki/research/spine_potential/reaching_one_iff_kills_l315/leads/conditional_routes_market/_index|The conditional-routes market under L315]]: `L13655`, `L13639`, and `L13645` close the non-abelian Kummer-field ERH gap left by the November 2026 Dirichlet GRH theorems, while the `L73 (vi)` obstruction on every-rung Artin primes and thin-sequence bridges remain open.
