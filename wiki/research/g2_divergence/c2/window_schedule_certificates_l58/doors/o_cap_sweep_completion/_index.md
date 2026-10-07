---
name: research/g2_divergence/c2/window_schedule_certificates_l58/doors/o_cap_sweep_completion
desc: |
  Open door: complete and widen the windowed sweeps. The winning
  window top sits AT the searched odd-cap at k = 6, 7, 8 and at
  BOTH grid edges at k = 9; the k = 9 deeper-depth probe never ran;
  trivial baselines are missing at k = 8 (eps = -1) and k = 9; and
  k = 8, 9 have no independent eps = -1 search (transport witnesses
  only). Every completed cell can only raise the certified ladder.
  Status: open.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:46:58Z
---

# research/g2_divergence/c2/window_schedule_certificates_l58/doors/o_cap_sweep_completion

[[research/g2_divergence/c2/window_schedule_certificates_l58/doors/_index|..]]

***

Every windowed exponent in the claim's ladder is a lower bound at
stated caps, and at k = 6..9 the winners sit on grid edges, the
signal that the caps bind. The recorded completion program, in
priority order:

**The odd-cap edge.** The winning window tops sit at the searched
o-cap at k = 6 and k = 7 (top scale 2^30/3^12, o-cap 12) and at
k = 8 (top cell (e, o) = (14, 9), scale 2^23/3^9, o-cap 9); at
k = 9 the winner (13, 8), scale 2^21/3^8, sits at BOTH the low-e
edge and the o-cap of its grid. A winner on a grid
edge is the standard signal that the grid, not the schema, set the
value: sweeping wider odd ranges (and lower e at k = 9) is the
highest-expected-gain completion. The historical pattern supports
it -- widening from the first search grids more than doubled the
window gains at k = 5..7.

**Killed and missing runs.** The k = 9 sweep was cut mid-grid and
its deeper depth-cap probe (D = 26) never ran; the k = 5 eps = +1
grid at D = 30 is formally incomplete (its optimum is pinned by the
complete eps = -1 sweep plus sign transport, so this is bookkeeping
completion only); the trivial baselines were never run at k = 9 and
at k = 8 for eps = -1 (so the k = 9 window gain is not yet
computable).

**Independent sign coverage.** Sign transport (_proof.md Corollary S)
makes independent two-sign searches a machine check of the transport
itself: at equal caps the two signs must return bit-identical
exponent, rate, window, and retirement data with weight vectors
exactly negation-related -- a check that PASSED at every level where
both signs were searched (k = 2, 5, 6, 7). At k = 8 and k = 9 the
eps = -1 exponents rest on machine-checked transport witnesses only;
independent eps = -1 sweeps there would close the last transport
checks in the ladder.

Everything here is finite computation inside the certified class --
no new mathematics is needed, only compute; and by the claim's
soundness theorem each completed cell can only raise (never
invalidate) the certified ladder. Interface fact worth restating:
each raised exponent automatically strengthens the completeness
barrier of
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] (its
falsifier quantifies over any exponent certified at any level).
