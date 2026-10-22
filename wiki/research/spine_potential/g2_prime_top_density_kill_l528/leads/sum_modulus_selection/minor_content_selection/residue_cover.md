---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/residue_cover
title: Residue coverage and integral anchor completion
desc: |
  A complete residue-cover test improves one full span but fails on a
  concentrated quotient. Integer column-image generation and rounding
  in the original kernel give a surviving completion construction.
tags: []
sources: []
created: 2026-10-20T21:36:16Z
updated: 2026-10-20T21:36:16Z
---

# Residue coverage and integral anchor completion

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|..]]

***

**Standing.** Elementary conditional constructions and exact finite
author evidence by Plasma AI, tier 0. The two literal tests satisfy
the actual jump, both same-prime ranks and complete signed low-collision
conditions. They support original-coordinate anchor completion and
reject a proposed uniformly small fundamental domain in one natural
chart. The universal height selector remains open.

## Target and new arithmetic input

Keep the matrix, actual difference-complexity jump and signed agreement
conventions of the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|main
sketch]]. The target is one fixed c=9/2 and a full rational span of
integer kernel polynomials of height at most 2^(cr), at unbounded
qualifying levels of every source in the remaining class. A family
need not be a lattice basis or contain a modular escape itself.

The [[theory/g2_divergence/L784_cyclic_congruence_kernel_span/_index|cyclic
pivot lift]] supplies integrality once a full family in one congruence
is known. A two-coordinate lattice still pays a square-root determinant
cost. Replacing that with a determinant root in more coordinates would
not prove the missing last-direction bound. The extra input tested here
is a **complete fundamental domain**, certified by an integer basis
whose congruences, determinant and every row height are checked.
The proof also works with any full rational span of integer anchor
congruences; generation of the congruence lattice over Z is unnecessary.

There is also a content refinement. For a full-rank integer A, write
L=A Z^n, choose pivot B, and put Delta=det B. If g is the gcd of all
maximal minors then [Z^r:L]=g. A surjective character

```text
psi:L/B Z^r -> Z/dZ
```

has kernel of order |Delta|/(g d). For a certified common divisor
gamma of all maximal minors, kappa=|Delta|/(gamma d) kills that
kernel. This clears only the relevant column-image quotient. The
ambient quotient Z^r/B Z^r can charge an unnecessary factor g.
The proof is elementary and does not use a basis-height theorem.

## Complete residue cover: the precise test

Choose m free anchor columns, including a column with unit character.
Certify a basis b_1,...,b_m of their congruence lattice by all
congruences and absolute determinant d. Put

```text
T=max_i ||b_i||_infinity,
R_cover=(1/2)sum_i ||b_i||_infinity,
U=max(T,1,R_cover), S=max(mT,1+mR_cover).
```

Rounding coefficients in this basis gives an integer representative
of EVERY residue with height at most R_cover. For every other free
column j, subtract its representative from e_j. These vectors,
together with the basis, span the entire free-coordinate space.
[[theory/g2_divergence/L800_image_quotient_residue_cover/_index|L800]]
proves their integral lifts and the complete bound

```text
max(kappa U, S D/(gamma d)),                            (RC)
```

where D is the largest absolute maximal minor of A.
The strong hypothesis under test is

```text
T,R_cover <= 2^(r/2),
max(kappa,D/(gamma d)) <= 2^(3r).                       (SC)
```

For n=2r+1 and r>=2, (RC) is then at most
(r+2)2^((7/2)r)<=2^((9/2)r). This is a sufficient arithmetic
predicate; neither rank nor the index d establishes it.

[[theory/g2_divergence/L801_residue_cover_height_separation/_index|L801]]
decides (SC) on two previously retained adversarial inputs:

| Input | Complete arithmetic outcome | Original integral full-span bound |
| --- | --- | --- |
| Actual r=12288, p=5 | A 16-column basis has T<2^4018 and 2R_cover<2^4021; (SC) holds. | Below 2^13483 by L800. |
| Actual r=613, p=5 | Every anchor subset in the specified natural chart has cover radius above 2^703; every full congruence span has a vector above 2^704. Thus (SC) fails. | Below 2^708 by the primitive quotient and L802. |

At the large input this supplies exactly r+1 integral vectors, with a
smaller bound than the 2r-vector two-coordinate construction. The
literal basis is retained and checked by exact index and congruences;
its discovery algorithm is not a premise. At r=613 the computed gcd
of ALL maximal minors has 1300 bits, and its parity-normalized value
has 688 bits. This is a genuine instance where using the whole image
removes substantial common content.

## Why the small-cover premise fails

In the r=613 chart, unit-leading-coefficient division by
G=(1-X^302)(1+X^2+...+X^312) identifies the full image with its first
614 columns. Omitting column 298 gives a cyclic image quotient of
order d=|R_298|, where R is the primitive restricted kernel generator.
The whole free character has integer values in {-1,0,1}, of total
absolute weight seven. Thus coefficients bounded by H only reach
unwrapped values in [-7H,7H], however many of these columns are used.
Covering all residues requires 14H>=d-1. Exact inequalities give the
lower bounds in the table and refute radius 2^(r/2).

The failed premise confuses a useful sufficient allocation of the
height budget with a necessary property of a good selector. Here the
large congruence direction has height below 2^708, well below the
allowed 2^((9/2)613). Extra free coordinates cannot create uniformly
small unwrapped representatives when their total character weight
is seven. Retrying lattice reduction in more columns does not address
this obstruction. The failure is confined to the stated chart and
finite level; it does not refute a different pivot, a source-dependent
eventual estimate, or the universal selector.

