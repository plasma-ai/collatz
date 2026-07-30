---
name: wall/wallb/d2_d3/L646_spine_window_family/evidence
desc: |
  Machine evidence for L646, two legs: the spine inventory (S1-S4
  structure for t <= 120, the complete event-state box with the
  window law asserted on every one of 1394 events, in-window census
  = the family exactly, twin scoping) and the family firing lemma's
  member-by-member structural asserts for all 100 members t <= 400.
  Standard library only; exit 0 = green.
tags: []
sources: []
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:48:33Z
---

# wall/wallb/d2_d3/L646_spine_window_family/evidence

[[wall/wallb/d2_d3/L646_spine_window_family/_index|..]]

[[wall/wallb/d2_d3/L646_spine_window_family/evidence/family_firing.py|family_firing.py]]:
The closed firing lemma (prefix, closed form, contraction, firing,
base word) asserted per family member, t <= 400; all-assert.

[[wall/wallb/d2_d3/L646_spine_window_family/evidence/main.py|main.py]]:
Aggregating entry point: runs both legs, fails if either fails.

[[wall/wallb/d2_d3/L646_spine_window_family/evidence/out/_index|out/]]: Machine-written sweep output (spine_inventory.json), regenerated
on every run of evidence/main.py. Committed for inspection only;
carries zero evidentiary weight -- verify by re-running.

[[wall/wallb/d2_d3/L646_spine_window_family/evidence/spine_inventory.py|spine_inventory.py]]:
Spine structure, the complete event-state box with window law and
in-window census, events of record, twin scoping; all-assert.

***

Run from the repo root:

```sh
python3 math/wall/wallb/d2_d3/L646_spine_window_family/evidence/main.py
```

Two legs, run in order by `main.py`; any assertion failure exits
nonzero; runtime ~45 s.
