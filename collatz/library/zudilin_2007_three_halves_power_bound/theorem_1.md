---
name: library/zudilin_2007_three_halves_power_bound/theorem_1
desc: |
  Zudilin's Theorem 1: a strict lower bound for the distance of (3/2)^k
  to the nearest integer, for integer k at or above an effective constant K.
tags: []
sources: []
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T04:53:43Z
---

# library/zudilin_2007_three_halves_power_bound/theorem_1

***

Wadim Zudilin, *A new lower bound for ‖(3/2)^k‖*, *Journal de Théorie des
Nombres de Bordeaux* **19**, no. 1 (2007), 311–323, Theorem 1, printed
p. 312 (PDF page 3, zero-based index 2). The
[[library/zudilin_2007_three_halves_power_bound/_index|source digest]]
records the journal/CEDRAM version and holding identity; the statement is
read from the held
[[library/zudilin_2007_three_halves_power_bound/zudilin_2007_three_halves_power_bound.pdf|journal PDF]].

## Source statement

**Theorem 1.** *The following estimate is valid:*

\[
\left\|\left(\frac{3}{2}\right)^k\right\| > 0.5803^k
= 2^{-k\cdot 0.78512916\ldots}
\qquad\text{for}\quad k\ge K,
\]

*where \(K\) is a certain effective constant.*

This transcribes the complete theorem, including its second exponential
expression. The lower-bound sign is strict; the threshold comparison is
non-strict. Both decimal strings and the ellipsis in the base-2 exponent
are retained as printed, without recalculation.

## Necessary notation and domain

On the article's opening page (PDF page 2, index 1), the source states:
“Let \(\lfloor\cdot\rfloor\) and \(\{\cdot\}\) denote the integer and
fractional parts of a number, respectively.” In the same opening-page
discussion it defines

\[
\|x\|=\min(\{x\},1-\{x\})
\]

as the distance from \(x\in\mathbb R\) to the nearest integer. Thus the
double bars in Theorem 1 have this specific meaning. The same discussion
explicitly uses “integers \(k\)”; Theorem 1 does not separately restate
the exponent domain. In that integer-exponent context, the assertion is
that there is a fixed effective threshold \(K\) for which the displayed
estimate holds for every integer \(k\ge K\). No additional hypothesis
or named dependency appears in the theorem statement.

## Threshold qualification

The source's symbol is \(K\), and its exact qualification is “a certain
effective constant.” The quoted theorem and retained definitions supply
neither a numerical value nor a computation procedure for \(K\); the
theorem does not specify a number domain for \(K\). The symbol \(K_0\)
is not the theorem's printed notation.

Effectiveness is asserted by the source, but no threshold computation or
more precise characterization of that effectiveness is checked here.
There is no checked small-\(k\) range, no asserted estimate below \(K\),
and no explicit numerical threshold in this extraction. No proof material
was used to strengthen the statement's qualitative qualification.

## Reading coverage and limits

The following author-reading account, including its pending-status wording,
is historical at reviewed commit
`8d053ec28f8c8a8150ea660eb81ccb8fbd8ebb28`.

Read status: claims checked for the complete Theorem 1 statement and the
notation passages specified here, by author comparison with page images.
Independent source-fidelity disposition is pending. This status does not
cover the source proof or any application.

| PDF page (index) | Observed printed label | Inspected material supporting this record |
| --- | --- | --- |
| 1 (0) | Unnumbered cover | Author, title, volume, issue, year, article range and CEDRAM reference. |
| 2 (1) | Journal header gives 311–323 | Article title/author and the integer-part, fractional-part, nearest-integer and integer-exponent passages above. |
| 3 (2) | 312 | Theorem 1, its full display and effective-constant clause. |
| 4 (3) | 313 | Running title and folio, for location only. |

The opening article page is identified as p. 311 from its header range
and the following folio 312; no standalone 311 folio was observed.
Statement and notation assessment was confined to the stated passages on PDF pages 2–3.
Some crops also displayed adjacent introductory-result fragments and the
opening of Section 3; those passages are outside the checked coverage.
Other introductory results, the remaining source statements and all proofs
are outside the checked coverage. No page after PDF page 4 was inspected.
No alternate edition or erratum was inspected. No necessary clause of the
quoted statement or its notation remains missing; the proof, a more specific
proof locator and the construction of the effective threshold remain
unexamined. No source proof is verified.

The [[library/zudilin_2007_three_halves_power_bound/evidence/verify/theorem_1/_index|retained source-fidelity record]]
records **FAIL F1** for the reviewed source pages' descriptions of L229's
attribution. Its literal theorem and necessary notation match is a separate
reported finding, not an overall PASS. The documentary corrections filed
with this record do not constitute a new source-fidelity PASS, source-proof
verification, consumer-application verdict or tier promotion.

## Historical corpus use

The [[theory/g0_cycles/L229_w92_window/obstruction_map|m = 92 obstruction map]]
records the exponential fractional-parts family as dead for \(m\ge2\)
in its stated setting. Its table excerpt explicitly names and links this paper
as a historical specimen, qualified as author-checked statement only with
independent source fidelity pending at the reviewed pin. The [[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|L529 demand-law discussion]]
disclaims improvement of published Habsieger/Zudilin floors.

These references do not establish that either consumer applies Theorem 1's
hypotheses. Only the family table row and the no-improvement passage were
read; their arguments, the schema and its generic-schedule assertion were
not assessed. No application bridge, threshold crossing or Collatz
conclusion follows from this extraction. The stated dead boundary is not
reopened, and no current state-of-the-art ranking is asserted.
