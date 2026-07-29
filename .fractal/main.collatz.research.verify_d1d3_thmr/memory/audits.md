---
name: audits
desc: |
  The attached audit seat's verdict ledger: one entry per iteration, verdict
  first, corrections and the audited-state fingerprint appended after.
tags: []
sources: []
created: 2026-07-29T19:26:36Z
updated: 2026-07-29T19:26:36Z
---

# audits

## Fable 5 — Wed Jul 29 19:23:39 UTC 2026 — 16.1

Central product: the verify-steward report
`.fractal/main.collatz.research.verify_d1d3_thmr/memory/report.md` (two-lot
docket, ten per-claim candidate verdicts) with its preserved harness under
`memory/harness/`.

**Verdict: REFUTED.** The report misapplies the canonical verdict words on six
of ten claims. `wiki/nodes/verify.md` (checklist item "Verdict words spelled
in full") defines refutation-failed = the claim survived attack and
refuted-as-stated = the pinned statement fell. The report's own bodies concede
the pinned statements of 1a, 1b, 1c, 1d, 1e, and 2c survived every attack
(each verdict line reads "…survives; frozen exact-check assertion is
unreproducible" or "the theorem is correct, but…"), yet all six carry
`refuted-as-stated`. The two underlying findings are REAL and stay filed —
(i) lot 1: the pinned draft's promised exact executable checks live at author
`tmp/` paths that contain zero committed files at the pin (confirmed
independently by `git ls-tree`), so the staged verification state carries zero
evidentiary weight and cannot be rerun; (ii) 2c: the frozen evidence's N9
resolvent paragraph is a pure print block — a `lambda/(lambda-1)` →
`lambda/(lambda+1)` mutation still prints `ALL EXACT ASSERTIONS PASSED`
(rerun fresh this audit) — a genuine no-failing-input decoration finding. But
neither finding falsifies the docket's exact claim statements, which the
commissioning seed fixed as the sole refutation targets ("the six claims
above are"); the lot 1 artifact itself labels those paths "node scratch,
survives until regenerated" and its rung "CANDIDATE PROOF AWAITING ADVERSARIAL
AUDIT", so no committed-evidence assertion existed to fall, and no rerun
mismatch was exhibited. Evidence-surface findings are demotion/promotion-block
material for the commissioning chain, not statement falsifications. The
supportable labels are: 1a–1e `refutation-failed` (findings filed under (b)),
2c `refutation-failed` (decoration finding filed under (b)), 1f
`refuted-as-stated` (the sgn(c) counterexample is genuine — verified this
audit against the pinned walling prose and the door page's own
mirror-outcome/bar-clause-(2) definitions), 2a/2b/2d `refutation-failed`
(unchanged).

Evidence re-run fresh this audit (in `tmp/audit/`, printed output read):
`frozen_surface_audit.py` reproduced both findings and passed;
`check_report_contract.py` printed ten per-claim PASSes plus the skeleton
PASS; the top-level harness `memory/harness/main.py` printed
`ALL INDEPENDENT LOTS PASSED` with the exact pinned values (five cycles per
sign, 316/243, 5344744/4782969, indicator death at level 11, oscillatory
crossings on both sides of 2 with stated margins). The report's attacks are
exhibited, its legs are mutation-sensitive, its skeleton and (a)–(e) parts are
contract-complete, and the independence section matches command output
(including the pre-adjudication-term merge-base reading). The sole defect is
the six overstated verdict labels and the phrase "false as a reproducibility
claim" where the evidence shows absence-from-pin, not falsity.

**Correction extension.** Corrected in the tracked report per the audit-seat
label pen: the 1a, 1b, 1c, 1d, 1e, and 2c claim-verdict lines, both lot
verdict tables, the `## Verdict summary` list and its counts, and the opening
outcome paragraph now carry `refutation-failed`, with both evidence-surface
findings retained verbatim and re-pointed as promotion-blocking findings for
the commissioning chain; 1f's `refuted-as-stated` and 2a/2b/2d's
`refutation-failed` are unchanged; 1f's (e) paragraph now rests solely on the
sign-bit counterexample instead of the retracted lot-1 batch blockage; the
"false as a reproducibility claim" phrasing was corrected to
unreproducible-from-pin phrasing. No finding was deleted, no proof text was
touched, and the harness was not modified. The scratch structural checker's
two hardcoded verdict totals (`tmp/execute/check_report_contract.py`) were
updated 3→9 and 7→1 to mirror the corrected report; it re-passed, and the
memory wiki update + lint re-ran clean.

Audited-state fingerprint (run after ALL writes, corrections included):
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, correct
because the tracked project diff and untracked project files outside the
memory wiki and node tree are empty (this node never writes the corpus
surface). Exact command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_d1d3_thmr/.fractal/main.collatz.research.verify_d1d3_thmr
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_d1d3_thmr/.fractal/main.collatz.research.verify_d1d3_thmr/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_d1d3_thmr/.fractal/main.collatz.research.verify_d1d3_thmr/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
