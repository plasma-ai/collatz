---
name: audits
desc: The attached-seat audit ledger — one verdict entry per iteration on the detached seat's central product.
tags: [audit]
sources: []
created: 2026-07-31T07:29:54Z
updated: 2026-07-31T07:29:54Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-31T07:29:54Z — 91.1

**Central product:** the lot-1 verdict in `report/report.md` — the
unconditional corner m-floor lead adjudicated **refuted-as-stated** (survivor
scope: the repaired m ≥ 92 computation and the saturation numbers), with the
preserved harness `harness/lot1_corner_m_floor/` and five planted controls.

**Verdict: SURVIVED** — not refuted by this pass.

Reason, from artifacts re-derived and re-run fresh (auditor scratch
`tmp/audit/`, capture `tmp/audit/harness_rerun.log`):

- **Contract check, clause by clause:** header block (vehicle, branch, pin,
  rooted paths) present; independence section carries the subscription check
  (zero rows), inbox arrivals (none), the four isolation facts from command
  output, and both seed discrepancies (PREPARE pin `f5846e4a` vs mission
  `5204a79c`; EXECUTE charge naming `verify_corner_pool4`); lot 1 (a)–(e)
  complete — restatement, all 8 canonical modes + all 8 named patterns
  item-by-item with not-applicable filed as verdicts, three weakest steps
  re-derived, strongest attack exhibited with exact witnesses and rerun
  command, dependency check dual-read against the live ledger; verdict words
  spelled in full; lots 2–6 PENDING stubs. Nothing missing → not void.
- **Witness verified against frozen bytes** (fresh `git archive` extraction,
  auditor's own): the false inequality `\log_2(1 + 2^{-73}) < 2^{-73}` is on
  the pinned page verbatim (lot `_index.md` line 106–107; true direction is
  `>` since ln(1+u) > u/(1+u) > u·ln 2 — re-derived by the auditor); the
  displayed climb cap `cap(w,n) = wG_n − (G_n−n)/(δ−1)` is slack-free while
  the recurrence it iterates carries `+2^{-73}` (auditor re-derived the n=2
  gap = ε exactly); the quoted "m = 91 excluded even at the bare floor" is
  verbatim at author `evidence/main.py:219`; the author engine's
  `EPS = Decimal(2)**-70` (line 41) confirms the display/execution mismatch.
- **Load-bearing evidence re-run fresh:** the preserved rerun command
  (`bash harness/lot1_corner_m_floor/run.sh`) printed AUTHOR_REPRO PASS, all
  four verifier legs PASS, all five `CONTROL_FLIP … observed` rows with the
  failing outputs visible (mutated t₀ literal, mutated floor expectation,
  reversed allocation verdict, forced slack direction, planted `XSTAR`), the
  exact block witness, `VERDICT_SURFACE refuted-as-stated`, and
  `LOT1_RESULT PASS (verdict witness reproduced: refuted-as-stated)`.
- **Report-killer hunt:** the claimed attack is exhibited, not asserted — page
  quote + exact arithmetic + in-regime block witness, all reproduced. No
  tautological leg: every leg's failing input was demonstrated in this fresh
  run. The auditor hand-checked the ν-split control count (2,898 matches the
  grid Σ 3^ν·2^{m−ν}, m ≤ 6) and the (e) reruns (L2 tier 2, L3 tier 1, no
  `standing: stale` live).
- **No tracked-text correction needed:** the corpus surface is untouched
  (`git status`: only the node's own `.fractal/` tree); the verdict refutes
  nothing that tracked files assert.

**Calibration notes for the next PLAN (not defects in this verdict):**

1. `slack_attack.py` verifies the witness's mathematics exactly but never
   reads the extracted page bytes (`--root` unused for reads) — after a page
   repair the leg would still print the refutation surface. A page-coupled
   sentence check would make post-repair reruns flip. The verdict itself is
   unaffected: the page coupling is exhibited in the report and was verified
   by the auditor from a fresh extraction.
2. The containment discrepancy (the deployed EXECUTE charge names the old
   `verify_corner_pool4` seed) is recorded in the report; COMMIT's outbox
   line should carry it to the commissioning parent alongside the lot-1
   verdict.

**Fingerprint (recorded after all writes):** token
`e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-blob hash: the
claim-bearing corpus surface has no tracked diff and no untracked files
outside the excluded node tree and memory). Exact command run, with
`NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8`
exported:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool8/.fractal/main.collatz.g0.verify_pool8/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
