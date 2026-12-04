---
name: theory/models_computation/L10959_polynomial_reader_bank_separators/_proof
title: "Exact separators for polynomial reader sub-cones — proof"
desc: "Argument, imported premises, and exact scope."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact separators for polynomial reader sub-cones — proof

***

## Exact subject and dual implication

Use the 1294 literal paths and their positive integer margins in L10953's
`evidence/assets/joint_rows.json`. They include the unchanged 331 GE rows,
65 unit edges, the 17 -> 13 edge, eight chain rows and all 889 run-swap rows.
Each endpoint is one ordinary positive integer; replay recomputes every path.
For a feature vector v and weights c>=0, the required finite inequalities are
c*(v(source)-v(target))>=margin.

A dual has nonnegative integer row weights w, positive mass
sum(w_i*margin_i), and nonpositive price in every feature column. Summing
the inequalities would give a nonpositive left side and a positive right
side, which is impossible. Scaling a rational coefficient vector does not
avoid this contradiction. The exact certificates in `evidence/assets/` retain
all weights, row indices, feature definitions, and expected exact charges.

## Five excluded finite cones

Every feature is zero at n=1. Else it reads the full canonical LSB-first
binary word. A mark is an occurrence of one of the 14 patterns of lengths
one through three. A pair counts starts i<j; overlapping contexts are allowed.

| Cone | Columns | Dual support | Maximum price | Zero prices |
| --- | ---: | ---: | ---: | ---: |
| Constant, 14 marks, 196 ordered pairs | 211 | 1294 | 0 | 1 |
| These and 225 products q(n)r(S(n)) of constants and marks | 436 | 1294 | 0 | 2 |
| First cone gated by n mod 3, n mod 8, ones parity | 3376 | 11 | 0 | 2969 |
| Also canonical high three bits and length parity | 21944 | 81 | 0 | 18486 |
| 127 globally polynomial raw bodies and all 16129 arithmetic products | 16256 | 176 | 0 | 4972 |

The first two duals put weight one on all rows and have margin mass 15375.
The third has mass 195515555681282. The other exact positive masses are
retained and recomputed from their integer witnesses. The fourth cone has
104 endpoint gate classes. Every other class has a zero column on these
rows, so its addition cannot restore feasibility.

## Polynomial subset and its precise scope

Decode each of L10953's 511 raw bodies as a nonnegative integer matrix
representation. Tensor products implement LM and MM bodies; transposition
implements MSB order. Here globally polynomial means uniformly polynomial
on all finite binary words before canonical and ordinary-unit gating.
Removing the single halt word does not affect this growth classification.
Trim by positive access and exit. A recurrent edge
of weight greater than one forces exponential growth. So does two different
same-label paths between the same endpoints inside an SCC: a fixed return
path closes the ambiguity and repetition doubles the count. A synchronous
pair automaton detects exactly such two paths by recording whether their
state sequences have differed before they meet again. If neither occurs,
each internal path is unique. A path crosses the SCC DAG at most d-1 times,
so the number of all accepted paths is polynomial in word length. This
proves the raw polynomial classification used by the checker; 127 bodies pass.

The exact classifier is replayed, including agreement of the decoded reader
with the raw scalar evaluator on all endpoints charged by the dual. The
pool itself is compared with the retained 511-body definition. Arbitrary-size
integer endpoint pricing then checks all 127 bases and 127^2 products.
No floating optimizer or discovery status supplies a conclusion.

The other 384 raw bodies must not be discarded from a general search: a
rejected raw series need not grow exponentially on the ordinary gated
domain, and a zero factor can mask another factor's growth in a product.
The full 511-body arithmetic-product bank is still undecided on the same
1294 rows. These finite duals exclude exactly the displayed cones and their
nonnegative sub-cones, not all regular marked-path readers.

## Integrality and controls

Rows use one source and its actual odd iterates; no independent CRT
realizers or 2-adic trajectories enter the dual. The literal halt guard is
part of feature evaluation. These tests make no full well-founded rank
assertion and cannot substitute for the complete native-cycle controls.
