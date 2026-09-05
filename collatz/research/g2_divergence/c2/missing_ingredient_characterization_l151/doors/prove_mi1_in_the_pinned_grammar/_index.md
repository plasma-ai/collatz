---
name: research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/prove_mi1_in_the_pinned_grammar
desc: |
  Door on L151: prove MI-1 -- for every k, sign, and enrichment X in
  the pinned grammar G_k, adding G3 pin atoms never destroys the
  existence of a sub-exponent-1 witness model. The G3 factor is
  proved conditionally on the graft-stable fragment (L162); the
  three-part residual (<=-constant G1 atoms, G2 occupancy caps under
  grafting, the sub-floor band) is exact. Open.
tags: []
sources: []
status: open
created: 2026-07-23T22:55:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/prove_mi1_in_the_pinned_grammar

[[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/_index|..]]

***

**Target.** MI-1 in the claim's part (III): for every level k, every
sign, and every enrichment X in the pinned grammar G_k, the class
(i)-(vii)+X admits a witness model with counting exponent < 1
whenever (i)-(vii)+(X minus its G3 atoms) does. The quantifier
pinning is load-bearing and already done (statement, part III): the
unpinned form admits linear-benchmark atoms and is unclaimable.

**State of the attack.** The G3 factor is proved conditionally:
[[theory/g2_divergence/c2/L162_pin_graft_calculus/_index|L162]] shows that
for X in the graft-stable fragment (homogeneous and >=-constant G1
atoms), a model of exponent gamma < 1 with cap data plus a
pinned-class element under the cap composition yields a pinned
model at the max exponent -- with proven instances at k = 2,
eps = -1, X empty, every A >= 907 (one component carries the pin
alone). What remains is L162's exact three-part residual:
(1) <=-constant G1 atoms (an inflation algebra exists; no TRUE
separating atom is known); (2) G2 occupancy caps -- per-component
this is the integrality question, and under grafting
element-disjointness is a named hypothesis (sub-automatic caps are
refuted at k = 2 for occupancy 1, both signs; m >= 2 open);
(3) the sub-floor band, behind L162's own subfloor-band door.

**Why the door stays open.** Either outcome is decisive: a G2 or
band refutation names the missing ingredient INSIDE the
bounded-level grammar (sharpening Hypothesis MI's MI-a/MI-b split),
while compatibility extends the barrier to the full grammar and
forces the ingredient outside it. The question is exact; no route
to it is walled.
