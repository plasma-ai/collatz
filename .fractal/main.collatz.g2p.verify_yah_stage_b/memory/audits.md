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

## 112.2

- **Model stamp:** Fable 5 (`claude-fable-5`), attached AUDIT seat.
- **Timestamp:** 2026-07-31T17:26:30Z (`date -u` at entry)
- **Label:** 112.2
- **Central product:** `REPORT.md` Lot 2 (quota_gap_certificate) and Lot 3
  (door_bridge) filings — both verdicts `refutation-failed` — plus the keeper
  harness `harness/independent_lots23.py`, the fresh author rerun under
  `harness/results/lots23_author/`, the updated Independence and Harness index
  sections, `memory/state.md`, and the priority-6 parent summary (UUID
  `0265FE08`, lot 1 named first).
- **Verdict: REFUTED** — one count in the report's tracked text is
  contradicted by the fresh rerun; everything verdict-bearing reproduced.
  Precisely: `REPORT.md` Lot 2 weakest-steps item 2 said the independent leg
  obtained "the same 1,632-digit positive difference as the pin". The
  difference `2^5419 - 3^3419` has exactly **1,630** decimal digits — read
  from my own fresh rerun's decimal string length, from a native big-int
  computation `len(str(2**5419 - 3**3419))`, and consistent with the keeper's
  own JSON, which records 1,632 only as the decimal length of EACH POWER
  (`lhs_decimal_digits`/`rhs_decimal_digits`), never of the difference. The
  lot verdicts themselves are NOT overturned: this is a label/count defect in
  supporting prose, corrected below per the label-correction rule.
- **Everything else audited, from fresh re-runs in `tmp/audit/` (printed
  output, never recorded greens):**
  1. Contract check clause by clause against `wiki/nodes/verify.md` for both
     new lots: all six mandated headings each; (a) restatements faithful to
     the frozen bytes (I read `DOOR_BRIDGE_SCOPE.md`, the formulation, and
     the route section at the pin myself); (b) all 16 checklist modes
     dispositioned per lot plus the two pointed-elsewhere disciplines; (c)
     weakest steps re-derived (I re-derived the lot 2 equivalence chain
     independently: mu-1 > 0, so 2000(2-mu) > 1419(mu-1) iff 5419 > 3419 mu
     iff 3^3419 < 2^5419; and mu < 5419/3419 likewise); (d) strongest attack
     exhibited with counts; (e) dual-reading filed for both lots against the
     live parent ledger; verdict words in full, exactly one per lot
     (`refutation-failed` x2 new, `refuted-as-stated` x1 unchanged lot 1).
  2. Keeper rerun fresh at its stated command with output redirected to
     `tmp/audit/lots23_audit_rerun.json`: exit 0; output byte-identical to
     the recorded `harness/results/lots23_independent.json`; the difference
     string equals the native big-int value and the PINNED
     `bridge_arithmetic_verdict.json` difference; SHA-256 matches; 524,286
     words / 8,912,898 prefixes / shift bound exactly 2,000; all nine scope
     predicates true; all four scope mutations rejected.
  3. Harness code read line by line (`independent_lots23.py`, 289 lines):
     genuinely disjoint primitive (schoolbook base-10^4 limb multiplication;
     no `pow`, shift, float, or log in any decision); all teeth are
     exit-determining (`relation != -1` raises; both adjacent-exponent
     mutations must flip; the preload tooth must fire; the shift maximum
     must equal 2,000 exactly); lot 3 surfaces read via `git show` at the
     pin, never a working tree.
  4. Structural gap probed, not fatal: the scope predicates test PRESENCE of
     the fence sentences, not ABSENCE of converse language — so I swept the
     frozen scope + formulation docs myself for inversion language
     (`necessary`/`iff`/`conversely`/`both directions`): none present; the
     formulation says "one-way implication ... the only direction a
     termination certificate needs".
  5. Author battery rerun fresh into `tmp/audit/author_rerun/`: runner exit
     0, nine drivers return 0 with `all_semantic_comparisons_match: true`,
     `bridge_arithmetic_check` returncode 0, `run_fresh_stage_a` returncode
     2 — the already-filed lot 1 defect, correctly not reopened.
  6. Consuming-site coverage: my own sweep of all 36 frozen files for
     `3419|5419|1419/2000` found exactly seven files — the route page, stage
     index, formulation, scope note, encoding audit, driver, and verdict —
     precisely the seven surfaces the report's strongest-attack section
     names. No missed consuming site.
  7. Fences held: lot 1 section range byte-identical to HEAD (SHA-256
     `bb717b13...` both sides); no tracked project surface touched; radio
     summary present at priority 6 with lot 1 first (`fractal radio sent`,
     message 1884, this iteration); Independence section carries the 112.2
     isolation pass; subscription table empty and inbox 0/0 at this seat's
     check.
- **Correction extension:** `REPORT.md` line 323 corrected in place:
  "the same 1,632-digit positive difference" -> "the same 1,630-digit
  positive difference". This was the only occurrence (`grep -n "1,632\|1632"`
  over `REPORT.md`, `harness/README.md`, `memory/state.md` returned that one
  line); the corrected sentence's "same as the pin" clause remains true (the
  pin records the identical 1,630-digit integer). No other tracked text
  required correction. The repair beyond the label — none is owed; the
  product's substance survived — is the next PLAN's to confirm.
- **Fingerprint (recorded after all writes, correction included):** token
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` — the empty-input hash, correct
  by construction: the tracked project diff is empty and every modified or
  untracked path lies under the excluded node tree, so the corpus surface is
  untouched; the report's post-audit integrity is the commissioner's to
  grade. Exact command run:

  ```bash
  export NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_yah_stage_b/.fractal/main.collatz.g2p.verify_yah_stage_b; cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_yah_stage_b/.fractal/main.collatz.g2p.verify_yah_stage_b/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_yah_stage_b/.fractal/main.collatz.g2p.verify_yah_stage_b/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
