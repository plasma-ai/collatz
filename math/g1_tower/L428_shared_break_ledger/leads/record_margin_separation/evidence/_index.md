---
name: g1_tower/L428_shared_break_ledger/leads/record_margin_separation/evidence
desc: |
  Machine evidence for both record-margin separations: the two
  schedules built explicitly, their structural laws checked rather
  than assumed, the vanishing clearance / recurring depth-zero pd
  times and the H1-holding / depth-1-anchors-recurring patterns
  computed exactly, with controls that must behave differently.
tags: []
sources: []
created: 2026-07-29T10:00:00Z
updated: 2026-07-29T10:00:00Z
---

# g1_tower/L428_shared_break_ledger/leads/record_margin_separation/evidence

[[g1_tower/L428_shared_break_ledger/leads/record_margin_separation/_index|..]]

[[g1_tower/L428_shared_break_ledger/leads/record_margin_separation/evidence/main.py|main.py]]:
The obstruction-confirming probe, two legs: the backward separation (structural
laws, horizon soundness, three obstruction checks, one control) and the forward
separation (structural laws, exact clearances, the pd pattern with H1 holding,
recurring depth-1 anchors, tail soundness, three controls) -- exit 0 = both
separations stand; writes `output/results.json`.

***

`main.py` is an **obstruction-confirming** probe, so exit 0 means the lead's
obstructions still hold: it builds the two schedules the lead describes, verifies
that each really does obey the structural laws it claims to obey rather than
asserting them, and then computes `D3` and `pd` from L527's definitions to show,
on the first schedule, that the clearance vanishes on every late block and
depth-zero pd times recur in every one of them (anchor depths tend to infinity,
H1 fails), and, on the second, that every clearance is exactly `3i` or `3i+1`,
the minimum pd depth grows like `⌈3i/5⌉`, and depth-1 anchors recur forever (H1
holds, anchor depths do not tend to infinity).

Three cautions are built in. Statements are read only over the first three
quarters of the constructed schedule, and a separate arithmetic check confirms
that the unbuilt tail cannot raise any clearance reported inside that horizon —
so no reported value depends on where the construction stops. The structural laws
are checked pointwise, because the whole force of the separation is that the
counterexample is not structurally illegal. And a **control** re-runs the same
computation with the gap law weakened from `g_i = 2i` to `g_i = i`, where the
clearance must *not* vanish: without it, a probe that reported success on any
schedule whatsoever would look identical to this one.

Standard library only, integers only, no floating point, deterministic, under a
second. Exit 0 iff every structural law holds, the obstruction holds, and the
control behaves differently. The probe exhibits no `T`-orbit and claims none — it
confirms a separation over schedules, which is exactly the scope the lead states.