## Replacement: complete a small span in the original coordinates

The replacement discards the separate small-cover allocation. Choose
pivot columns I and free anchors J_0, with m=|J_0|. Put
L_0=A_(I union J_0) Z^(r+m). Supply a positive kappa such that
kappa A_j belongs to L_0 for every remaining column, and integer
relations q_1,...,q_m spanning the rational kernel on these columns.
Define H_i=||q_i||_infinity and

```text
rho=max(1,max_(j outside I union J_0) ||B^(-1)A_j||_infinity).
```

[[theory/g2_divergence/L802_integral_anchor_completion/_index|L802]]
proves the full rational span bound

```text
max(max_i H_i, kappa rho+(1/2)sum_i H_i).               (AC)
```

The key integrality step precedes rounding. Image membership supplies
an arbitrary-height integer relation with outside-anchor coordinate
kappa e_j. Subtract the rational pivot solution. The difference lies
in the anchor kernel; express it in the q_i and round those rational
coefficients. Subtracting the resulting integer combination preserves
integrality and bounds the error by half the sum of the actual H_i.
The outside-anchor coordinates prove fullness. The q_i need only span
over Q; integral lattice saturation is not a hypothesis.

The rounding principle itself is already held in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|exact
quotient lift]]. The added arithmetic interface identifies a full set
of quotient directions kappa e_j by integer column-image generation,
with explicit rational section height kappa rho. It replaces the
unestimated projected lattice by these certified coordinate directions,
while leaving the last independent anchor height as an explicit
obligation. No restricted-successive-minimum source theorem is used.

For kappa=1 the image condition is equivalent to equality of the
whole maximal-minor gcds of the anchor submatrix and A. A sampled gcd,
real conditioning, or generation only modulo 5 or 23 does not establish
it. More generally, if g_0 is the whole content of the anchor submatrix
and gamma is a certified common divisor for A, kappa=g_0/gamma works:
the image quotient has order g_0/g. This removes any cyclic-quotient
or unit-column hypothesis from the replacement construction. A smaller
certified exponent of the image quotient can also be used.
With no anchors and gamma=g, this is the original D/g circuit bound.
Adding columns trades a smaller image-index clearing factor against
the heights of the anchor relations; (AC) accounts for both costs.
The exact quotient certificates of both finite inputs establish
image generation with kappa=1. On r=613 a pivot omitting a largest
coefficient of R leaves one anchor relation, H<2^708, with rho<=22,
hence (AC)<=H. On r=12288
the unit column generates the cyclic image quotient; its sixteen
lifted anchor relations give (AC)<2^13485. Both obey c=9/2 on their
actual qualifying levels.

## Editable universal link and same-level interface

The held link is the elementary completion theorem, including all
integer lifts, rational fullness and the entire height accounting.
Its finite tests reject a uniform small-cover requirement and support
measuring actual anchor relations. They do not supply an unbounded
selection law.

A concrete sufficient next estimate is the following small-anchor
predicate at unbounded actual qualifying levels of each source:

```text
|J_0| <= ceil(log_2 r)+2,
kappa A_j in L_0 for every remaining column,
max_i H_i <= 2^(4r),       kappa rho <= 2^(4r).          (A4)
```

The anchor relations must span the whole anchor kernel. (A4) is an
open quantitative hypothesis, not a consequence of the two examples.
The cardinality condition makes the proposed reduction substantive;
the height implication itself only needs m<=r+1. For r>=4,
(AC)<=((r+3)/2)2^(4r)<=2^((9/2)r). A bound for one direction or a
product of the H_i is insufficient. Any replacement to (A4) may instead
bound the full expression (AC) directly.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/first_failure_selection|first-failure
comparison]] settles the all-level strengthening: at its actual
qualifying r=8191 window every full span and every modular escape
exceeds2^(5r). Therefore no valid choice of anchors can satisfy an AC
budget below that height there. This is an all-witness obstruction,
stronger than a failed anchor chart. The per-source unbounded A4
statement above remains open.

Its post-mortem changes the selection question. A minimal recurrence's
first failure can supply a triangular integer pivot and a short
escaping relation at a later actual level; L804 proves that construction
with c=9/2. The next source-arithmetic alternative is unbounded AC
levels or unbounded first failures satisfying its weight-sixteen or
ordered discrepancy budget T16. The latter allows growing recurrence
weight. No inverse theorem from low signed collision to that
alternative is presently proved. Large determinants, one short vector
or an average discrepancy do not supply the missing implication.

Every constructed vector remains a polynomial in coordinates 0,...,2r
of the original M_r. Thus the full span at unbounded selected levels
would meet SM(b) at the SAME level and prime. Under the fixed-realizer
interface U/I.5/SM0, F_2=A/230 and A=-27(115z+154), with A/2 an
integer prime to 115. The inequality

```text
2^(21r+8) > (|A|+230)(2r+1)(2r+2)2^((9/2)r)243^(2r)
```

holds eventually for fixed z, since 243<2^8 leaves the margin
2^(r/2+8) against a fixed quadratic factor. SM1 annihilates its rational
functional on the whole kernel through the short spanning family.
Saturation and the same-prime full/untrapped ranks supply an
arbitrary-height integral escape, contradicting SM2. The short family
itself need not escape. These consumer premises retain their candidate
author standing; no L528 or P5 conclusion follows without the missing
unbounded height estimate and the separate remaining composition.
