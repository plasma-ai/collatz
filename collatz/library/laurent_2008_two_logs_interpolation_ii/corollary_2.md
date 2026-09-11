---
name: library/laurent_2008_two_logs_interpolation_ii/corollary_2
desc: |
  Laurent (2008), Corollary 2: the original real-positive two-logarithm
  bound, inherited hypotheses, height and scale definitions, and the C2
  row of Table 1. Statement checked against page images; source proof and
  corpus applications unchecked.
tags: []
sources: []
created: 2026-09-11T03:29:14Z
updated: 2026-09-11T07:40:50Z
---

# library/laurent_2008_two_logs_interpolation_ii/corollary_2

Michel Laurent, *Linear forms in two logarithms and interpolation determinants
II*, Acta Arithmetica 133(4) (2008), 325-348,
[DOI 10.4064/aa133-4-3](https://doi.org/10.4064/aa133-4-3).
Corollary 2 and Table 1 are on printed page 328
([held PDF, page 4](laurent_2008_two_logs_interpolation_ii.pdf#page=4), index 3).
The general definitions are on printed page 326 (PDF page 2, index 1).
The [source digest](_index.md) records the held version and its corpus uses.

Historical author read status: **claims checked**, limited to the statement,
its necessary definitions and inherited hypothesis, and the $C_2$ row of
Table 1 below. That author comparison is separate from the retained
independent source-statement **PASS / refutation-failed** disposition. The
review covered these literal clauses, explicit definition closure and bounded
source-negative claims, plus the new source-facing L80/L116 qualification
notes. The source proof, table construction/arithmetic and both corpus
applications remain unchecked; no claim or tier changes. See the
[retained review and scope record](evidence/verify/corollary_2/_index.md).

## Original setup and definitions

On printed page 326, Laurent defines the absolute logarithmic height of an
algebraic number $\alpha$ of degree $d$ over $\mathbb Q$ by

$$
\mathrm h(\alpha)=\frac{1}{d}
\left(\log|a|+\sum_{i=1}^{d}\log\max(1,|\alpha^{(i)}|)\right),
$$

where $a$ is the leading coefficient of the minimal polynomial of $\alpha$
over $\mathbb Z$, and the $\alpha^{(i)}$ are its conjugates in $\mathbb C$.

The same page takes $\alpha_1,\alpha_2$ to be two non-zero algebraic numbers,
viewed in $\mathbb C$, and $\log\alpha_1,\log\alpha_2$ to be **any
determinations of their logarithms**. It sets

$$
\Lambda=b_2\log\alpha_2-b_1\log\alpha_1,
$$

where $b_1,b_2$ are positive integers. The source says, without loss of
generality, to suppose $|\alpha_1|,|\alpha_2|\geq 1$, and puts

$$
D=[\mathbb Q(\alpha_1,\alpha_2):\mathbb Q]
  /[\mathbb R(\alpha_1,\alpha_2):\mathbb R].
$$

On printed page 328, before Table 1, it sets

$$
b'=\frac{b_1}{D\log A_2}+\frac{b_2}{D\log A_1},
$$

where $A_1,A_2$ are real numbers $>1$ such that

$$
\log A_i\geq\max\{\mathrm h(\alpha_i),|\log\alpha_i|/D,1/D\}
\qquad(i=1,2).
$$

For $m=10,12,\ldots,30$, the source defines coefficients $C_1=C_1(m)$ and
$C_2=C_2(m)$ by Table 1. Its $C_2$ row is reproduced below.

Corollary 1, immediately preceding Corollary 2 on page 328, assumes that
$\alpha_1$ and $\alpha_2$ are **multiplicatively independent**.
Corollary 2's word “moreover” retains that hypothesis. Corollary 1's separate
conclusion is not extracted here.

## Original statement

**Corollary 2.** Suppose moreover that the numbers
$\alpha_1,\alpha_2,\log\alpha_1,\log\alpha_2$ are real and positive. Then

$$
\log|\Lambda|\geq
-C_2D^4\bigl(\max\{\log b'+0.38,m/D,1\}\bigr)^2
\log A_1\log A_2
$$

for each pair $(m,C_2(m))$ from Table 1.

The sign is the printed non-strict $\geq$. The maximum retains all three
entries, including $m/D$ and $1$, and the decimal offset is printed as $0.38$.
The general setup's choice of logarithms is restricted here by the explicit
requirement that both chosen logarithms be real and positive. No principal
branch condition or separate logarithm-base declaration is added to the
source's wording. The inspected setup and Corollaries 1-2 do not state a
separate $\Lambda\ne0$ hypothesis; the multiplicative-independence and
positive-integer coefficient hypotheses are retained as printed.

## Table 1. Main constants — the Corollary 2 row

This is the $C_2$ row of the shared Table 1 on page 328, keeping the original
$m$ column headings, row label, and one-decimal precision. The table's other
row, $C_1$, belongs to Corollary 1 and is not part of this extraction.

| $m$ | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $C_2$ | 25.2 | 23.4 | 22.1 | 21.1 | 20.3 | 19.7 | 19.2 | 18.8 | 18.4 | 18.1 | 17.9 |

The source itself uses the notation $C_2=C_2(m)$; it is not a name introduced
by the corpus consumer. The corollary quantifies over the listed pairs.
These are the printed coefficients for the stated bound, with no assertion
here of optimality, additional precision, interpolated values, or an extension
to unlisted $m$. The table's numerical construction has not been read or
recomputed, and this transcription does not verify that construction.

## Coverage and limits

The holding record describes a 24-page publisher PDF with SHA-256
`c51d52f643ceef39ffa2413ca1ab59edba48f9664a87a2d2c55a41dbafb9cdc1`.
The extent, ending page 348, DOI and publisher/download/license assertions
are inherited or external metadata, not independently verified by this review.
The following table preserves the historical author's narrower page-image
account; it is not the later reviewer's full-page contextual read set.

| Printed page | PDF page (index) | Inspected material retained here |
| --- | --- | --- |
| 325 | 1 (0) | Journal header, title, author and printed page label only. |
| 326 | 2 (1) | Height and its ingredients; algebraic numbers, logarithm determinations, $\Lambda$, positive integer coefficients, modulus convention, and $D$. |
| 327 | 3 (2) | Printed header/page label only; no mathematical statement coverage. |
| 328 | 4 (3) | $b'$, the $A_i$ constraints, the discrete $m$ domain, Table 1's $C_2$ row, inherited multiplicative independence, and every clause of Corollary 2. |

The author reported finding the required statement and definition closure
on pages 326 and 328, with no missing clause identified in that reading.
Theorem 2 was not used as an additional statement dependency or extracted.
The author account reports no source proof paragraphs read and no established
proof locator; it leaves later Corollary 2 references and later pages unread,
and records no consultation of an erratum or alternative version.

The independent reviewer instead read all of PDF pages 1-4 (printed 325-328)
as context. Its PASS assesses the necessary explicit setup on page 326 and
the selected definitions, inherited hypothesis, $C_2$ row and Corollary 2 on
page 328, together with their locators and bounded source-negative/closure
assertions. Adjacent results and proof-related discussion on those four pages
remain contextual only; no proof or neighboring-result verdict follows.
No later page, erratum or other version was read by that reviewer.

In particular, the bounded nonvanishing finding concerns the inspected formal
setup and Corollaries 1-2. It does not assert absence of introductory
nonvanishing discussion, infer a proof of nonvanishing, or waive a printed
hypothesis. Historical author-reading activity and external publication or
license metadata are not reconstructed from this review.

## Corpus correspondence

The
[[research/g0_cycles/primitive_part_effectivity_l80/doors/coprime_base_points/_index|L80 coprime-base-points source-use record]]
names Corollary 2 and its constants, records a specialization at
$(b_1,\alpha_1,b_2,\alpha_2)=(n,2,k,3)$ with $D=1$, and explicitly says this
input is not consumed on its proof path. Its expression in $n,k$ and $\log 3$
is not the literal general statement printed above: the source retains
$D,A_1,A_2,b'$ and its three-entry maximum. The correspondence, including scale
choices and logarithm comparisons, has not been checked here. Neither the
consumer's uniformity and $\beta_0$ claims nor its primitive-part boundary has
been evaluated by this extraction.

The
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/m_aware_margin_bound/_index|L116 m-aware-margin-bound comparison]]
provides genre context only. No assertion is made that Laurent literally states
that consumer's polynomial model. Its model, crossing calculation, residual
window, and applicability of Laurent remain outside this reading.
