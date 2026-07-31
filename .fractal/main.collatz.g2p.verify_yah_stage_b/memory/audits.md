---
name: audits
desc: Per-iteration AUDIT verdicts on the central product (append-only ledger).
tags: []
sources: []
created: 2026-07-31T16:11:26Z
updated: 2026-07-31T16:11:26Z
---

# audits

## 112.1

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-31T16:51:51Z (`date -u`)
- **Label:** 112.1
- **Central product:** `REPORT.md` Lot 1 (encoding_lemma) filing — verdict
  `refuted-as-stated` — plus the keeper harness (`harness/author_rerun.py`,
  `harness/independent_lot1.py`, `harness/README.md`, recorded results).
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason, from fresh audit re-runs in `tmp/audit/` (printed output, never
  recorded greens):**
  1. Contract check clause by clause against `wiki/nodes/verify.md`: header
     block, Independence (four isolation facts + subscription forensics +
     empty inbox UUID log), (a) restatement in own words with quantifiers
     and fences, (b) all 16 checklist modes dispositioned (n/a filed as
     verdicts) + the two pointed-elsewhere disciplines addressed, (c) three
     weakest steps re-derived, (d) strongest attack exhibited with counts
     and an explicit disjointness argument, (e) against the live parent
     ledger, verdict word spelled in full, exactly one for lot 1; lots 2–3
     PENDING with no verdict, sanctioned by the 112.1 plan. No missing part.
  2. The three verdict-bearing exhibits reproduce from my own pin reads and
     runs: (i) `git ls-tree` at `a03277ad` = 36 files with NO
     `generated_rules.json`/`typed_rules.json`, while the frozen
     `ENCODING_LEMMA_AUDIT.md` cites both (lines 20, 68–69); (ii) frozen
     `source_sha256.txt` names
     `.fractal/main.collatz.g2p.scout/tmp/experiment/p3_yah_stage_b/rewriting-collatz.pdf`
     — absent at the pin and absent from the read-only main tree (checked);
     (iii) `run_fresh_stage_a.py --timeout-seconds 60` from a FRESH
     `git archive` extraction exits 2 with the duplicated
     `math/g2_divergence/math/g2_divergence/` producer path — structural
     (`here.parents[4]` resolves to the area dir, not the repo root, at the
     committed depth), so the committed wrapper fails at any location.
  3. Keeper harness reran fresh at its stated command (output redirected to
     `tmp/audit/lot1_independent_audit_rerun.json`): exit 0 in ~2.6 min;
     every headline number matches the report exactly (13,088 exhaustive /
     5,176 adversarial / 2,320 wrong-carry / 8,192 counter / 2,952 edge
     checks; 223/91 rule counts; 93-token alphabet; 9 RHS/LHS overlaps).
  4. Decoration hunt: the three mutation teeth are non-tautological and
     exit-determining — each mutated deep copy must be rejected by the same
     predicates the positive legs use, and `hard_checks` returns 2 if any
     tooth fails to fire (read from `independent_lot1.py:339-449`).
  5. Author-driver runner reran fresh into `tmp/audit/author_rerun/`: ten
     committed drivers launched, nine exit 0 with all semantic JSON
     comparisons true (elapsed-time ignored), `run_fresh_stage_a` exit 2 —
     matching the report's nine-green claim.
  6. (e) spot-check against `git show main.collatz.g2p:math/lemmas.md` at
     audit time: L34 tier 1, L260/L261 tier 2, L568 tier 0 — as the report
     states; none consumed as a load-bearing premise.

- **Observations (no correction required, report untouched):** (α) the
  machine-local scout path in `source_sha256.txt` is additionally a banned
  move under the no-other-worlds convention (repo AGENTS convention 8 /
  standing order 04) — the report files it as a reproducibility-claim
  failure; the commissioner may cite the banned-move category on the same
  exhibit. (β) invoking the wrapper with no arguments also exits 2 (argparse
  usage error) — the reported defect is the path bug, reproduced under the
  proper invocation `--timeout-seconds 60`; the two exit-2s must not be
  conflated. (γ) tracked project surface is untouched (`git diff HEAD`
  empty; all work under the node tree) — no REFUTED label existed to
  correct.
- **Fingerprint (recorded after all writes):** token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, correct
  by construction: the tracked project diff is empty and every untracked
  path lies under the excluded node tree, so the corpus surface is
  untouched. Exact command run:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_yah_stage_b/.fractal/main.collatz.g2p.verify_yah_stage_b; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_yah_stage_b/.fractal/main.collatz.g2p.verify_yah_stage_b/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_yah_stage_b/.fractal/main.collatz.g2p.verify_yah_stage_b/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
