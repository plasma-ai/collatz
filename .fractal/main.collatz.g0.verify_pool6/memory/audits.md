---
name: audits
desc: The attached AUDIT seat's verdict ledger — one entry per iteration, model-stamped, with the audited-state fingerprint token.
tags: []
sources: []
created: 2026-07-30T22:20:03Z
updated: 2026-07-30T22:58:45Z
---

# audits

## 67.1 — lot 1 (L587 second cycle) verification report

- **Model stamp:** Claude Fable 5 (claude-fable-5), attached AUDIT seat.
- **Timestamp:** 2026-07-30T22:20:03Z.
- **Central product:** the lot-1 section of `report.md` (L587 second cycle,
  verdict **refuted-as-stated** on the dossier surface with the mathematical
  exclusion core recorded as surviving) plus the preserved harness
  `harness/lot1_l587/` with three planted controls.
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-derived
  from artifacts, never the record's self-assessment:
  - Contract check (frozen `wiki/nodes/verify.md`) clause by clause: header
    block, (a) restatement (checked faithful against the pinned statement
    block — inventory j=5 and j>=7 via Cond+, mu_max(j) formula, j=3 formal
    falsity, mu>=2 letter-invalidity, no-sharpness clause, map convention),
    (b) all eight canonical modes + eight named patterns + the two
    pointed-elsewhere disciplines, each verdicted, (c) three weakest steps
    re-derived, (d) strongest attack exhibited with line-precise witnesses,
    (e) dependency check. Verdict words spelled in full throughout. Lots 2–4
    honest pending stubs; independence and debts sections present.
  - All three refutation witnesses independently confirmed from pinned bytes
    (`git show f5846e4a:...`), not from the harness's word: (1) card
    `_index.md:229` marks the wrap nu=-1 estimate `[x] discharged at
    candidate` while the frozen keeper index `evidence/verify/_index.md:39`
    says the same estimate "stands as the named open proof obligation on the
    roadmap" (and :30-31 calls the 922-row scan "the wrap seams' current
    warrant" where the card demotes it to corroboration) — both cannot
    describe the pin; (2) `evidence/mag2_census/main.py:323-325`
    `shutil.rmtree(out)` deletes the committed `output/_index.md` on the
    stated rerun and regenerates data only; (3) `evidence/cover/main.py:3`
    claims "exact integer arithmetic throughout" while :46-67 derive
    CF/alpha/log3 from fixed-precision `Decimal.ln()`.
  - Load-bearing evidence re-run fresh in `tmp/audit/`: harness normal run
    printed the three `PASS LEG` rows, `AUDIT_OUTCOME=REFUTED_AS_STATED`,
    `VERDICT=PASS`, exit 0; all three controls (`status_resolved`,
    `math_fault`, `rerun_repaired`) printed `VERDICT=FAIL`, exit 1, each
    flipping exactly its named leg — no tautological leg found.
  - (e) re-read live myself: `git show main.collatz.g0:math/lemmas.md` at
    parent commit `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf` — L328 and L372
    both `proved`, tier `1`, blank stale field; L587 itself `open` (target,
    not a citation). Matches the report.
  - Node gate re-run fresh: `bash scripts/test.sh` exit 0,
    `steward gate battery: all green` (log `tmp/audit/node_test.log`).
  - Report-killer hunt: every claimed attack is exhibited (line-precise,
    re-derived above); every harness leg has a demonstrated failing input.
    Nothing found.
- **Fingerprint** (recorded after all writes; command run exactly as below
  from the worktree root):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool6/.fractal/main.collatz.g0.verify_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool6/.fractal/main.collatz.g0.verify_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
  correct here by construction: the tracked project surface is untouched and
  every product of this iteration lives under the excluded node tree, so the
  corpus claim-bearing surface this token certifies is empty).

## 67.2 — lot 2 (L588 second cycle) verification report

