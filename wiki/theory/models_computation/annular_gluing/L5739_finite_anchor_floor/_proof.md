---
name: theory/models_computation/annular_gluing/L5739_finite_anchor_floor/_proof
title: "A finite floor for critical anchors \u2014 proof"
desc: "A complete exact census of eligible anchors below 2^29 uses literal gain trees, finite source caps and thirteen complete source partitions."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# A finite floor for critical anchors — proof

Every relevant anchor is an odd integer congruent to 2 modulo 3,
since its last incoming valuation is 1. Thus below \(2^{29}\) the census
domain is exactly \(z=5,11,17,\ldots<2^{29}\). The finite core gives
\(m\ge3080831>2^{21}\). Hence \(A_s>H(m)\ge336\), and strict
reverse ballot \(10A_s<19s\) gives \(s>40\).

For a proposed gain floor \(g_0\), enumerate every literal reverse path
through depth 40 with predecessors at least 33, positive credits
\(c_j=19j-10B_j\), and \(c_j\ge g_0\) whenever \(B_j\ge11\).
The latter is necessary because the common overshoot is at most 11.
An empty tree excludes any failure with gain at least \(g_0\).
Survival is monotone in the gain floor. Bisection gives a sound ceiling
\(G\le99\), with \(G=3\) meaning no allowed gain. The sentinel 100
encodes the proved global bound 99, without claiming extinction there.

For each remaining anchor compute its actual finite \(\lambda\) and
\[
M=\operatorname{iroot}_{225}\!\left(
\left\lfloor(2^{8(\lambda+G)}-1)/z^{15}\right\rfloor\right).
\]
If \(M<3080831\), the finite core excludes it. Otherwise run the full
L5730 source-cell partition. Every valuation child partition is exact,
and exhaustion of a computational cap is a failed check.

Only the following thirteen anchors need that last partition. The tuple
following each anchor is \((\lambda,G,M,\text{cells},\text{singletons},
\text{full windows})\); all are pinned and recomputed by the checker.

| z | lambda | G | M | Cells | Singletons | Full windows |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 139692863 | 660 | 4 | 3664140 | 51952 | 23919 | 0 |
| 209539295 | 667 | 13 | 5290360 | 170396 | 80360 | 0 |
| 216136943 | 667 | 12 | 5150915 | 160694 | 75731 | 0 |
| 248342867 | 674 | 10 | 5772705 | 178001 | 81045 | 0 |
| 256162301 | 674 | 13 | 6202855 | 185042 | 82147 | 0 |
| 314308943 | 658 | 23 | 5277754 | 169519 | 79973 | 0 |
| 324205415 | 658 | 21 | 5013546 | 150985 | 71042 | 0 |
| 372514301 | 665 | 19 | 5618753 | 169298 | 76715 | 0 |
| 380975615 | 739 | 12 | 29248933 | 1588751 | 769678 | 6 |
| 430106267 | 763 | 6 | 45212374 | 2123201 | 910713 | 9 |
| 471463415 | 649 | 32 | 5137002 | 159723 | 75467 | 0 |
| 486308123 | 649 | 30 | 4879840 | 141474 | 66483 | 0 |
| 489853919 | 746 | 11 | 33346618 | 1817402 | 808378 | 7 |

The complete census contains 89478485 eligible anchors. Of these, 83765804
have no admissible gain-four reverse tree at depth 40, 5712668 have an
exact source cap below the finite core, and thirteen require the displayed
complete source partitions. These counts sum to the full domain.

Every eligible anchor is covered by exactly one of these exclusions. The
full census, not a cached table or the optional 10000-anchor slice, is the
computational premise. Source caps are conditional on the anchor, so this
result is not an unconditional P16 range for original sources. It supplies
no limiting shell density, independence on short annuli, or asymptotic
complexity lower bound. Native cycle maps lack the literal core/drift
premises and are not subjected to this literal-only census.
