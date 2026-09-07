---
name: research/models_computation/terras_coding_nonregular_l69/doors/per_length_saturation
desc: |
  Dormant door: prove per-length saturation — that the states of
  live prefixes of each single length l (large enough in terms of
  j) already realize all ord_{2^j}(3) * 2^j residue pairs mod 2^j.
  The claim proves saturation over all lengths together; per-length
  attainment is machine-observed (all caps hit by l = 22 for
  j <= 6) but unproved.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/terras_coding_nonregular_l69/doors/per_length_saturation

[[research/models_computation/terras_coding_nonregular_l69/doors/_index|..]]

***

**Dormant.** Theorem 2 counts the depth-j Nerode classes of
live prefixes with all lengths taken together; the C2 construction
uses base prefixes of unboundedly many lengths (m ranges over an
arithmetic progression), so it says nothing about any single length.
The machine data shows the caps 2, 8, 16, 64, 256, 1024 (j = 1..6)
are attained by the states of length exactly 22 already, and the
per-length counts are monotone in the observed range. An
independent fresh-context verification re-verified attainment for
j <= 6 by its own lookahead-graded BFS — the same counts at
first-attainment lengths 2, 6, 8, 9, 13, 22 — and confirmed
SINGLE-length saturation at those same lengths, so the observation
this door records is machine-true from two independent codepaths;
the length-uniform proof remains the open part.

**What a proof would add.** A length-uniform C2 (every target pair
realized at every length l >= L(j), with explicit L(j)) would turn
the resolution scale into a statement about R's slices: the depth-j
Nerode complexity of R_k itself would be pinned for k beyond an
explicit bound, sharpening the min-DFA growth account from an
observed table to a two-sided formula. The natural route is a
padding argument: absorb the length slack into windows landing on
r = 0 (which preserve the A-class and move the lift), turning the
existing assembly into a fixed-length one. The bookkeeping — how
much length the base family and the lift-control window consume —
is the open part; no obstruction is known.