- **Model stamp:** Claude Fable 5 (claude-fable-5), attached AUDIT seat.
- **Timestamp:** 2026-07-30T22:58:45Z.
- **Central product:** the lot-2 section of `report.md` (L588 second cycle,
  verdict **refuted-as-stated** on the dossier surface — the keeper-inventory
  count contradiction — with the repaired mathematical statement recorded as
  surviving every attack) plus the preserved harness `harness/lot2_l588/`
  with three planted controls.
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-derived
  from artifacts, never the record's self-assessment:
  - Contract check (frozen `wiki/nodes/verify.md`) clause by clause: header
    block extended with the lot-2 read inventory; (a) restatement checked
    faithful clause-for-clause against the pinned statement (clauses (i)–(iv):
    unconditional ascent faithfulness, the x > X_w framed equivalence below
    J = 137528045312 with certified Theta* < 8.3185621513e21, the corner
    window (T', X*] with floor 11235001691093021257301 above 1.35 X_w, the
    frame-free j <= 122 envelope first failing at (123,195)); (b) all eight
    canonical modes + eight named patterns + both pointed-elsewhere
    disciplines verdicted, consumer sweep with per-file verdicts on all eight
    external-hit files; (c) three weakest steps re-derived; (d) strongest
    attack exhibited line-precise; (e) dependency check against the live
    ledger. Verdict words spelled in full. Lots 3–4 honest stubs; lot-1 body
    untouched (diff hunks confirm).
  - Both refutation witnesses independently confirmed from pinned bytes
    (`git show f5846e4a:...`), not from the harness's word: (1) keeper
    `evidence/verify/_index.md:33` says "all four legs plus the three
    flipping controls" while `run_all.sh:34-37` carries exactly four
    `run_fail` control calls (line 17 is the function definition) and
    `README.md` documents four controls — both cannot describe the pin;
    (2) `frame_scope.py:2,97-99` still describes the statement as
    "unqualified"/lacking an above-floor qualifier while the pinned
    `_index.md:40-48` explicitly carries x > X_w and names the x = 1
    exclusion. The floor display is intact at `_index.md:196`
    (the brief's ":194" is two lines of drift, addressed precisely by the
    report). `depends_on: []` confirmed at frozen `_index.md:81`.
  - Load-bearing evidence re-run fresh in `tmp/audit/lot2/`: harness normal
    run printed three `PASS LEG` rows (disjoint leg: 953 ascent, 922 framed,
    609 first-descent checks, zero failures; keeper leg: described=3,
    runner=4, README=4, index_line=33), `AUDIT_OUTCOME=REFUTED_AS_STATED`,
    `VERDICT=PASS`, exit 0; all three controls (`drop_frame`,
    `word_modulus` — 12,286 residue failures, `coverage_repaired`) printed
    `VERDICT=FAIL`, exit 1, each flipping exactly its named leg — no
    tautological leg found.
  - (e) re-read live myself: `git show main.collatz.g0:math/lemmas.md` at
    parent commit `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf` — L588 `open`
    (the target, not a citation); L619 `proved` tier 0 with the L588
    word-descent branch expressly fenced out of its minted theorem ("rides
    L588's OPEN candidate frame — recorded on the roadmap, not here").
    Matches the report's (e) and consumer sweep.
  - Node gate re-run fresh: `bash scripts/test.sh` exit 0,
    `steward gate battery: all green` (log `tmp/audit/lot2/node_test.log`).
  - Report-killer hunt: every claimed attack is exhibited (line-precise,
    re-derived above); every harness leg has a demonstrated failing input;
    Debts names the two optional deep anchors as deliberately-unrun optional
    corroboration with the proof's own cost/warrant language — nothing
    staged was dropped. Nothing found.
- **Fingerprint** (recorded after all writes; command run exactly as below
  from the worktree root):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool6/.fractal/main.collatz.g0.verify_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool6/.fractal/main.collatz.g0.verify_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
  again correct by construction: `NODE_DIR` verified set in the running
  shell, so the exclusions cover memory and the whole `.fractal` tree; the
  report, harness, and plan all live under the excluded node tree and the
  tracked corpus surface is untouched, so the claim-bearing surface this
  token certifies is empty).

## 67.3 — lot 3 (wrap-transport batch) verification report

- **Model stamp:** Claude Fable 5 (claude-fable-5), attached AUDIT seat.
- **Timestamp:** 2026-07-30T23:57:41Z.
- **Central product:** the lot-3 section of `report.md` (wrap-transport batch,
  verdict **refuted-as-stated** on the dossier surface — three independent
  exact witnesses — with the finite transport/base mathematics recorded as
  refutation-failed) plus the preserved harness `harness/lot3_wrap/` with
  four planted controls.
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-derived
  from artifacts, never the record's self-assessment:
  - Contract check (frozen `wiki/nodes/verify.md`) clause by clause: header
    block extended with the 63-file/324,838-byte lot-3 read inventory;
    (a) restatement carries all three obligations (fixed-cut corridor
    (3,15) with regions 116/148/596/412; rotation-unit transport with the
    four seam-zero positions and cyclic corridor (3,20) with regions
    228/596/8568/1412; the j=7..20 table with failures {12,13,15,18,19});
    (b) all eight canonical modes + eight named patterns + both
    pointed-elsewhere disciplines verdicted; (c) three weakest steps
    re-derived in the verifier's own words; (d) strongest attack exhibited
    line-precise; (e) dependency check with the dual reading of the
    adjacent-cluster sibling citation properly left to the commissioner.
    Verdict words spelled in full. Lot-4 stub and lots 1–2 bodies untouched
    (diff hunks confirm: deletions are only the lot-3 stub and the shared
    Independence/Debts extensions).
  - All refutation witnesses independently confirmed from pinned bytes by my
    own commands, not from the harness's word: (1) `envelope_hardening.py:4`
    delegates the algebraic regional derivation to "the accompanying
    REPORT.md" while `git ls-tree -r <pin>` shows neither `REPORT.md` nor
    `ANALYSIS.md` committed anywhere in the lot, and the lead `_index.md:118`
    says "the hardening record derives the constants at the algebraic
    level"; (2) the 50-row `output/SHA256SUMS` fails from both plausible
    roots (my own runs: 4/50 OK from `evidence/`, 35 OK + 15 unreadable from
    `output/`, exit 1 both), carries two `__pycache__` rows and two rows for
    the never-committed files, and omits all three new load-bearing engines
    (0 matching rows); (3) `evidence/_index.md:35-36` says "no float decides
    anything" while `horizon_sample.py:12` carries exactly eleven
    floating-point quantile literals; (4) `kill_tests.py:18` and
    `j12_extended_shifts.py:5-6` hard-code `.fractal/main.collatz.g0.scout/tmp/...`
    paths; (5) `output/coalescence_control.stdout` has no committed
    generating source (no "coalesc" stem in any committed engine), while the
    report's softening sentence is substantively supported by
    `probe.py:100-107,138-141` (direct perturbed-word identity checks, 64
    per family).
  - Load-bearing evidence re-run fresh in `tmp/audit/lot3_runs/`: harness
    normal run exit 0 with four `PASS LEG` rows,
    `AUDIT_OUTCOME=REFUTED_AS_STATED`, `VERDICT=PASS`, and the independent
    counts reproduced (986,166 = 171,274 + 814,892 cyclic rows, 5,026
    seam-zero with all rho values directly rebuilt, 979,308 fixed-cut
    subset, zero hits, 123,792 transport cuts); all four controls
    (`swap_transport`, `drop_pair_last_case`, `corrupt_region`,
    `repair_manifest`) exit 1, each flipping exactly its named leg — no
    tautological leg found. The harness is stdlib-only and its two
    `subprocess` sites are `git rev-parse` root validation and `git archive
    <pin>` self-extraction — no candidate code imported or executed.
  - Exact arithmetic re-checked on my own interpreter: the transport
    cut-count formula sum(4^n (n-1), n=2..7) = 123,792, and all four
    witness inequalities (3^15 > 60,976; 3^16 > 28,484,032;
    3^13 > 841,552; 3^20 > 2,758,347,648) — all true.
  - (e) re-read live myself: `git show main.collatz.g0:math/lemmas.md` at
    parent commit `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf` — L372 `proved`,
    tier `1`, blank stale field; L526 `open` (the target's container).
    Matches the report.
  - Node gate re-run fresh: `bash scripts/test.sh` exit 0,
    `steward gate battery: all green` (log `tmp/audit/lot3_runs/node_test.log`).
  - Report-killer hunt: every claimed attack is exhibited (line-precise,
    re-derived above); every harness leg has a demonstrated failing input;
    Debts names the two frozen-artifact irreproducibilities as
    verdict-bearing defects rather than dropped checks, and the deliberately
    unrun deep anchors carry the proof's own cost/warrant language — nothing
    staged was silently dropped. The one soft spot probed — the (d) sentence
    that `probe.py` "does carry a coalescence check" despite the word never
    appearing in the code — resolved in the report's favor at
    `probe.py:100-107,138-141`. Nothing found.
- **Fingerprint** (recorded after all writes; command run exactly as below
  from the worktree root):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool6/.fractal/main.collatz.g0.verify_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool6/.fractal/main.collatz.g0.verify_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
  correct here by construction, third time in this pool's pattern:
  `NODE_DIR` verified set in the running shell so `${NODE_DIR%/*}` excludes
  the whole `.fractal` tree; the report, harness, plan, and memory writes
  all live under the excluded node tree; the tracked corpus surface is
  untouched, so the claim-bearing surface this token certifies is empty).

## 67.4 — lot 4 (uck cross-reading pair) verification report and pool wrap

- **Model stamp:** Claude Fable 5 (claude-fable-5), attached AUDIT seat.
- **Timestamp:** 2026-07-31T00:38:47Z.
- **Central product:** the lot-4 section of `report.md` (uck cross-reading
  pair, verdict **refuted-as-stated** on the shared support surface — the
  unsupported present-tense L328 closure sentence at both homes and the
  broken cited L618 size-law receipt — with the cross-reading alignment,
  both uck engines, the six-monomial identity, the finite censuses, and the
  substantive L618 calculations recorded as refutation-failed) plus the
  preserved harness `harness/lot4_uck/` with four planted controls, and the
  pool wrap (header read inventory, Independence, Debts finalized; no
  `Pending` token remains).
- **Verdict: SURVIVED** — not refuted by this pass. Reasons, each re-derived
  from artifacts, never the record's self-assessment:
  - Contract check (frozen `wiki/nodes/verify.md`) clause by clause: header
    block extended with the 135-file/1,092,619-byte lot-4 read inventory;
    (a) restatement of both homes with the claim-by-claim cross-reading
    table (eight aligned surfaces, divergence attack failed); (b) all eight
    canonical modes + eight named patterns + both pointed-elsewhere
    disciplines verdicted; (c) three weakest steps re-derived (six-monomial
    collapse telescoping, m-free-at-fixed-cell with the exact infinite
    fixed-K family (1,h+1,h+1), what L328 supplies vs. the five unfiled
    predicates); (d) strongest attack exhibited line-precise with named
    repair shapes; (e) dependency check with the dual navigation/literal
    reading properly left to the commissioner. Verdict words spelled in
    full. Lots 1–3 bodies untouched (`git diff HEAD` shows exactly four
    hunks: header, lot-4 stub replacement, Independence, Debts).
  - Both refutation witnesses independently confirmed from pinned bytes by
    my own commands, not from the harness's word: (1) door `_index.md`
    Program text "close large parameters by L328" (:365-372 window) and
    route `_index.md:114-115` "L328 closes large parameters on both sides"
    in the present tense, while route `:128-145` says "the five battery
    steps carry no exact predicates in this entry yet" and both committed
    uck engines have zero `L328`/`Rhin` hits (grep -c = 0 on the pinned
    bytes of `evidence/main.py` and `direct_scan.py`); (2) my own pin
    extraction of `L618.../evidence/size_law_135/` + literal
    `shasum -a 256 -c SHA256SUMS.txt` exits 1 — the manifest lists six
    files, `probe.py`/`pairs.tsv`/`result.json` OK, `SUMMARY.md`/
    `run.stdout`/`run.stderr` FAILED open (absent from the pin: `git
    ls-tree` shows exactly five committed files); `probe.py:6` imports
    unpinned `gmpy2` and `:39` defaults `--sign-through 16` while the
    committed `result.json` carries 18 `conductor_signs` rows — the
    defaults-mismatch confirmed from bytes.
  - Load-bearing evidence re-run fresh in `tmp/audit/lot4/`: harness normal
    run exit 0 with four `PASS LEG` rows (`cross_reading_alignment`,
    `evidence_and_cell_first_reproduction` printing
    cell_first_cells=1714 / cell_first_configurations=52921,
    `unsupported_l328_closure_surface`, `filing_time_dependency_discipline`),
    `AUDIT_OUTCOME=REFUTED_AS_STATED`, `VERDICT=PASS`; all four controls
    (`diverge_conductor`, `corrupt_output`, `qualify_l328`, `promote_l618`)
    exit 1, each flipping exactly its named leg — no tautological leg found.
    The legs are substantive: `support_leg` checks six independent
    machine-checkable facts against the extracted frozen bytes;
    `dependency_leg` parses the pinned filing-ledger commit `af14b436`
    (disclosed in the report) rather than asserting; the harness is
    stdlib-only and its subprocess sites are `git rev-parse`/`git archive`
    self-extraction, bounded candidate-engine runs in a temp extraction,
    and the pinned `git show` ledger read.
  - (e) re-read live myself: `git show main.collatz.g0:math/lemmas.md` at
    parent commit `af14b43655ed4bcb77f5093f0f2a4a09d7467dcf` — L2 proved
    tier 2, L328 proved tier 1 (no stale), L337 proved tier 0, L372 proved
    tier 1 (no stale), L526 open, L587 open, L618 proved tier 0. Matches the
    report's (e) rows exactly.
  - Report-killer hunt: every claimed attack is exhibited — the (d)
    numbers not printed by the harness were located in the preserved
    execute runs (`tmp/lot4/runs/refutation_search.log`:
    `PRIMITIVITY_TESTED=310464 BAD=0`, `TAIL_TESTED=459 BAD=0`); every
    harness leg has a demonstrated failing input (the four single-leg red
    controls, re-run by me); Debts names the rejected recursive-cleanup
    command, the size-law defaults mismatch, and the deliberately-unrun
    optional deep anchors with the proof's own cost/warrant language —
    nothing staged was silently dropped. Nothing found.
  - Node gate re-run fresh: `bash scripts/test.sh` exit 0,
    `steward gate battery: all green` (log `tmp/audit/lot4/node_test.log`).
- **Fingerprint** (recorded after all writes; command run exactly as below
  from the worktree root):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool6/.fractal/main.collatz.g0.verify_pool6/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g0.verify_pool6/.fractal/main.collatz.g0.verify_pool6/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
  correct here by construction, fourth time in this pool's pattern:
  `NODE_DIR` verified set in the running shell so `${NODE_DIR%/*}` excludes
  the whole `.fractal` tree; the report, harness, plan, and memory writes
  all live under the excluded node tree; the tracked corpus surface is
  untouched, so the claim-bearing surface this token certifies is empty).

***
