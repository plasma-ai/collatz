---
name: audits
desc: |
  The audit ledger: one entry per iteration AUDIT verdict on the
  iteration's central product, with corrections and the audited-state
  fingerprint.
tags: []
sources: []
created: 2026-08-01T03:00:24Z
updated: 2026-08-01T03:00:24Z
---

# audits

## 148.1

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-08-01T03:00:24Z
- **Label:** 148.1
- **Central product:** the lot (a) adjudication in
  `.fractal/main.collatz.g2p.verify_g2p_pool9/report.md` — all six Lot 1
  sections filed, lot verdict `refuted-as-stated` with per-asserted-result
  verdict lines and the named sharp-vs-conservative source-scope ruling
  (conservative `139/140` selected; recomputation/restatement of L651's
  displayed constant ruled owed) — plus the preserved two-leg harness under
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/`.
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
  from artifacts or reproduced fresh in `tmp/audit/`, never from the record's
  self-assessment:
  - Contract check clause by clause: header block (vehicle/branch/pin/rooted
    paths) present; (a) restatement faithful to the frozen L651 `statement:`
    frontmatter and the lead's labelled instruments (spot-checked against
    `git show d89c1ec9:` bytes); (b) all 8 canonical modes + 8 named patterns
    + the 2 pointed-elsewhere disciplines each carry an explicit verdict;
    (c) three weakest steps re-derived; (d) strongest attack exhibited, not
    asserted; (e) dependency check against the live parent ledger; verdict
    words spelled in full, exactly one lot-level verdict for lot 1; lots 2–5
    present as PENDING skeleton; Independence and Harness index present.
  - Fresh re-runs (my own scratch, printed output judged):
    `harness/lot_a/independent_arithmetic.py` → all PASS lines, exit 0
    (q=139 first passing, q=138 fails; sharp enclosure
    [342461780.798, 342462713.248] < 343000000, which also brackets the
    author's closed-form 342462706.89 — two structurally disjoint routes
    agreeing; conservative q=140 recomputation admits the same 277/278
    majorant). `harness/lot_a/evidence_gate_attack.py` → PASS, exit 0:
    the PINNED `ledger_census.py` (fetched by `git show` inside the leg)
    exits 0 while printing `"all_probes_agree": false`.
  - The verdict's factual basis verified against frozen bytes: the lead page
    states the owed source check verbatim ("The custody-frozen source PDF is
    not on this worktree's reachable surface... the transfer needs a
    source-level re-read"; conservative `139/140` variant "immune"); L651
    `_proof.md` consumes the sharp census at step (2) and carries the
    source-scope disclosure as part of its own standing, mandating exactly
    the ruling the report files; the committed `ledger_census.log` itself
    contains `"all_probes_agree": false` at line 164; `reach_separation.py`
    line 49 loops `m in range(4, 22)` under a "converges" verdict;
    `ks_ledger_discharge.py` line 77 truncates moments at
    `range(29, 60_000)`.
  - Dependency tiers re-read live from
    `git show main.collatz.g2p:math/lemmas.md`: L10/L115/L325/L329 tier 1,
    L683 tier 2, no stale marks — matching the report's (e) section.
  - Report-killer hunt: the claimed attacks are exhibited (reproduced above);
    no decoration legs — the README names a real failing input per leg, the
    gate-attack leg goes red if the pinned driver were fail-loud, and the
    `278/279` sensitivity leg shows the enclosure check discriminates.
- **Notes (no correction executed):** the Independence section describes the
  empty inbox metadata listing as "[]" where the actual output was an empty
  CSV table — the substance (zero arrivals, zero UUIDs) is true and was
  re-confirmed at this seat. The Harness index's third entry
  (`tmp/execute/run_author_evidence.py`) sits under the git-ignored node
  `tmp/` and is therefore scratch-only by construction; both verdict-bearing
  independent legs are preserved under `harness/lot_a/`. The scratch
  `tmp/execute/RECORD.md` repeats the `all_deposit` overstatement corrected
  below (scratch, not a claim surface — left as is).

### Correction extension (label-level, this seat's pen)

- **Defect:** report.md's checklist item "Reproducibility notes are claims"
  stated the pinned `ledger_census.py` `all_deposit` flag is "initialized but
  never changed or reported". The pinned bytes contradict "never changed":
  line 73 initializes it and line 120 updates it (`all_deposit &=
  seed_ok["deposit"]`). What the evidence supports: the flag is updated but
  never printed, never folded into `all_probes_agree`, and never gates the
  exit code.
- **Correction:** the sentence in report.md is rewritten to state exactly
  that. The checklist item's verdict (violated) is unchanged — its primary
  witness (`all_probes_agree: false` printed with exit 0, red flag present
  in the committed log itself) is independently reproduced.

### Fingerprint (last, after all writes)

- **Token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-stream
  hash: the claim-bearing corpus surface outside the node tree and memory is
  untouched, as a sealed verifier's must be; the report and harness live
  under the node tree, outside this hash, their post-audit integrity the
  commissioner's to grade).
- **Exact command run:**

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
