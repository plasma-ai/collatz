---
name: library/rudolph_1990_x2_x3_invariant_measures/corollary_4_10
title: Corollary 4.10 — almost-sure invertibility of the circle maps
desc: |
  Rudolph's Corollary 4.10 for p=2, q=3: almost-sure invertibility
  of the original circle maps outside Lebesgue measure, preserving
  the printed hatted-measure-space notation ambiguity.
tags: []
sources:
  - "D. J. Rudolph, ×2 and ×3 invariant measures and entropy, ETDS 10 (1990), 395–406, Corollary 4.10, p. 405."
created: 2026-09-13T00:00:00Z
updated: 2026-09-13T00:00:00Z
---

# Corollary 4.10 — almost-sure invertibility of the circle maps

***

Corollary 4.10 and its proof are on **printed page 405 / PDF page 11** of the
[[library/rudolph_1990_x2_x3_invariant_measures/_index|held journal edition]].
This extraction fixes **p=2, q=3**, retaining the coprimality assumption of
the preceding [[library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|Theorem 4.9]].
The corollary does not repeat that assumption in its printed line.

## Printed statement and notation ambiguity

The held page reads

\[
 \mu\in\widehat{\mathcal M}_0,\qquad \mu\ne m
 \quad\Longrightarrow\quad
 T_0\ \text{and}\ S_0\ \text{are }\mu\text{-almost surely invertible}.
\]

The hat on \(\mathcal M_0\) is visible in the source image. It is retained
here as printed, although \(\widehat{\mathcal M}_0\) was defined for the
symbolic lift, while the measure \(\mu\), \(m\), and original maps
\(T_0,S_0\) use circle notation. This is a notation ambiguity in the held
text. Writing \(\mu\in\mathcal M_0\) instead would be an interpretation,
not a verbatim transcription or a checked erratum.

## Circle interpretation

The abstract on **395 / PDF 1** explicitly states almost-sure invertibility
for the original circle maps. Read with Section 3's measure spaces on
**399 / PDF 5**, the circle assertion is:

Let \(\mu\) be a Borel probability measure on \(X=\mathbb R/\mathbb Z\),
represented by \([0,1)\), such that

\[
 T_0(x)=2x\pmod1,\qquad S_0(x)=3x\pmod1,
 \qquad (T_0)_*\mu=(S_0)_*\mu=\mu.
\]

Suppose \(\mu\) is ergodic for
\(\{T_0^aS_0^b:a,b\in\mathbb Z_{\ge0}\}\) and is not Lebesgue
probability measure \(m\). Then **both \(T_0\) and \(S_0\) are invertible
modulo \(\mu\)-null sets**. Each has a measurable inverse up to almost-sure
equality on this probability space. This is measure-relative invertibility,
not global invertibility of the multiplier maps on the circle.

The point mass \(\delta_0\) satisfies the assertion because both maps fix
zero. For the remaining jointly ergodic circle measures, the lifted setup uses
\(\mu(\{0\})=0\). The
[[library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|Theorem 4.9 dictionary]]
records the precise unique-lift restriction, the distinction between original
and lifted maps, and the zero-entropy statement. No non-atomicity hypothesis is
added here. Invertibility of the two-sided shifts themselves would not give
this assertion about the original circle maps without the source's conclusion.

## Reading, proof location, and use

Read status: **claims checked**, with the printed hatted-space ambiguity
explicitly retained. The statement line and proof location were inspected on
**405 / PDF 11**, its circle formulation on **395 / PDF 1**, and its measure
and lift definitions on **396–399 / PDF 2–5**. The Lebesgue convention was
located in the narrow **404 / PDF 10** passage recorded on the source card.

The proof follows the corollary on page 405 and invokes the preceding
zero-entropy conclusion and the coding map. It is not verified here; no
intermediate proof result is imported as independently established.
The source's proof and this notation interpretation have no independent
verification record supplied by this author extraction.

The separate
[[library/rudolph_1990_x2_x3_invariant_measures/evidence/verify/source_fidelity/_index|focused source-fidelity examination]]
found the printed mixed notation retained in its examined version. Its literal
comparison does not validate a repaired statement, the measurable-inverse
interpretation or the point-mass argument.

For readers of the
[[research/spine_potential/g1_tower_kill_l527/leads/rj_affine_rigidity_program/_index|RJ consumer]],
this corollary is companion reading about the circle theorem's zero-entropy
side; no separate consumption of its invertibility conclusion was identified
on that page. It supplies no affine-balance classification, proof of AIR+,
integer-origin theorem, or nonlocal H1 avoidance theorem. The consumer's broader
semigroup-element entropy wording is addressed, with its attribution limit,
on the Theorem 4.9 page.
