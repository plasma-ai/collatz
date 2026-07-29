---
name: audits
desc: |
  The node's audit ledger: one entry per iteration's AUDIT verdict on
  the central product, with the audited-state fingerprint tokens.
tags: []
sources: []
created: 2026-07-29T22:24:42Z
updated: 2026-07-29T23:05:30Z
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

## 20.2

- **Model stamp:** claude-fable-5 (Fable 5), attached AUDIT seat.
- **Timestamp:** 2026-07-29T23:04:10Z
- **Central product:** the Lot 2 (L571) verdict-bearing sections of
  `REPORT.md` on this node's seed, verdict `refuted-as-stated`, plus the
  preserved harness `harness/lot2_l571/` (three verifier legs + two frozen
  author baselines).
- **Verdict:** SURVIVED — not refuted by this pass.
- **Reason:** Contract check (a)–(e) passes clause by clause: header block
  extended with the rooted L571 and L167 dependency-fit paths; the six
  mandated Lot 2 sections; a 16-item checklist covering all eight canonical
  modes and all eight named patterns with not-applicable filed as verdicts;
  three weakest steps re-derived; the strongest attack exhibited with counts;
  (e) evaluated at filing time against parent committed ledger bytes and
  re-confirmed at audit time (parent still `dc7eab8c`, L167 `proved`, tier 1,
  no stale mark — the exact hash and row the report quotes); exactly one
  Lot 2 verdict word, spelled in full (lot 1's single verdict word intact).
  All verdict-bearing findings reproduced in this audit from a FRESH
  `git archive` extraction of the pin into `tmp/audit/artifact/` (SHA-256
  prefixes match the execute record: `54c322fa`/`6e3d369f`/`c428510f`) and
  fresh reruns judged from printed output: author L571 `ALL CHECKS PASS
  (12 checks)` exit 0; author L167 `ALL CHECKS PASS (23 checks)` exit 0
  including `32/32 re-derived certificates` and its own printed line that
  scale-tuned `u = x + 2^K` reads t-deep at every JUMP_X1 start;
  `affine_attack.py` 3,072,000 identity/label checks, 122,880 reconstruction
  keys, 24,576 lifted words, negative starts and k=0 covered, both mutations
  detected; `ledger_attack.py` 48 layer / 72 grid / 25 CRT / 12 twin checks,
  censuses at (1,7),(2,8),(4,10), compound residue 170 mod 512, densities
  1/512 and 13/512, all three mutations detected; `citation_fit_attack.py`
  3,072 tuned windows across K=1..12 with exact recession pair (+1,-1) and
  all three mutation controls (synthetic survival discharge, U_PRIMARY
  restriction, +1 offset) detected. The verdict's textual basis verified
  against frozen bytes directly: L167 `_proof.md` scoping paragraph says
  window-length-tuned forms such as `u = c(x + 2^K)` defeat generic targets,
  the linear program loses C3, and the theorem survives only "via a per-form
  family augmentation"; L571 Theorem 12 witnesses off `E` only "every killer
  layer of Lemma 5" then asserts "Every inequality of L167's system
  (C1)–(C4) is therefore witnessed off E" — and grep confirms L571's proof
  contains no occurrence of augment/window/tuned/generic/observable and no
  U fencing on the card, so the window-tuned branch of the inherited
  arbitrary-finite-U quantifier is an unproved load-bearing step exactly as
  the report states. Attack arithmetic re-derived by hand at this seat:
  x_0 = 2^K y, y = 2^t(2w+1)-1 gives D_{x+1} = t, v_2(u_K(x_0)) = K+t,
  v_2(u_K(y)) = 0, hence D_{u_K} = -(K+t) and recession (+1,-1); the pure C3
  inference beta_{x+1} <= 0 rejects beta_{x+1} = beta_{u_K} = 1 while the
  actual slope inequality holds with equality. No report-killer found: no
  claimed-but-unexhibited attack; every leg names failing inputs in
  `harness/lot2_l571/README.md` (119 lines, disjointness + exact-arithmetic
  discipline stated, `runtime.txt` present) and no float/random/Decimal in
  any leg. Verdict-word adjudication: `refuted-as-stated` is warranted — the
  pinned clause (v) quantifies over L167's full MARF class (arbitrary finite
  U), and the report honestly scopes what survived (clauses (i)–(iv) and the
  standard/U_PRIMARY off-E extension) with the two repair paths named. No
  out-of-fence writes: `git status` shows only this node's seed tree.
- **Label corrections:** none needed — the report's labels match its
  evidence; independence section carries both iterations' isolation results
  and the empty inbox UUID log.
- **Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
  (the empty-input hash: no tracked corpus diff, and every untracked file
  sits under the excluded node tree — the corpus surface is untouched).
  Exact command run:

      export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1" && cd "$(git rev-parse --show-toplevel)" &&
      { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}";
        git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g2p.verify_g2p_pool1/.fractal/main.collatz.g2p.verify_g2p_pool1/memory" ":(exclude)${NODE_DIR%/*}" \
          | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
