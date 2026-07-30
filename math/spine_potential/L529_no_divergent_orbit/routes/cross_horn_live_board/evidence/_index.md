---
name: spine_potential/L529_no_divergent_orbit/routes/cross_horn_live_board/evidence
desc: |
  Machine evidence for the cross-horn map: the weakest-joint probe
  at the head of the first gap -- the exact falsification of the
  naive pd/anchor identification, the pullback conclusion, the
  clearance characterization, and the census the map's prose quotes,
  with mutation controls on the two load-bearing checks.
tags: []
sources: []
created: 2026-07-29T10:00:00Z
updated: 2026-07-29T10:00:00Z
---

# spine_potential/L529_no_divergent_orbit/routes/cross_horn_live_board/evidence

[[spine_potential/L529_no_divergent_orbit/routes/cross_horn_live_board/_index|..]]

[[spine_potential/L529_no_divergent_orbit/routes/cross_horn_live_board/evidence/main.py|main.py]]:
The weakest-joint probe: six exact-integer checks at the head of the map's first
gap plus two mutation controls (eight recorded booleans) -- exit 0 = the naive
pd/anchor bridge is falsified and every other check passes; writes
`output/results.json`.

***

`main.py` re-proves no cited row. The map's first open gap is entry 3, and its
weakest joint is that gap's opening move: the identification of L527's pd
checkpoints with L379's canonical odd-run anchors. The probe settles that joint
exactly on a finite domain, and in the direction that matters — it **falsifies**
the identification, so that no rate law is built on a false equality of
checkpoint sets. It then checks what survives: that every noncanonical
positive-depth pd time pulls back through its odd run to an anchor that is itself
pd, and that the clearance characterization decides pd status inside every
complete block. Finally it checks that the census the map's prose quotes
reproduces to the digit, including the first witness — seed 3, time 1, value 5,
depth 1, anchored at value 3.

`pd` is computed straight from L527's definition, an explicit maximum over the
orbit's future, so the probe does not presuppose the suffix-record reformulation
it exercises. The truncation of each orbit at its first `1` is verified as
arithmetic rather than assumed: the `1,2` cycle's depths are `1,0,1,0,…` and
their scores never exceed the score at the first `1`.

Both load-bearing checks carry **mutation controls** — the same sweep re-run
against a deliberately perturbed prediction, which must fail. The control on the
pullback flips its actual conclusion (that the run anchor is pd) rather than a
clause that holds trivially, because a control that cannot fail is worse than no
control at all.

Standard library only, integers only, no floating point, deterministic, under a
second. Exit 0 iff the naive bridge is falsified, the pullback and clearance
checks pass, the quoted census reproduces, and both controls fail as designed.

What the probe cannot do is seek the falsifier that matters: a divergent orbit.
It supports no asymptotic claim, and entry 3 remains a gap whatever it prints.
A failure is a defect in the map, never in the cited rows.
