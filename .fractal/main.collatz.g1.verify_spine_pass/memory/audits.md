---
name: audits
desc: The audit ledger — one entry per iteration AUDIT verdict on the central product.
tags: []
sources: []
created: 2026-07-30T09:26:29Z
updated: 2026-07-30T09:26:29Z
---

# audits

## Claude Fable 5 (claude-fable-5) — 2026-07-30T10:20:48Z — 44.1

- **Central product:** the first-lot verdict-bearing report at
  `report/verdict_report.md` (mirrored at `REPORT.md`): L577
  `refutation-failed`, L578 `refuted-as-stated`, with the preserved harness
  under `harness/` and the L578 `eq21_pinch` banned-move finding.
- **Verdict: SURVIVED** — not refuted by this pass. Concrete basis, all
  re-derived from artifacts and fresh re-runs in `tmp/audit/`:
  - Contract shape verified against the pinned `wiki/nodes/verify.md`: all 33
    mandated second-level headings present exactly once; all 16 pinned
    checklist items (re-extracted by this seat from
    `git show 3b0c8dd0…:wiki/nodes/verify.md`) receive per-item verdicts in
    both filled claim sections; verdict words spelled in full; L579/L580/L428
    stubbed per the plan's explicit lot boundary; Header and Independence
    blocks complete with command-output facts.
  - The L578 verdict's load-bearing attack reproduced independently: this
    seat's own forward-scan script `tmp/audit/seed145_check.py` (shares no
    code with author or EXECUTE legs) confirms the pinned
    `evidence/main.py` `or True` bypass (read at the pin via `git show`,
    lines as named), eligibility at seed 145 (pd anchor r=0, next pd anchor
    7, d=1, e=1, tau=6, Q=3, window [218,109,164,82,41,62] all >= 6), and the
    exact sides 833018802383289932262728 > 8417477703957894660096 — the
    unmasked predicate is false; the attack is exhibitable, not asserted.
  - The two disjoint harness legs re-run fresh by this seat at their stated
    rerun commands (outputs at `tmp/audit/rerun/`): both exit 0, print all
    twelve saturation skeletons, and print a concrete failing input for every
    mutation (no decorative leg): e.g. L577 reset/carry tie at seed 27 anchor
    18, Mersenne carry sign at 2^32−1, 5a>Q boundary at seed 27/time 15;
    L578 factor-8→4 failures on every skeleton, O/E swap at seed 1915,
    eq21 counterexample at seed 145.
  - The (e) dependency reads re-verified live at audit time:
    `git show main.collatz.g1:math/lemmas.md` at parent ref `4baa7f02…` gives
    L29/L63/L134/L378/L379/L381/L521 `proved`/1 and L577 `proved`/0 — exactly
    as filed; batch-internal L578→L577 ordering stated in the report.
  - The three parent radios exist in `fractal radio sent` (UUIDs FA4F9B60,
    A9EB6D9E, 47782AD2) with honest bodies, correct priorities, no tier
    asserted, and the explicit no-L577(C)/(D)-tripwire statement.
  - Scratch-record nit, no correction required in tracked files: RECORD.md
    (scratch) writes the clause-(c) exact form with `6^{3τ}…19^{3τ}` where
    the report's (d) correctly carries `6^{3O}…19^{3O}` (with the τ
    weakening named); the report — the product — is the correct surface, and
    the finding's classification does not ride on that form.
- Addendum — audited-state fingerprint, recorded after all writes. Exact
  command run (NODE_DIR=`/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_spine_pass/.fractal/main.collatz.g1.verify_spine_pass`):

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_spine_pass/.fractal/main.collatz.g1.verify_spine_pass/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.g1.verify_spine_pass/.fractal/main.collatz.g1.verify_spine_pass/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```

  Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
  the tracked project diff is empty and no untracked project file exists
  outside the excluded node tree, i.e. the corpus surface is untouched).

***
