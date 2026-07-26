---
name: spine_potential/L39_negative_cycle_shadows/evidence
desc: |
  Machine evidence for L39: exact cycle closure and profiles, S_gb
  silence at every phase, shadow forcing with exact geometric growth,
  depth-ledger sharpness, CRT realization mod 3, the arrival-at-1
  edge, checker rejection of a give-back certificate on a shadow
  class, and mutation falsifiability legs.
tags: []
sources: []
created: 2026-07-23T12:54:06Z
updated: 2026-07-23T12:54:06Z
---

# spine_potential/L39_negative_cycle_shadows/evidence

[[spine_potential/L39_negative_cycle_shadows/_index|..]]

[[spine_potential/L39_negative_cycle_shadows/evidence/main.py|main.py]]:
Standalone exact-arithmetic harness for all nine legs; `--quick` ~0.02 s, full
~0.1 s; exit 0 iff green.

***

Run `python main.py --quick` for the fast pass or `python main.py`
for the full pass (deeper growth legs and a wider arrival-at-1 scan).
The harness is standalone -- exact integer and rational arithmetic
only, deterministic, no imports beyond the standard library.
