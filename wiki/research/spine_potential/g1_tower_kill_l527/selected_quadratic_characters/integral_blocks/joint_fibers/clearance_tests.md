---
name: research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/clearance_tests
title: "Full quadratic fibers and clearance tests"
desc: |
  Exact full graph prices, complete kernel replay and finite clearance gains on literal controls.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# Full quadratic fibers and clearance tests

***

[[theory/g1_tower/L12588_residue_graph_norm/_index|The graph norm theorem]] pays every integer correction. [[theory/g1_tower/L12591_selected_clearance_price/_index|The open clearance-price estimate]] states the uniform obligation; these finite results do not prove it.

## Complete paid fibers

was first tested
on seed2 at oldm23,m37. It produced log2 price 43.467828 and paid bound
44.189439, against an already known full-form price 14.775076. That failed
search does not lower-bound the minimum. Including the correction in the
reduction metric repaired this implementation:

| Source/control | oldm -> m | s | full log2 price | log2 B | old second-moment log2 bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| seed2 | 23 -> 37 | 6 | 14.933898 | 15.163861 | 29.255251 |
| seed2 | 33 -> 57 | 6 | 14.242564 | 14.444504 | 48.771787 |
| dense | 37 -> 65 | 6 | -2.953098 | -2.802328 | 6.395989 |
| ordinary C28 | 31 -> 56 | 5 | 44.676979 | 44.676979 | 67.295866 |
| ordinary C4099 | 2 -> 4 | 0 | 1.152003 | 1.152003 | 1.152003 |
| thin clearance | 27 -> 45 | 6 | -0.837409 | -0.536268 | 3.575415 |
| thin clearance | 32 -> 55 | 6 | -2.715676 | -2.412101 | 3.582440 |
| thin clearance | 37 -> 65 | 6 | -3.137158 | -2.943253 | 6.757574 |

The head cutoff is m-oldm; these oldm are splitting parameters, not a claim
that consecutive endpoint orders have those values. The complete new
lattice is retained in every row. C28 uses original source multiple 1.
C4099 uses multiple 2 and price 20/9, attaining the previously known full
selected minimum despite its empty sufficient cone. No replacement C is
used. At the captured native C3 cycle, m12, the complete source image has
rank zero and the selected price is explicitly infinity.

The shared graph checker keeps its checks under Python optimization and
reconstructs the equations from the saved coefficients without rerunning
the search. Explicit checks remain enabled under -O. All eight certificates
passed: native caps/contact, joint point/source and heads, complete kernel
rank, ambient saturation, exact projection, reconstruction, full price,
old second-moment comparison and graph/native volume ratio on the selected
fiber lattice. A prime-field rank lower bound plus the saturated independent
kernel witnesses proves completeness by an exact dimension sandwich.
It also checked (NC) on 20 fixed-seed combinations per certificate. These
are replay checks by the author, not an independent verification tier.
The theoretical proof of (NC) in L12588 applies to every vector.

Certificate lifts have been translated by an integer kernel element to
keep their stored integers short. This changes neither r nor the correction
residues, image, head, form or price. The graph is always priced in the full
original coefficient space. An unsuccessful finite search would remain
unknown, not infinity; the C3 infinity instead follows from the complete
zero source image.

## Clearance comparisons

Finite gain tests used a lower bound ell_ifor EVERY nonzero old native
form and a constructed full new price u_(i+1), so the certified saving is

    gamma Delta m+Delta e - log2(u_(i+1)/ell_i).

It is not a ratio of two upper witnesses. The saved squared rational ratios
make each comparison exact. Cumulative gains use the FIRST lower bound and
LAST upper price, rather than adding unrelated certificates.

| Literal path | first -> last m | actual intervening sum Q | certified cumulative gain (bits) |
| --- | ---: | ---: | ---: |
| dense | 29 -> 65 | 124 | 22.714530 |
| sparse | 27 -> 58 | 138 | 17.547902 |
| seed2 | 10 -> 57 | 66 | 19.121274 |

The dense 29->37 segment contains an additional pd anchor of depth 4;
its block sum is 30, not the direct-anchor clearance 10. The code accounts
for this. The sparse 27->31 certificate is negative (-1.034460 bits), so
it establishes no positive local gain there. This is an undecided local
comparison, not a counterexample to the minima or an amortized inequality.

## A logarithmic-clearance first test

Using their
FULL graph costs and old full-native Gram lower bounds gives:

| transition | Q | certified saving in bits | cumulative saving |
| --- | ---: | ---: | ---: |
| 45 -> 55 | 7 | 2.989815 | 2.989815 |
| 55 -> 65 | 8 | 2.400908 | 9.671342 |

Both pass the first test eta=1/50 exactly: if R is the saved squared gain
ratio, the check is R^25>=2^Q. The cumulative test uses sum Q=15 and also
passes. The shared exact gain checker records these integer comparisons. These
are finitely many certified lower savings, not an all-stage estimate.

The shared evidence retains all exact input words, forms and rational bounds.
The native, signed and quinary roots, negative quinary margin, C63 derivative
payment and Delta(M)=9(M-7)/4096 remain unchanged. C4099 is checked in its full
selected class. All arithmetic and constructions are author-recorded.


The complete old zero-head class is also separated from these full repairs.
For random-word windows 23->37 and 37->57, exact all-nonzero zero-head
log-price lower bounds are approximately28.795279 and28.029118, while
full positive native forms cost approximately14.775076 and13.967888.
The squared rational inequalities prove savings greater than14 bits in
both cases. At10->23 the entire old zero-head lattice is zero, but the full
positive class is present. The shared replay checks complete kernel ranks,
full old/new forms and the exact inequalities; none is an upper/upper ratio.
