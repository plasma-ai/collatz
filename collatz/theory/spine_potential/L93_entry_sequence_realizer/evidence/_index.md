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
updated: 2026-09-19T02:29:57Z
---

# theory/spine_potential/L93_entry_sequence_realizer/evidence

[[theory/spine_potential/L93_entry_sequence_realizer/_index|..]]

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py|main.py]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/_index|verify/]]: Independent verification records for L93: refutation_review_4b32b39b7/,
the refutation-charge review at 4b32b39b7 (verdict refuted-as-stated on
two side clauses; grade PASS, no tier), and
refutation_review_715492558/, the fresh review of the text repaired
after it (verdict as written refutation-failed, Finding 1 deferred to
the grader; grade FAIL on the verdict category only, the explicitness
side clause refuted-as-stated; no tier); each filing's repairs leave the
card author-recorded.

***

Run `python3 main.py` (or `--quick`); exit 0 = green. `main.py` differs from the
reviewed bytes at `715492558` by exactly one edit, the `715492558` grade's
condition 3 guard: `v2` raises `ValueError('v2(0) is undefined (the valuation is
infinite).')`, the words of `tools/core/dyadic.py`, on a zero argument in place
of looping forever; nothing else in the file changed, no check reaches a zero
argument, and both modes print what the frozen file printed and exit 0 with the
last line `L93 evidence: ALL CHECKS PASS`. The change is disclosed on the card's
Standing.
