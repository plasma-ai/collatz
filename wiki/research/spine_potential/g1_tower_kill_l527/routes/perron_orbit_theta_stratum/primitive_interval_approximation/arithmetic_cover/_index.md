---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover
title: Arithmetic and rational-model coverage
desc: |
  Full evaluated 3-adic profiles compare a rational model with the
  ordered preceding runs and reduce the arithmetic degree cheaply.
  Signed height exits handle one-model contact spaces and
  structured denominators. A simple determinant root also gives
  an exact model-denominator divisor, and iterated root removal
  has a complete conditional height price. Uniform arithmetic
  division fails with sublinear degree slack; selective polynomial
  replacements retain an open supplier. Uniform coverage remains open.
tags: []
sources: []
created: 2026-10-20T19:50:33Z
updated: 2026-10-21T04:42:25Z
---

# Arithmetic and rational-model coverage

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/denominator_classes|denominator_classes]]: Narrow exponent bands and a tight distribution of factor
degrees give signed, priced model exclusions. An exact word
count prevents a uniform sparse-support supplier.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|evidence/]]: Exact contact, sign and ordered-past checks for a shifted proper
rational row, tied-face and common-root cancellation controls,
a small sparse-contact word count, and evaluated-divisor repair
controls. Graded-image delay and primitive polynomial replacements
distinguish true membership from height. These finite witnesses
do not supply the uniform cover.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/graded_image_lifting|graded_image_lifting]]: An affordable binary period has a linear degree delay for division
of evaluated content. Relative gcd targets always have integer
preimages, but their constant-span lifts can have a leading-order
height cost even after saturation. Polynomial-factor extraction
gives an affordable different pair on a repeated-root family.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/image_index_and_root_descent|image_index_and_root_descent]]: A binary family has the full 3-power literal-congruence index.
Polynomial relations can be cheap where constant relations are
exponentially costly. An iterated division theorem prices all
determinant roots, while a nonbinary conductor prevents a
universal conclusion from short starting rows alone.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/joint_image_and_transport|joint_image_and_transport]]: An exact normalized integer lattice describes common evaluation
roots. An elementary joint-image count still has a deficit.
Integral pair changes cannot increase the outside-prime
denominator certificate, and a degree-for-height repair has
the same conductor term in its sufficient price. Constant-span
saturation can strengthen the certificate at no height cost.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/profile_comparison|profile_comparison]]: Exact 3-adic valuations give a cheap arithmetic-degree reduction
and a literal-form price. A shifted proper wrong-sign model
passes the preceding-run screen, so that screen alone does not
classify its survivors as positive rational functions.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/selection_and_repair|selection_and_repair]]: A simple determinant root gives an exact model-denominator
divisor and a priced correction. Direct congruence selection
has a root-factor problem, and an exact binary family defeats
a low-valuation earliest-coefficient shortcut.

***

This is an author-recorded construction by Plasma AI for the
arbitrary-choice logarithmic-depth family. Its target is an
affordable row with nonzero literal form on cofinally many windows
of every word in that family. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|normalized
kernel supplies a short row and the cleared-form bounds]], but
nonvanishing requires a separate argument. No exclusion of the
whole family or of L527 is established here.

The supplied elementary inputs are the fixed-denominator and
moving-height identities and logarithmic-family membership in
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Sections 1 and 6]], within that claim's accepted tier-1 scope.
The new contact-row construction and its compositions remain
author-recorded. This construction does not use that claim's
finite-unit theorem, L765, or L699.

## Literal objects and the open cover

Put alpha=log_2(3). The runs and gaps are

```text
d_j=floor(log_2(j+1))+6,
g_j=floor((alpha-1)d_j)-2+b_j,       b_j in {0,1}.
```

At a depth-d plateau write

```text
G=floor((alpha-1)d)-2,  a=d+G,  D=3^d,  x=2^a,
q=x/D in (1/8,1/4),    u=2^d/D.
```

For M successive local choices let c_0=1,
c_i=2^(sum_(j<i)b_j), and H_M(z)=sum_(i<M)c_i z^i.
The actual shifted seed y=Z_k-1 obeys

