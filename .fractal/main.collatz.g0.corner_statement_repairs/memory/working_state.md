---
name: working_state
desc: |
  Terminal state of the corner-row statement repairs (L575, L573, L574):
  all filed in place and hardened, evidence gating proven check-by-check,
  finish gate green after the licensed L588 display repair, mission
  graded PASS by the parent.
tags: []
sources: []
created: 2026-07-30T00:29:18Z
updated: 2026-07-30T00:29:18Z
---

# working_state

## Finish-gate holdover: one confirm-and-close swing remains

The finish was HELD at COMMIT by the hook-rewrite staleness rule, nothing
else: `fractal commit` (landed, `d9ecd50`) reflowed ONE line-break in
`wiki/approach_vetting.md`'s ruling-(iv) paragraph ("enumerate the check /
sites" -> "enumerate the check sites / from"; file mtime == commit
timestamp, so the rewrite was commit-time, after the audited-state
fingerprint), which by the finish gate's letter stales the review — no
finish over a stale review. Verified byte-identical otherwise: the
committed evidence code files match the staged patches exactly, L588's
committed blob matches the reviewed hash, and the reflow is word-identical
(whitespace only). The next swing is pure confirm-and-close: REVIEW
re-audits/fingerprints the settled committed text (expect NO-OP or
SURVIVED with token over an empty diff), COMMIT re-runs `test.sh`
(delete the regenerated `classes.tsv` before fingerprinting), radios,
and runs `fractal node finish`. All Completion Requirements are otherwise
met and committed; the completion radio (content) was sent at the held
COMMIT. No new build work is needed or licensed.

## Terminal state: mission complete, finish gate green

All three rows stand repaired in place under `math/g0_cycles/` — statements
restated per their REPAIR boxes, status `proved`, tier 0, refutation cards
byte-untouched, killing witnesses executed as run regression fixtures,
REPAIR boxes checked, the independent audit the open act on each Roadmap.
The parent graded the mission product PASS (radio `0300CDD1`: "L573/L574/
L575 repaired-in-place PASS (proved|0, earmarks returned — recorded)").

- **L575** `L575_corner_deviation_gap_fence` — cell translation fenced by
  v_2(n+1) < A (honest equivalence: 2^A ∤ (n+1); n+1 < 2^A sufficient
  only); corner discharge n+1 < 2^74 < 2^A explicit; design fence carries
  the exact inequality; "candidate word" defined inline at its first
  statement use in (ii) (the min-rotation word of a hypothetical corner
  cycle whose minimum lies in the stated window) — the standing
  audit-first-question retired. Evidence 27 checks (15 gap-bound + 12
  independent-cap), all content-falsifiable; check `4b`'s condition binds
  the exact tail-guard inequality (least r = 145; the old literal
  `145 > 114` was a non-failing check, repaired) with the corrected band
  print `[115,144] = 10129500 words`; witness (1,3,7) fenced out and
  printed.
- **L573** `L573_m92_sparse_comb_conductor_sieve` — interval sentence
  scoped to exceptional progressions (r >= 154); candidate relevance
  consumes L575's repaired fence; evidence 31 checks including the new
  read-back digest gate on the generated classes.tsv (pinned sha256
  `ef716079…af3cef`, 337651 lines, exact header — the missing-gate defect
  repaired); witness (2,2,16) checked nonexceptional + escaping + still
  nonintegral. Conductor mechanism re-derived fresh on independent stacks
  (run-concatenation algebra; p prime, p-1 = 2^3*53*40609, z = 2/3 exact
  order p-1; small-cell letter-by-letter anchor; all 13506 D_h nonzero;
  15 solved hit classes match the pinned table, first representative
  >= 154).
- **L574** `L574_corner_unit_interval_certificate` — Corollary G2 over the
  outer box t <= 28, t' <= 400 with liveness a tested predicate
  (9654/741/0; (28,400) nonlive-tested regressed); exact (G2) threshold
  s_2 >= 139 distinguished from the sufficient staircase P_2 = 150;
  census leg fails on mismatch (mutation-proven). Evidence 34 check sites
  (24 Theorem-G + 10 depth-2; the depth-2 sites print twice, so PASS rows
  read 44) — untouched by the gating repairs (all sites already gated).

**Evidence-gating standing:** every check site across the three legs is
exit-determining in the content sense — proven by mutation audit in
scratch copies (92/92 post-repair; the two defects found and repaired are
the `4b` literal and the missing digest gate). Promoted as minting ruling
(iv) in `wiki/approach_vetting.md`.

## Finish blocker RESOLVED

`L588_corner_window_word_faithfulness/_index.md:194` repaired under the
parent's explicit one-line license (radio `DD246AC5`): pure insertion of
` (truncated)` after the closing `\)` — the in-grammar explicit-truncation
marker; math bytes untouched; no other L588 byte touched. Verified against
the gate's own `scan_text` and by `tools display-gate` (offending: 0,
exit 0, fleet-wide). The parent also fixed the site upstream (commit
525fb7c4, `\ldots` -> `...`); reconciliation of the two forms at merge is
the parent's ground per its license grant (both are single-line,
same-site; the licensed form is on this branch).

Gate battery (`scripts/test.sh`): green whole — ledger regenerated +
`--check`, reflint, all three wiki roots update+lint, display-gate
offending: 0, all touched evidence legs pass full (102 PASS rows across
L573/L574/L575).

## Dispositions of record

- Claim-law reading (in-place restatements: same id, status moved,
  refutation cards kept) — confirmed by the parent's grade. Earmarks
  L589/L590 returned unspent; the front's L618–L642 grant covers future
  needs (not this node's).
- The four out-of-license stamp sites (L526 window_minimum_sweep lead +
  three L576 area_r_staircase_cover lead files) — parent's ground,
  escalation `3F4C2F80` on record.
- Not staged, by decision: depth2.py's `L574_undecided` FAIL-detail
  under-report (cosmetic; exit + named assertion correct); L573's
  `standing_excluded_percent` ungated float print (exact fraction prints
  beside it; outside the display gate's `=` rule).
- The independent audit of each restated whole — the verify channel via
  the parent's pool; named as the open act on each Roadmap.

## Regression fixtures (standing inventory)

- L575: (K, A, n) = (1, 3, 7) — on the excluded seam v_2(n+1) = A.
- L573: (h, t, r) = (2, 2, 16) — nonexceptional, escapes the exceptional
  enclosure, killed by the conductor.
- L574: (28, 400) nonlive-tested; census 9654/741/0 derived by RUN.
