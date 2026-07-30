---
name: audits
desc: |
  The audit ledger: one entry per iteration, appended by the attached
  AUDIT seat the moment its verdict lands. Model stamp, UTC timestamp,
  iteration label, central product, verdict, reason, fingerprint.
created: 2026-07-30T22:39:23Z
updated: 2026-07-30T22:39:23Z
---

# audits

## claude-fable-5 — Thu Jul 30 22:38:56 UTC 2026 — 69.1

- **Central product:** `REPORT.md` (node dir) — five-pick/pin header,
  Independence section, and three complete g1 kill audits (L611, L612, L613,
  each `kill-sound` / `refutation-failed`), with disjoint legs under
  `harness/l61{1,2,3}/kill_audit.py`, `RECORD.md` pointers, and explicit
  L618/L584 `PENDING (iteration 69.2)` stubs.
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason.** Contract check (wiki/nodes/verify.md, clause by clause): header
  fixes all five picks and their three docket pins before any audit; (a)
  restatements carry the quantifiers and fences; (b) files all 16 checklist
  items per sample with not-applicable as verdicts, and the three named
  checks each sit in their own paragraph; (c) weakest steps re-derived — I
  independently re-derived the L613 even-M parity threshold
  (2⌈√x⌉−1>2h ⟺ x>h²; advertised square 1002001/4 vs actual 250000, gap
  2001/4) and the L611 separating tuple (n=3, r=1, terms (1,−1,1):
  r-indexed accepts, n-indexed rejects on {1,2},{2,3}) — both correct; (d)
  every claimed attack is exhibited with printed output; (e) dependency
  facts re-checked against `git show main.collatz:math/lemmas.md`: L29/L379
  tier 1, L580/L611/L612/L613 tier 0, no stale marks — exactly as reported.
  Verdict words spelled in full throughout. Fresh re-runs in `tmp/audit/`
  from the stated rerun commands: l611 leg printed `checks=6/6 RESULT PASS`
  standing and `FAIL carrier_prints_rank_index … checks=5/6 RESULT FAIL`
  under `--mutation repair-index`; l612 printed `checks=9/9 RESULT PASS`
  standing, `8/9 RESULT FAIL` under `promote-dependencies`, `7/9 RESULT
  FAIL` under `repair-scale`; l613 printed `checks=10/10 RESULT PASS`
  standing, `8/10 RESULT FAIL` under `repair-even-threshold`, `9/10 RESULT
  FAIL` under `promote-dependencies`. No leg passes regardless of the claim;
  every leg names its failing input. Both frozen L611 card quotes verified
  verbatim at pin `837cce4d` (the second is line-wrapped in the card; a
  whitespace-normalized search confirms it). Record stamp `69.1` checked.
  No tracked project file is touched (product entirely under the node tree),
  so no label correction arises.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-stream hash: no tracked diff and no untracked file outside the
  excluded node tree — the corpus surface is untouched). Exact command run,
  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_kill_spotaudit/.fractal/main.collatz.verify_kill_spotaudit`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_kill_spotaudit/.fractal/main.collatz.verify_kill_spotaudit/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_kill_spotaudit/.fractal/main.collatz.verify_kill_spotaudit/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

- **Observations (non-blocking).** (1) The report's "printed output read"
  blocks for l611/l612 are excerpts — they omit some PASS lines (e.g.
  `frozen_card_loaded`) that the fresh full output prints; every quoted line
  is verbatim-present and the check-counts match, but an ellipsis marker
  would be more faithful. (2) The g0 report-home correction (PLAN's
  `f32c97f3:...REPORT.md` does not resolve; the adopted report lives at
  `42d65f43…:math/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/report.md`)
  is transparently recorded in the report header, with the path-resolution
  `ls-tree` disclosed as filenames-only — reviewed and accepted as within
  the fence. (3) The L612 section's finding that the steward's density-scale
  rationale over-reads the frozen "first bites" sentence is well-supported
  by the exact K=1 window bound and is properly quarantined from the
  verdict, which rides the independent part-(e) grounds.

## claude-fable-5 — Thu Jul 30 23:16:37 UTC 2026 — 69.2

- **Central product:** `REPORT.md` (node dir) — the two closing kill audits
  (Sample 4 L618 at pin `cc80536b…`, Sample 5 L584 at pin `bfee10d3…`, each
  `kill-sound` / `refutation-failed`), the `## Empirical false-kill rate`
  closure at 0/5, the Iteration 69.2 isolation re-check block, F1 excerpt
  markers in Samples 1–2, disjoint legs `harness/l618/kill_audit.py` and
  `harness/l584/kill_audit.py` with byte-faithful steward witnesses, and the
  completed top-level `RECORD.md` (all five rows + rate).