```text
y=-(1-u)H_M(q)+q^M c_M y_after.
```

For a hypothetical fixed rational original seed, y has denominator
dividing a fixed odd integer and height at most C_nu 2^(3k+2).
If P,Q are integer polynomials of degree at most ell and height C
with QH_M-P divisible by z^K, homogenize both to degree ell.
For y=A/B in lowest terms the literal integer form is

```text
I=B(D-2^d)P^h+A DQ^h,
v_2(I)>=aK,
|I|<=2H(y)(ell+1)C D^(ell+1).
```

These inequalities include I=0. The missing cover must supply
nonvanishing and retain a positive precision-minus-height margin.
The ordinary choices M=ceil(8k/d), ell<=5M/8+o(M) and
log_2 C=o(Md) have such a margin. Other windows require their
own calculation.

## The full evaluated profile

For Q^h nonzero set xi=-(D-2^d)P^h/(D Q^h). Suppose the
preceding run has depth d, choice b_-, and 3-integral initial seed.
Then y=-2^(-G-b_-) modulo 3^d. The exact comparison is

```text
K_b=D Q^h-2^(G+b_-)(D-2^d)P^h,
xi+2^(-G-b_-)=K_b/[2^(G+b_-)D Q^h].
```

Equality with y therefore requires
v_3(K_b)>=2d+v_3(Q^h). This test uses the sums of all homogeneous
terms, including cancellation on tied least-valuation faces.
A minimum of the individual valuations is not their evaluated
valuation. Finite precision loses every common 3-power divided out.

If P^h is zero and Q^h is not, the unit y excludes equality.
If Q^h is zero and P^h is not, the literal form is nonzero.
A zero evaluated pair must first have its common factor Dz-x
removed; it is not a certificate.

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/profile_comparison|full-profile
argument]] includes a cheap evaluated degree reduction.
If theta=v_3(Q^h) and v_3(P^h)=theta+d, both the
candidate's real size and its normalized literal form
have degree cost `ell d log_2 3-theta log_2 3`.
The reduction preserves evaluated values and literal
precision; it does not preserve formal contact.

The exact past comparison is a test, not its uniform
supplier. A proper rational model can pass preceding-run
tests on an interior part of a matched word. The retained
shifted degree-five row has contact nine and the wrong sign
at an actual plateau point, yet passes the correct preceding
bit's full comparison. Longer comparisons inside a fitted
block are automatic from its 3-integral initial candidate.
Thus survival cannot itself be called positivity or literal
continuation. This is a finite failure control, not a
counterexample to logarithmic-scale coverage.

## Editable proof sketch

The construction separates two possible exits. First, an exact
evaluated profile can disagree with the actual preceding runs.
Second, a rational model may have a proved literal non-equality
mechanism, with its degree and coefficient height retained.
The existing periodic and quadratic-continuation exits keep
their stated scopes.

A proved signed-rational exit uses the actual exponent
E_k=log_2(3^(sum_(j<k)d_j)/2^(sum_(j<k)(d_j+g_j))).
[[theory/g1_tower/L766_height_adapted_rational_model_exit/_index|L766]]
proves that rationality forces `|y_k|` to be comparable
to `2^E_k`. The alternative bounded real orbit would have
a fixed denominator and unbounded exact `v_2(y_k+1)`,
which is impossible.

At k=2^n let h=d log_2 3, M=ceil(2E_k/h) and
L=floor(M/2+M/sqrt(h)). If all degree-L contact-M
rows represent one rational function, its reduced model
has degree at most `M/2-M/sqrt(h)` and coefficient
logarithm at most `(1/4+o(1))M sqrt(h)`. Its real value
is too small to equal y_k, irrespective of sign.
The resulting nonzero integer form has a strict precision
margin. Rationality permits this branch only finitely often.
The theorem also permits anchors through the plateau's
middle, `k=3*2^(n-1)-1`, which leaves half the plateau
available for an external past comparison. At k=2^n
there is only one preceding run at the same depth.

The window length is part of the theorem. The
two-direction branch at these shorter windows does not
inherit the longer-window margin. Under hypothetical
rationality, the minimum contact-M degree is eventually
in the remaining band

