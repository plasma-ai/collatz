---
name: theory/spine_potential/L93_entry_sequence_realizer/evidence
desc: |
  Machine evidence for L93: Lemma V class enumeration including
  cousin maps, transport and exact-divergence checks, periodic
  point grounding, four realizer demos with exact entry/exit
  depths plus a schedule-boundary edge case, and mutation
  falsifiability.
tags: []
sources: []
created: 2026-07-23T12:32:23Z
updated: 2026-09-19T05:15:30Z
---

# theory/spine_potential/L93_entry_sequence_realizer/evidence

[[theory/spine_potential/L93_entry_sequence_realizer/_index|..]]

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py|main.py]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/_index|verify/]]: Independent verification records for L93: refutation_review_4b32b39b7/
(verdict refuted-as-stated on two side clauses; grade PASS, no tier),
refutation_review_715492558/ on the text repaired after it (verdict as
written refutation-failed; grade FAIL on the verdict category only, the
explicitness side clause refuted-as-stated; no tier), and
refutation_review_149450573/ on the text repaired again
(refutation-failed; PASS, tier 1 asserted), the acceptance the card's
tier cites.

***

Run `python3 main.py` (or `--quick`); exit 0 = green. `main.py` at `149450573`
differs from the reviewed bytes at `715492558` by exactly one edit, the
`715492558` grade's condition 3 guard: `v2` raises
`ValueError('v2(0) is undefined (the valuation is infinite).')`, the words of
`tools/core/dyadic.py`, on a zero argument in place of looping forever; nothing
else in the file changed, no check reaches a zero argument, and both modes print
what the frozen file printed and exit 0 with the last line
`L93 evidence: ALL CHECKS PASS`. `main.py` now differs from the reviewed bytes
at `149450573` by exactly one edit, the `149450573` grade's condition 3
correction of the docstring's item 1, whose words "for the Syracuse map (3, 1)
and -- map-genericity -- the cousin maps (3, -1) and (5, 1) --" read "for the
Syracuse map (3, 1), and -- map-genericity -- six short words (three under
--quick) for each cousin map (3, -1) and (5, 1) --", matching what `leg_v1` runs
(the full battery on (3, 1); on each cousin map three short words under
`--quick`, six otherwise); the rest of the sentence is re-wrapped with words
unchanged, adding one docstring line, no code changed, and both modes again
print what the frozen file printed and exit 0 with that last line. Both changes
are disclosed on the card's Standing.
