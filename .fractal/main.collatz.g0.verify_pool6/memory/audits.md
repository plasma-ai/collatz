---
name: audits
desc: The attached AUDIT seat's verdict ledger — one entry per iteration, model-stamped, with the audited-state fingerprint token.
tags: []
sources: []
created: 2026-07-30T22:20:03Z
updated: 2026-07-30T22:20:03Z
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

***
