---
name: audits
desc: |
  The node's audit ledger: one entry per iteration's AUDIT verdict on
  the central product, with the audited-state fingerprint tokens.
tags: []
sources: []
created: 2026-07-29T22:24:42Z
updated: 2026-07-29T22:24:42Z
---

# audits

## 20.1

- **Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-29T22:24:08Z
- **Central product:** the Lot 1 (L581) verdict-bearing sections of
  `REPORT.md` on this node's seed, verdict `refuted-as-stated`, plus the
  preserved harness `harness/lot1_l581/` (four verifier legs + author
  reruns).
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason:** Contract check (a)–(e) passes clause by clause: header block
  with vehicle/branch/pin/rooted paths; the mandated six lot-1 sections plus
  `## Independence` (four isolation results, empty-subscription check, empty
  inbox UUID log) and `## Harness index` with exact rerun commands; 16
  checklist items covering every canonical mode and named pattern with
  not-applicable filed as verdicts; three weakest steps re-derived; the
  strongest attack exhibited with counts; (e) evaluated at filing time
  against the parent branch's committed ledger bytes (L325, L326: proved,
  tier 1, no stale mark — re-confirmed live at audit time); exactly one
  verdict word, spelled in full. All four verdict-bearing findings
  reproduced in this audit from a FRESH `git archive` extraction of the pin
  into `tmp/audit/artifact/` and fresh reruns in `tmp/audit/`: (1) frozen
  evidence card line 38 says "15/15 checks" while `evidence/main.py` prints
  exactly 14 `[PASS]` rows (my rerun: 14, `OVERALL PASS`, exit 0); (2) B3's
  check string asserts "S grows unboundedly" from a finite N<=4096 horizon;
  (3) B3's pass decision uses `float(S)` threshold comparisons under the
  card's "int/Fraction arithmetic" promise (main.py lines ~264–277, read
  directly); (4) the proof cites "(evidence B1)" for Gamma -> infinity while
  Part B contains no Gamma computation (grep confirms Gamma appears only in
  A1's finite identity). Every claimed attack exhibits with exactly matching
  counts on rerun at the stated commands: walk_attack 16384 words / 49152
  crossing checks / 910781 strict-local checks / 10000x200 randoms
  (5,869,936 checks) with the factor-1.4 mutation control fired and the
  (100)^inf periodic falsifier (max nu=1, max S=1/2); mechanical_attack 18
  records, floor(S=Gamma)=3576 at last, ratio<9; citation_fit distinct odd
  prefixes 42/63/97/130, 332 exact L325(c) bridge checks, 328 exact
  ninth-power L326(iii) weakenings, both mutation controls fired;
  scope_audit reproduces all four findings from my fresh extraction. No
  report-killer found: no claimed-but-unexhibited attack; every leg names a
  failing input in `harness/lot1_l581/README.md` and the mutation controls
  actually fire. Verdict-word adjudication: `refuted-as-stated` is warranted
  — the pinned statement includes the mechanical-word corollary and the
  artifact marks the whole proved, while the corollary's two infinite
  assertions (record-high firing; Gamma -> infinity for a fixed realizer)
  are supported in the frozen artifact only by finite computation and a
  miscited leg — an unproved load-bearing step plus banned checklist moves
  (finite-verification overreach, false reproducibility notes); with only
  two verdict words available, refutation-failed would be false, and the
  report honestly scopes the surviving principal implication for the
  commissioner's grading. No out-of-fence writes: `git status` shows only
  this node's seed tree.
- **Label corrections:** none needed — no tracked text overstates; the
  report's own labels match its evidence.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-input hash: no tracked corpus diff, and every untracked file
  sits under the excluded node tree — the corpus surface is untouched).
  Exact command run:

      export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1" && cd "$(git rev-parse --show-toplevel)" &&
      { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}";
        git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}" \
          | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