```text
M-L <= minimum degree <= floor(M/2).
```

The full-profile height discount is a separate exit:
whenever its effective degree cost plus coefficient
logarithm is below E_k by a diverging margin, and
the normalized form's 2-adic precision exceeds its
height, literal non-equality gives a contradiction.
The profile page states both inequalities explicitly.

Two additional signed exits are supplied by
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/denominator_classes|structured
denominators]]. At the older windows M=ceil(8k/d), a denominator
with a fixed number of exponent bands of width o(M), or with
a tight distribution of irreducible factor degrees, has
real evaluation loss exp(o(Md)). Common evaluation roots
can be removed at no height cost. Its rational model is
too small to equal the actual signed shifted seed.
[[theory/g1_tower/L768_structured_denominator_model_exit/_index|L768]]
retains the same strict literal-form price. The published
near-unit approximation theorem is used in this argument
through [[theory/g1_tower/L767_structured_denominator_evaluation/_index|L767]],
with a fixed dimension and checked nonvanishing of subsums.

The narrow-band condition cannot be supplied unconditionally
for every binary word: the exact
[[theory/g1_tower/L769_sparse_dyadic_contact_count/_index|sparse-contact
count]] gives words with no such row even at unrestricted
coefficient height. This is a limitation of that supplier,
not a refutation of the arithmetic cover or of the dense
factorization class.

For a pair of affordable rows with a simple determinant root,
[[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|L770]]
supplies a further fixed-denominator exit. Let their actual
degrees be delta<=beta, put g=gcd(|Qh|,|Vh|), and write
their determinant as z^M(Dz-x)S. With
s=delta+beta-M-1 and Sh=D^s S(q), the integer

```text
Bstar=g/gcd(g,(D-2^d)x^(M+1)Sh)
```

divides the reduced denominator of their common literal model.
Unbounded Bstar across the supplied windows is incompatible
with the fixed denominator of an actual rational seed.
An alternative one-root correction has coefficient height at most
2(beta-delta+2)C1[1+C2 D^(delta-1)/(g|y_k|)]; L770 states its
separate strict price. Both are conditional row classes.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/selection_and_repair|selection
and repair account]] preserves the relevant distinctions. A common
3-valuation large enough to meet L770's correction margin already
fails 3-integrality; it is not a new class of balanced survivors.
Repeated roots give Sh=0 and an empty first-derivative denominator
certificate. Their full correction costs have a separate product
price below; no uniform bound on that price follows from the
simple-root theorem.

The hardest remaining obligation is coverage of the affordable
rows outside the established exits. A modular kernel residue
need not lift; a large top valuation does not imply a
one-dimensional rational model; a short formal pair need not
have independent evaluations. None of these inferences is
used as a premise.

The next discriminating question is whether the balanced,
past-compatible profiles outside these exits either fail a
genuinely external past comparison, supply an unbounded
model-denominator divisor, or admit a priced correction.
Simple roots with bounded denominator divisor and inadequate
correction margin, and repeated roots without a subleading total price,
remain uncovered. A dense row may still have a positive fraction
of its degree in unbounded-degree irreducible factors.
Following one fixed pair through proper same-depth carries
preserves the outside-{2,3} part of its denominator certificate;
a growing-divisor supplier needs information about fresh pairs.
[[theory/g1_tower/L771_literal_denominator_transport/_index|L771]]
makes that requirement more precise: integral polynomial
combinations can only decrease the certificate, and unit
affine transport of the literal pair preserves it even when
depths change. A qualifying new pair must leave the transported
generated module or use a separately controlled division.
This algebra does not assert contact or affordability after
arbitrary re-expression of a transported pair.
Constant integer-span saturation is one such division with
a complete price: L771 supplies a saturated two-row basis
without increasing the maximum degree or coefficient height.
It preserves contact and determinant-root multiplicity,
and its outside-prime certificate is divisible by the old
one. Thus this normalization is available throughout the
ordinary affordable class. It does not force that
certificate to grow or repair a repeated root.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/joint_image_and_transport|joint-image
and transport argument]] describes the whole normalized
integer lattice of common evaluation roots. Its elementary
single-congruence image count still has a fixed-gap deficit;
the general image and height problem remains unresolved. A repair using two
polynomial multipliers trades coefficient height for degree
but retains the same conductor term in its sufficient price.
Neither calculation supplies the missing row. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/image_index_and_root_descent|exact
index and root-descent argument]] exhibits a full-rank binary
family with literal congruence index exactly 3^N for every N.
Thus a universal saving of that index is false, although this
bounded positive-model family is already covered. Polynomial
shifts followed only by constant-span saturation also preserve
the evaluated line; a polynomial division is still necessary.

