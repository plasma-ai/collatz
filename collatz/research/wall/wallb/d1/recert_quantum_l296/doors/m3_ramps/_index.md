---
name: research/wall/wallb/d1/recert_quantum_l296/doors/m3_ramps
desc: |
  Open door: the re-certification ramps at M >= 3. The cone gives
  the first depth-M entry 3M <= 2k generally, but the exact
  per-segment deficit below FR3's cap is computed here only at
  M = 2. The honest expectation is a per-M minimum-N gauge on
  funded segments, not a kill — at M >= 3 the corridor is wide
  and a bounded deficit cannot close it. The M >= 3 pricing and
  the M >= 4 saturation live on L299/L300/L532's rows.
tags: []
sources: []
status: open
created: 2026-07-24T02:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/wall/wallb/d1/recert_quantum_l296/doors/m3_ramps

[[research/wall/wallb/d1/recert_quantum_l296/doors/_index|..]]

***

**The face.** RC1's ramp is the M = 2 exact form: on segments whose
maximal 1-runs have length <= 2, the starting coast's cone forces
3O <= 2N - 3. The same cone speaks at every depth — a depth-M run
entry at offset k obeys 3M <= 2k — so each M has its own ramp: an
exact maximal odd count over the cone-legal words with runs <= M, and
a deficit against FR3's cap 3O(M) <= 2MN/(M+1) obtained the same way
(DP over the constraint set, extremal word, integer feed-back into
the funded form).

**What to expect.** At M = 2 the deficit (three integer units) fed
into FR1(b) forces a 27-step minimum on funded segments. At M >= 3
the corridor [1/log2(124/41), M/(M+1)] is wide: a bounded per-segment
deficit shifts the funded floor by a bounded amount and cannot empty
the corridor. The honest deliverable on this face is a per-M
minimum-N gauge — the analogue of "O >= 17 and N >= 27" for each M —
not a kill. A kill would need a mechanism that grows with the
segment, not a fixed quantum.

**Beyond this claim's arithmetic.** This door records the face as it
stands at this claim's own arithmetic — within this claim the deficit
is computed only at M = 2. The M >= 3 pricing lives on its own rows:
the sharp M = 3 ramp on [[theory/wall/wallb/d1/L299_m3_ramp/_index|L299]]
(4O <= 3N - 6, exceptional cell N = 3), the (9, 14) minimum-N gauge on
[[theory/wall/wallb/d1/L300_m3_corridor/_index|L300]], and the M = 4/5
pricing (c(4) = 5, c(5) = 8) with the M >= 4 saturation — the corridor
M-stationary, the expectation "a bounded deficit cannot close it" made
exact — on [[theory/wall/wallb/d1/L532_corridor_saturation/_index|L532]].
