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

## 148.2

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-08-01T03:32:29Z
- **Label:** 148.2
- **Central product:** the lot (b) adjudication in
  `.fractal/main.collatz.g2p.verify_g2p_pool9/report.md` — all six Lot 2
  sections filed, lot verdict `refuted-as-stated` with per-asserted-result
  verdict lines over T0–T9, T8'(i)–(iv), the sign consequence, and all three
  evidence gates — plus the preserved structurally disjoint leg
  (`beta_one_counterexample.py` with its README) under
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_b/`.
- **Verdict: SURVIVED** — not refuted by this pass. Grounds, each re-derived
  from artifacts or reproduced fresh, never from the record's self-assessment:
  - Contract check clause by clause: header intact; (a) restatement faithful
    to the frozen `statement:` frontmatter (read whole from
    `git show d89c1ec9:` bytes into `tmp/audit/`); (b) 8 canonical modes + 8
    named patterns + 2 neighbouring disciplines each carry an explicit
    verdict; (c) three weakest steps re-derived and verified against the
    frozen proof's own lines (the `benign` wave-off at proof line 42; T4's
    parity from "`B_j` is divisible by 3" at lines 85–88, false at
    `B = 3/2`); (d) strongest attack exhibited, not asserted; (e) evaluated
    against the live parent ledger per the canon's tier-≥1 rule; exactly one
    lot-2 verdict word, spelled in full; lots 3–5 remain PENDING skeleton.
  - Fresh re-runs (my own scratch, printed output judged): the normal leg
    printed `counterexample-confirmed` with the exact witness
    (`x=(1,1,1,1)`, `y=(4,5,13,17)`, `a=(1,1,1)`, `b=(1,2,1)`, event epoch 2,
    `m=-1/2`, `eta=5/8`, `zeta=7/9`, `eta_3=1/16`) and exited 0; the red
    tooth `--tamper-y2 11` printed the exact discrepancy (`y_2=13`) and
    exited 1.
  - The counterexample re-derived by hand at this seat, independently of both
    the author drivers and the verifier leg: h=1 is a legal odd unit head
    under the frozen conventions (steering `1<<1 = 2 mod 9`); the least-legal
    gaps, T2 (`2^3·(1/8) = 1`), T3 (`-5/8 < -1/2 <= 0`), `zeta_2 = 1/3+4/9 =
    7/9`, GT at the event row (`(5/4 - 2 + 15/16)/3 = 1/16`), deep/shallow
    margins (base `m=-1/2<=0` deep, companion `13-12=1` shallow, `sigma_2=-1`,
    `y_3=17` deep), and T8'(ii) healing (`3 < 3/2` false; row 3 matched) all
    check exactly.
  - Strawman hunt against the frozen bytes: the statement quantifies over
    "a legal odd head, a unit mod 3" with NO `beta` fence; T4 asserts "Every
    margin event satisfies `|eta_j| >= 1`" plus the proved positive-arm strict
    form; T8(a) says "both unconditionally"; T8'(iii) says `zeta_j < 2`
    "force[s] `|m_j| = 1`"; the SIGN CONSEQUENCE's hypotheses hold at the
    witness (`e_1=2, e_2=3`) while `eta_J > 1` fails. Every refuted clause is
    attacked at its actual pinned strength.
  - Harness quality: the leg derives the trace from the conventions (no
    hard-coded conclusions — every value is `require`d against the exact
    derivation), asserts the refutations (it goes red if T4 held), and
    re-verifies the same-row survivors (GT/ledger/drop-deep identity, T2, T3,
    T7, T8'(ii)), isolating the defect to the `beta=1` threshold/parity step.
    Structural disjointness holds: single closed-form boundary trace with
    `Fraction` cuts versus the authors' integer-margin forward sweeps from
    bit length 3.
  - Dependency check re-verified live at this seat: citation set in the
    frozen page/proof is exactly {L34, L247, L260, L261, L321, L328, L644,
    L646} (grep over the frozen bytes); live tiers L34=1, L247=0, L260=2,
    L261=2, L321=1, L328=1, L644=0, L646=0 — matching the report; canon
    clause (e) reads "a tier-0 load-bearing citation fails the claim's audit
    outright", so the L644(I) finding in T8'(iv) is per canon, and the L247
    terminology exemption is the canon's own carve-out.
  - Author-gate rerun artifacts verified: `tmp/execute/author_runs/` stdout
    files carry 5459/243, 391727, 535150, 963-mismatch counts; recorded
    return codes `main=0 event_law=0 mutation=1 event_pair=0`.
  - Memory pages (docket, state) checked against the diff: accurate, no
    overstatement; RECORD.md stamped 148.2.
- **Notes (no correction executed):** the Independence section again writes
  the empty metadata listings as "[]" where this seat's CLI listing prints an
  empty CSV table (EXECUTE's JSON-form reads plausibly printed `[]`); the
  substance — zero arrivals, zero UUIDs, empty subscription table — was
  re-confirmed at this seat. The Harness index's author-rerun entries live
  under git-ignored `tmp/` and are scratch by construction (as at 148.1);
  both verdict-bearing legs are preserved under `harness/`. The report
  self-flags the T9 "one epoch per mismatch row" phrasing as imprecise but
  unconsumed; concurred.

### Fingerprint (last, after all writes)

- **Token:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-stream
  hash again: the claim-bearing corpus surface outside the node tree and
  memory is untouched — the sealed verifier wrote only its own report,
  harness, memory, and plan, all under the node tree and excluded from
  this hash; their post-audit integrity is the commissioner's to grade).
- **Exact command run:**

  ```bash
  export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9" && cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool9/.fractal/main.collatz.g2p.verify_g2p_pool9/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
