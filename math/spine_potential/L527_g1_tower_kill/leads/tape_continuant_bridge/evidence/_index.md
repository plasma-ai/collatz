---
name: spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/evidence
desc: |
  Independent implementation from the raw L600/L601 definitions:
  the bridge congruence on a 6,144-word family at all eight
  standard-convergent rungs, the aligned-state recursion and
  zero-run dictionary, band-event equivalence, the mandatory
  modular convention, the universal seed-1 nonunit kill, and the
  gcd-23 census witness, with a two-mutation scratch-copy audit.
tags: []
sources: []
created: 2026-07-30T13:27:09Z
updated: 2026-07-30T13:27:09Z
---

# spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/evidence

[[spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/evidence/independent_bridge.py|independent_bridge.py]]: The independent checker: the convergent ladder re-derived by an
exact integer Gauss walk, (TB) on 24,576 shallow and 48 deep cells,
(ZR) on 175,424 offset probes, (BAND) on 668 band checks, the
prefix bijections, the seed-1 universal kill, and the gcd-23
witness — 19 exit-determining checks.

[[spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/evidence/main.py|main.py]]: Exit-determining driver: runs the checker, requires RESULT PASS,
zero failures, the 19-check floor, and every required named check.

[[spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/evidence/mutation_audit.py|mutation_audit.py]]: Scratch-copy mutation audit (ruling iv): a bridge-sign flip and a
broken zero-run carry must each exit nonzero at the named check.

[[spine_potential/L527_g1_tower_kill/leads/tape_continuant_bridge/evidence/mutation_output/_index|mutation_output/]]: ...

***

`main.py` (`python3 main.py`, about one minute, stdlib only) runs
`independent_bridge.py` and exits 0 exactly when all 19 named checks pass
with `RESULT PASS`, zero failures, and every required substring present.
`mutation_audit.py` (`python3 mutation_audit.py`) patches scratch copies
only — the committed checker is never modified — and exits 0 exactly when
both planted mutations die at their intended named checks. Output
directories default beside the drivers; both accept an explicit output
path as their first argument.
