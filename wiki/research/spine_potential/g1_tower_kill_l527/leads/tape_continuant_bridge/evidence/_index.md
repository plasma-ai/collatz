---
name: research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/evidence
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
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/evidence/independent_bridge.py|independent_bridge.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/evidence/mutation_audit.py|mutation_audit.py]]: ...

***

`main.py` (`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/tape_continuant_bridge/evidence/main.py`, about one minute, stdlib only) runs
`independent_bridge.py` and exits 0 exactly when all 19 named checks pass
with `RESULT PASS`, zero failures, and every required substring present.
`mutation_audit.py` (`python3 mutation_audit.py`) patches scratch copies
only — the committed checker is never modified — and exits 0 exactly when
both planted mutations die at their intended named checks. Output
directories default beside the drivers; both accept an explicit output
path as their first argument.
