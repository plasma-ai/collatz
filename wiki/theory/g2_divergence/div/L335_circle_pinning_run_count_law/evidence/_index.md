---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence
desc: |
  Machine evidence for L335: exact-rational circle-lemma sweeps, an
  itinerary census by forward cylinder refinement over the whole
  sharpness range, the subadditive law against exhaustive block dwell
  censuses and the four reference orbits, the law-comparison grid
  (seven small exceptions exact), and exact certificates for every
  suppression and hover-kill display. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T00:17:02Z
updated: 2026-11-11T03:04:35Z
---

# theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|..]]

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/_index|verify/]]: Independent verification records for L335: refutation_review_4/, the
graded review of the statement as frozen at 2026-11-11T00:28:46Z
(verdict refutation-failed; grade PASS, the tier-1 acceptance the card
cites; clause (g) not covered; an earlier VOID grade kept beside it);
refutation_review_3/, the graded review of the statement as frozen on
2026-10-07 (grade PASS, tier 1 for that text); refutation_review_2/, the
graded review of the text before 2026-10-07 (grade PASS, tier 1 for that
text); refutation_review/, the review before the (f) repair
(refuted-as-stated; no tier); and main.py, an earlier harness kept as a
leg without a report.

***

Run `uv run --no-sync python wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py --quick`
(or without `--quick` for the full run) from the repository root; both modes
cover every check. Check 2 counts the realized itineraries by forward
cylinder refinement, as leg A of `verify/refutation_review_3/` does, and full
mode recomputes the claim's whole sharpness range; that check is where
`main.py` differs from the program reviewed on 2026-10-07 (that grade's
condition 6, F3 and F4). The program reviewed as frozen at
2026-11-11T00:28:46Z, in the review under `verify/refutation_review_4/` on
which the card's tier rests, is the current `main.py`, byte for byte.