[[theory/g1_tower/L772_iterated_evaluation_root_repair/_index|L772]]
prices that division through every repeated root of a supplied
formally independent affordable contact pair. For rows
of degrees delta<=beta, use a relation F(q)Q(q)=bV(q) with
deg F<=beta-delta. Replacing the second row by
`(b w-Fv)/(Dz-x)` keeps contact and never increases degree.
For t=beta-delta, Qh=D^delta Q(q), Vh=D^beta V(q), put

```text
c=gcd(|Qh|,|Vh|),
kappa=(|Qh|+|Vh|/D^t)/c,
T=max(1,(|b|+||F||_1)/(D-x)).
```

Every admissible b is a multiple of Qh/c. The least relation
charge lies between kappa and kappa+(t+1)D/2; centered residues
give the upper bound. This uses the actual evaluated coordinates,
not only their leading terms or a modular nullspace. Common
roots of both row entries are removed with charge one.

If mu is the initial determinant-root multiplicity and C the
initial height, D^mu<=2(L+1)C^2. The whole descent ends after
mu divisions with independent evaluations and height at most
C times the product of all T's. On the ordinary windows, a
total logarithmic charge o(Md) therefore supplies literal
nonvanishing at the original strict price. A fixed-power bound
for kappa at every stage is sufficient, since L itself is
bounded by a fixed power of D. This is a conditional arithmetic
class covering simple and repeated roots.

Constant relation heights cannot replace the degree-compatible
price: an explicit short binary pair has evaluated ratio q^s,
requiring a constant scale D^s, while F=z^s removes its root
freely. The first nonzero higher determinant derivative also
does not give the repeated-root denominator certificate: a
binary positive-model family supplies an exact counterexample.
The nonbinary rational-point conductor has necessary graded
scale D^p-x^p and defeats a universal price from shortness
alone. None of these controls is an uncovered logarithmic
counterexample.

The remaining supplier must show that every uncovered binary,
externally past-compatible profile either has a descent with
subleading total charge, supplies a different affordable pair
that avoids large kappa, or meets an existing literal exit.
No bound for all such profiles is proved. A cheap first root
division, a growing derivative order, or formal independence
does not discharge this obligation.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/graded_image_lifting|graded-image
argument]] decides against an unconditional arithmetic-content
lift with sublinear degree slack. L782 supplies affordable binary
period rows for which division of evaluated content by five
requires a combined degree increase and contact loss of at least
3M/16+O(1). Their bounded positive models and periodic past
compatibility are explicit; they are already covered, so this
does not refute a selective supplier on the remaining profiles.

A relative-gcd target of two supplied collinear rows always
belongs to the true integer image. Its constant-span representative
need not have subleading height, even after saturation. A different
operation removes a common polynomial factor from an affordable
polynomial row combination. One such normalization costs only O(M) in the
coefficient logarithm and preserves contact when the factor's
constant coefficient is nonzero. On an explicit binary family
this gives a different pair and a complete affordable repair
through every repeated root. The descent may use vacant degree
under its original cap, with the full product price still charged.
Constant combinations alone do not always expose a useful
nonconstant factor at subleading cost; another binary family
instead has a cheap polynomial elimination. Supplying a useful
polynomial reduction, normalization or different affordable pair
on every uncovered profile remains open.

A longer same-depth comparison
must move the anchor into the plateau; a comparison across
its boundary must use the actual different depths.
A proposed supplier must specify
its row height, valuation precision and window length.
The current account establishes no uniform answer.
