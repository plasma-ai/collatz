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
updated: 2026-11-11T03:04:35Z
---

# theory/spine_potential/L93_entry_sequence_realizer/evidence

[[theory/spine_potential/L93_entry_sequence_realizer/_index|..]]

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py|main.py]]: ...

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/_index|verify/]]: Independent verification records for L93: refutation_review/
(verdict refuted-as-stated on two side clauses; grade PASS, no tier),
refutation_review_2/ on the text repaired after it (verdict as
written refutation-failed; grade FAIL on the verdict category only, the
explicitness side clause refuted-as-stated; no tier),
refutation_review_3/ on the text repaired again
(refutation-failed; PASS, tier 1 asserted for that text), and
refutation_review_4/ on the statement repaired after it
(refutation-failed; PASS, tier 1 accepted under conditions C1 to C3),
the acceptance the card's tier cites.

***

Run `uv run --no-sync python wiki/theory/spine_potential/L93_entry_sequence_realizer/evidence/main.py`
(or with `--quick`) from the repository root; exit 0 = green. `main.py` as of
2026-09-19 differs from the reviewed bytes as of 2026-09-18 by exactly one edit,
the `refutation_review_2/` grade's condition 3 guard: `v2` raises
`ValueError('v2(0) is undefined (the valuation is infinite).')`, the words of
`tools/core/dyadic.py`, on a zero argument in place of looping forever; nothing
else in the file changed, no check reaches a zero argument, and both modes print
what the frozen file printed and exit 0 with the last line
`L93 evidence: ALL CHECKS PASS`. `main.py` differs from the reviewed bytes as
of 2026-09-19 in two ways: the `refutation_review_3/` grade's condition 3
correction of the docstring's item 1, whose words "for the Syracuse map (3, 1)
and -- map-genericity -- the cousin maps (3, -1) and (5, 1) --" read "for the
Syracuse map (3, 1), and -- map-genericity -- six short words (three under
--quick) for each cousin map (3, -1) and (5, 1) --", matching what `leg_v1` runs
(the full battery on (3, 1); on each cousin map three short words under
`--quick`, six otherwise), the rest of that sentence re-wrapped with words
unchanged; and its checks, each recorded through the shared `Checker` of
`tools` instead of a bare `assert`, with every condition unchanged, `--quick`
parsed by `evidence_parser`, the per-leg PASS lines and the closing banner
replaced by the checker's transcript and summary line, and the docstring naming
the package, this command and the runtime. Both modes exit 0. These changes
precede the text the `verify/refutation_review_4/` review examined as of
2026-11-11T00:49:26Z, which is the current `main.py` byte for byte.

`assets/frozen_subject/` and `assets/frozen_subject_2/` retain `main.py` as it
stood on 2026-09-18 and on 2026-09-19, each at its repository path inside the
folder: the bases of the planted controls under
`verify/refutation_review_2/mutants/` and `verify/refutation_review_3/mutants/`,
whose reconstruction lines copy them, and the texts that
`verify/refutation_review/plants.py` and
`verify/refutation_review_3/planted_controls.py` mutate.
`assets/frozen_subject_3/` preserves the subject of
`verify/refutation_review_4/` as frozen at 2026-11-11T00:49:26Z: each file of
that review's extraction at its repository path with `.txt` appended, which
keeps the wiki, the evidence runner and the formatters off the frozen bytes,
and a `MANIFEST.tsv` giving each file's repository path, source size, cut and
extracted size.
