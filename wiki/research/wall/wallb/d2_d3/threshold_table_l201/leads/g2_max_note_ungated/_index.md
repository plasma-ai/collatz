---
name: research/wall/wallb/d2_d3/threshold_table_l201/leads/g2_max_note_ungated
desc: |
  Lead: the corrected G2 endpoint note (largest grid member
  2^247 + 2^186 - 1) is asserted in prose but not checked by any
  evidence gate. A one-line max assertion in the G2 leg would make it
  checked rather than merely true; deliberately out of scope for the
  note-only correction because it changes evidence behavior on a
  claim card.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-27T12:21:19Z
updated: 2026-10-07T20:58:03Z
---

# research/wall/wallb/d2_d3/threshold_table_l201/leads/g2_max_note_ungated

[[research/wall/wallb/d2_d3/threshold_table_l201/leads/_index|..]]

***

**Where it points.** The prose sites of this claim's proof and evidence
module (and the card's roadmap) state the exact largest G2 grid member,
`2^247 + 2^186 - 1` (bit-length 248, below `2^248`). Nothing in
`evidence/main.py` checks that value: the G2 gate verifies word, ladder,
endpoint identity, and read-vector constancy per cell, but never the grid
maximum itself — an unchecked true claim where an unchecked false one used
to stand. The corpus law that committed outputs carry zero evidentiary
weight argues for a one-line assertion in the G2 leg, e.g.
`max over the grid of climb_member(t, w, q) == (1 << 247) + (1 << 186) - 1`
(full mode; the quick subgrid attains the same maximum, so the assertion can
run in both modes).

**Why it is not done here.** The note correction that introduced the
endpoint is bounded to note/description prose. Adding a gate changes
evidence behavior on the claim card (L201, tier 0), which is a
separate, explicitly scoped decision — tier custody stays honest by keeping the two changes apart.

**What it rests on.** The endpoint value is derived in the corrected prose
sites from the evidence module's own constructor over the full grid; see
[[theory/wall/wallb/d2_d3/L201_threshold_table/evidence/_index|evidence/]] (the
evidence contract this gate would extend).

**What would upgrade it.** A reviewed change to the claim card's
evidence: add the assertion to the G2 leg, re-run quick and full, and record
that the change is additive (a strictly stronger gate, no check weakened).
