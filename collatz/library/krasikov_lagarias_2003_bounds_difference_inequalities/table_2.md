---
name: library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2
title: 'Table 2: numerical lower bounds without truncation'
desc: |
  Table 2 of the held 2002 preprint: the k = 11 numerical data and
  printed gamma ladder used by L83, L148 and L149. Computation
  attribution and supremum notation are explicit; the decimals
  are not exact feasible-point or optimality certificates.
tags: []
sources:
- I. Krasikov and J. C. Lagarias, Bounds for the 3x+1 Problem using Difference Inequalities, arXiv:math/0205002v1 (30 April 2002), Table 2, pp. 16-17.
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T00:00:00Z
---

# Table 2: numerical lower bounds without truncation

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Source identity and bounded reading coverage]]

***

## Source and reported values

**Table 2, “NLP Lower Bounds: No truncation of advanced terms”, is on
printed page 16, PDF file page 16**, in arXiv:math/0205002v1 dated
April 30, 2002. This is preprint pagination; the journal edition has
not been compared. The table's `k = 11` row prints:

| k | gamma_k | lambda_k | C_k^max | bar_c_(k,k) | bar_c_(k-1,k) | Difference of the means |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | 0.8417560 | 1.7922310 | 98.4009647 | 7.1552344 | 6.7695583 | 0.3856761 |

The text immediately before the table says it gives bounds for the
optimal parameter of `LNT_k(lambda)` for `2 <= k <= 11`; it attributes
the values through `k = 9` to reference [2], and the new `k = 10,11`
values to **D. Applegate**. The source's introductory discussion on
page 2 names the earlier work as Applegate–Lagarias (1995). No computation
from either work has been rerun here.

The reported gamma column used for the L148/L149 comparisons is:

| k | Printed gamma_k |
| --- | --- |
| 2 | 0.4365880 |
| 3 | 0.6112620 |
| 4 | 0.6891080 |
| 5 | 0.7335790 |
| 6 | 0.7608180 |
| 7 | 0.7825670 |
| 8 | 0.8031960 |
| 9 | 0.8168300 |
| 10 | 0.8295450 |
| 11 | 0.8417560 |

## Definitions and numerical standing

The program, principal coefficients `c_k^m`, objective `C_k^max`,
residue set `[3^k]`, and three-lift minimum `bar_c_(k-1)^m` are described
with their printed index qualifications in
[[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|the Theorem 2.2 extraction]].
Pages 16–17 define the table's means by

    bar_c_(k,k) = (1/3^(k-1)) sum_{m in [3^k]} c_k^m,
    bar_c_(k-1,k) = (1/3^(k-2)) sum_{m in [3^(k-1)]} bar_c_(k-1)^m.

The final column is labeled `bar_c_(k,k) - bar_c_(k-1,k)`.
These formulas and column values are transcriptions, not recomputed
statistics or a reconstruction of the underlying feasible vector.

The exponent associated with a parameter is `gamma = log_2 lambda`
(page 2 and the Theorem 6.1 proof pointer on page 16). Page 17 defines
`lambda_k` as the supremum of parameters for which `LNT_k(lambda)` has
a feasible solution. The printed decimals report numerical data; they
do not specify exact supremum values, error intervals, rounding
directions, or rational feasible-point coordinates. In particular,
`0.8417560` is the printed gamma entry, not an asserted exact value of
`log_2(1.7922310)`. Nor does the table certify attainment or exact
optimality merely by using a `lambda_k` column heading.

The source's proof of [[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Theorem 6.1]]
points to a computer-found positive feasible solution at `k = 11`,
`lambda = 1.7922310`, and invokes Theorem 2.2. This is the source's
stated provenance. **Feasibility remains numeric-LP grade here.**
Neither these finite printed values nor their transcription supplies an
exact-arithmetic feasibility check. The extracted packet does not
provide the principal and auxiliary coordinates needed for such a
check; no exact vector, LP solve or optimality proof is supplied here.

## Corpus uses and read status

[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]]
uses the `k = 11` lambda and objective data in its conditional
scale-free floor. Its hypotheses and target-map bridge remain its own
obligations; the [[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Theorem 2.2 page]]
distinguishes the direct residue-class domain from broader consumer
wording. The [[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|exact-LP certification door]]
remains open: this record identifies its numerical input, without
certifying that input or closing the door.

[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] and
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]]
use the gamma digits as consistency comparisons with their own
untruncated calculations, not as proof dependencies. The printed source
values above supply that comparison data only. An identity between a
consumer's supremum and the source's supremum requires separate
mathematics; matching displayed digits cannot establish it. L149's
comparison prints `0.689109` beside the source's `0.6891080`; the displayed
values differ at the sixth decimal place. This is a transcription
comparison, not an audit of the
consumer's calculation.

**Read status: claims checked for the reported data and definitions
specified here; numerical feasibility and proofs not verified.** The
caption, columns, `k = 11` row, listed gamma digits and attribution were
compared against the page-16 image; means and supremum notation were
checked on pages 16–17, with program definitions on pages 3–5 qualified
as on the Theorem 2.2 page. The retained L83 standing discussion records
an older statement-interface audit; that record does not independently
accept this page or certify the numerical feasible point.

The [[library/krasikov_lagarias_2003_bounds_difference_inequalities/evidence/verify/theorem_2_2_table_2/_index|retained scoped source-fidelity review]]
records PASS for revision `95db850ba522b82f5a312fe7f118a54029f2c40c`. That pin
excludes this filing link and later metadata; the verdict grants no source or
consumer proof, numerical or LP certificate, or tier award.