- **Verdict: SURVIVED** — not refuted by this pass.
- **Reason.** Contract check (wiki/nodes/verify.md, clause by clause) on both
  new samples: (a) restatements carry the quantifiers and fences (L618: every
  ladder pair 0≤r<j under exact (3x+1)/2^e steps, the no-Archimedean-bound
  fence with both bit lengths; L584: shortcut T with parity-before clock,
  every-supercritical-rung scope, γ∈[0,1) intercept quantifier, the price
  sentence); (b) 16 checklist items each, not-applicable filed as verdicts,
  three named checks each in their own paragraph; (c) weakest steps
  re-derived; (d) attacks exhibited with printed output and named failing
  inputs; (e) dependency facts re-checked against
  `git show main.collatz:math/lemmas.md`: L337/L320/L346/L618/L584 tier 0,
  L372/L362/L363/L441 tier 1, L375/L261 tier 2, L576 open, no stale marks —
  exactly as reported. Verdict words spelled in full. Fresh re-runs in
  `tmp/audit/692/` from the stated rerun commands: l618 leg printed
  `checks=7/7 RESULT PASS` standing, `checks=5/7 RESULT FAIL` under both
  `--mutation promote-l337` (FAIL verdict_ledger_tiers +
  dependency_contract_failure) and `--mutation remove-import`; l584 leg
  printed `checks=9/9 RESULT PASS` standing with the three exact rows,
  `checks=6/9 RESULT FAIL` under `--mutation repair-windows`, `checks=8/9
  RESULT FAIL` under `--mutation swap-clock`. No leg passes regardless of
  the claim; both legs read frozen bytes via `git show <pin>:<path>`, never
  a working tree. Frozen quotes verified from committed bytes at the pins:
  L618 `_index.md` line 53 `depends_on: [L337, L375]`, the Imports block
  carrying `L337(N2) … — the adjacent Wronskian`, and the determinant's
  decisive equality invoking "L337(N2)'s claim statement"; L584 card's
  literal `a window longer by the factor Lambda/N (… windows 312 / 2672 /
  126792 letters against 83 / 568 / 25780)`. Independent arithmetic re-check
  from the convergent ladder of log2 3 (19/12→65,84; 84/53→485,1054;
  1054/665→24727,50508): N=82/567/25779, Λ=230/2105/101013, displayed
  windows = Λ+N and baselines = N+1 in every row — the killed display is
  arithmetically false exactly as both the steward and the report state.
  Both verdict-time ledger digests reproduced
  (`54497dcb…0340c9`, `18838739…ca38ed`); both steward characterization
  quotes verified verbatim from the committed report homes. Report closure
  checked: zero PENDING stubs (the sole `pending` grep hit is the word
  "depending"), rate 0/5 stated plainly with the no-reversion sentence,
  Independence 69.2 block carries the literal merge-base
  `77fe4b8304f45bb94eb23b21da2a21d18b096cc3`, F1 markers present in Samples
  1–2 ((d) blocks: `[... 1 additional PASS line ...]`, `[... 3 additional
  PASS lines ...]`), `RECORD.md` has all five pointers and the 0/5 rate.
  Record stamp `69.2` checked. No tracked project file outside the node tree
  is touched, so no label correction arises.
- **Observations (non-blocking).** (1) Sample 4's check-(c) quote
  `Imports: L337(N2) (tier 0 claim; ... ) — the adjacent Wronskian` elides
  the intervening `L337(N1) (tier 0) — the shared (2,3)-deformed continuant
  recurrence;` item between `Imports:` and `L337(N2)` without an ellipsis at
  that position (the `...` shown sits inside the parenthetical); substance
  unaffected — N2 is genuinely imported and the characterization matches —
  but a marker at the elision point would be more faithful. (2) The steward
  witness re-runs are correctly used as checks with the disjoint legs as the
  verdicts' carriers, per the contract.
- **Fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the
  empty-stream hash: no tracked diff and no untracked file outside the
  excluded node tree — the corpus surface is untouched). Exact command run,
  with `NODE_DIR=/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_kill_spotaudit/.fractal/main.collatz.verify_kill_spotaudit`:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_kill_spotaudit/.fractal/main.collatz.verify_kill_spotaudit/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_kill_spotaudit/.fractal/main.collatz.verify_kill_spotaudit/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
