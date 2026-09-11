---
name: library/chamberland_1996_continuous_extension_real_line/extension_definition
desc: |
  Chamberland's unnumbered extension definition, with the abstract's integer
  domain, the introduction's positive-integer agreement clause, and the
  attribution boundary for L171.
tags: []
sources: []
created: 2026-09-11T03:20:00Z
updated: 2026-09-11T05:18:15Z
---

# library/chamberland_1996_continuous_extension_real_line/extension_definition

## Source and location

Marc Chamberland, *A continuous extension of the 3x+1 problem to the real
line*, Section 1, unnumbered defining display on printed page 2 of the
[held PDF](chamberland_1996_continuous_extension_real_line.pdf), PDF page 2
(zero-based index 1). The abstract and initial definition of T are on
printed/PDF page 1 (index 0). The display has no printed equation or definition
number; the descriptive filename records this unnumbered definition.

The [source digest](_index.md) records the inherited 1996 journal citation
and the held version's identity. Its inherited 18-page count was not
independently checked by the scoped review below. The held file is 162368
bytes, with SHA-256
`68914830d5f6b98b7ce0039a8b25808d34b85b9571c5032fb8426de941aefd0a`.
The inspected pages carry the numbers 1 and 2; a correspondence to the
journal's pages 495–509 has not been established.

## Definition and source conventions

Section 1 begins on printed page 1 by defining the shortcut map
$T:\mathbb Z^+\to\mathbb Z^+$ on positive integers:

$$
T(x)=
\begin{cases}
x/2, & x\text{ even},\\
(3x+1)/2, & x\text{ odd}.
\end{cases}
$$

On printed page 2 it introduces an extension to an entire function f, with
both of the following forms in the same unnumbered display:

$$
\begin{aligned}
f(x)
&=\frac{x}{2}\cos^2\!\left(\frac{\pi}{2}x\right)
  +\frac{3x+1}{2}\sin^2\!\left(\frac{\pi}{2}x\right)\\
&=x+\frac14-\frac{2x+1}{4}\cos(\pi x).
\end{aligned}
$$

The paragraph immediately following that display explicitly states
$f(x)=T(x)$ for $x\in\mathbb Z^+$. It identifies the non-negative real axis
as $\mathbb R^+=[0,\infty)$ and says the paper primarily considers iterates
there. In particular, zero is included in that real study domain; the stated
positive-integer agreement clause does not include zero. The definition has
no additional parameters or theorem hypotheses to discharge here. Its entire
function terminology is recorded as the source's description, not as a
separately verified analytical result.

The abstract on printed page 1 uses a broader map convention:
$T:\mathbb Z\to\mathbb Z$, with the same odd and even branches. It prints
the half-angle form of f and describes it as interpolating T on
$\mathbb R$. Thus the abstract includes negative integers in T's domain;
the introduction's explicit agreement statement is restricted to positive
integers. These two source formulations are retained separately.

## Corpus use and boundary

[[theory/wall/smooth_flow/L171_connection_cocycle_nonconstant/_index|L171
uses this definition as attribution for its function f_C]]. Its quoted
formula agrees literally with the second line of the source display, apart
from naming the function f_C instead of f. Its odd branch $(3n+1)/2$ and
even branch $n/2$ use the same shortcut convention.

L171 states agreement for every integer. That is broader than the
introduction's explicit positive-integer clause, although the abstract itself
uses the all-integer map domain. L171 records the integer agreement and its
analytical facts as in-tree derivations. This definition record supplies
attribution and the source's domain wording; it does not verify those
derivations or import a dynamics theorem as a premise. No mathematical
bridge or consumer proof obligation is discharged by this source reading.

## Original author reading coverage

Read status: claims checked for the displayed definition and the stated
map/domain conventions only, by comparison with the images of printed/PDF
pages 1–2. Coverage includes the title and author, both parity branches,
both printed forms of f, the abstract's integer domain, the introduction's
positive-integer agreement clause, and its non-negative real study domain.

This is a definition extraction, not a theorem or a proof extraction. The
agreement clause is located immediately after the defining display on
printed page 2; its justification is not checked here. No source proof has
been read or verified. Other text on those pages, including dynamics
assertions, is outside this coverage; PDF pages 3–18 remain uninspected.
No attracting-cycle result, analytical inequality, or cocycle argument is
extracted. The comparisons are author checks, not independent verification.

## Retained source-statement review

A later [[library/chamberland_1996_continuous_extension_real_line/evidence/verify/extension_definition/_index|independent
source-statement review]] returned **PASS (refutation-failed)** on the exact
reviewed source records and permitted L171 attribution excerpts at revision
`61bd1d485388ad7a5cb422a0eb8962c8389674a8`. The
[original report](evidence/verify/extension_definition/assets/REPORT.md.txt)
and [source map](evidence/verify/extension_definition/assets/SOURCE_MAP.md.txt)
preserve the literal-definition and explicit-convention comparisons, exact
input identities, and the reviewer's broader contextual reading of the same
two PDF pages. Rendered, displayed, actually read and assessed coverage are
recorded separately; the author's narrower account above remains historical.

The decision is limited to the unnumbered definition, necessary explicit
shortcut-map/domain conventions, held-copy identity/locators, explicit
definition closure, and source-facing reading/attribution qualifications.
It keeps the abstract's integer domain, the introduction's positive-integer
agreement and the real study domain including zero distinct. Entire is source
terminology; no formula-equivalence proof, all-integer agreement, analytical
or dynamical fact, consumer derivation/application or tier is accepted.
The inherited page count, publication/journal mapping, author-hosted provenance
and text-layer characterization remain unverified. Historical author reading
and local proof or machine-check claims are outside the review's verdict.
