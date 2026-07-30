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

## Claude Fable 5 (claude-fable-5) — 2026-07-30T11:27:16Z — 44.2

- **Central product:** the completed five-row verdict-bearing report at
  `report/verdict_report.md` (mirrored at `REPORT.md`): second-lot verdicts
  L579 `refuted-as-stated`, L580 `refuted-as-stated`, L428
  `refuted-as-stated`, closing the docket beside 44.1's L577
  `refutation-failed` and L578 `refuted-as-stated`; the three new disjoint
  harness legs; the `## Batch ordering` close; and the eight 44.2 radios.
- **Verdict: SURVIVED** — not refuted by this pass. Concrete basis, all
  re-derived from the pin, the artifacts, and fresh re-runs in
  `tmp/audit/rerun_44.2/`:
  - Contract shape re-verified from fresh text: the 33 mandated second-level
    headings occur once each in docket order; every claim carries exactly 16
    checklist bullets; verdict words are spelled in full; `REPORT.md` and
    `report/verdict_report.md` are byte-identical (`cmp` silent); no
    pending markers; every "tier" mention is a disclaimer, none an
    assertion.
  - The L579 verdict's load-bearing attacks reproduced independently: the
    pinned `evidence/main.py` read at the pin shows the genuine law
    `(2^g-1) % gcd != 0 -> fail` beside a mutation control firing only when
    `(2^g+1) % gcd == 0` (never on a failing input); this seat's fresh
    author rerun printed `N3_carry_plus_one: false` before
    `ALL CHECKS PASS` (1,524 orbits, 28,343 hops); this seat's own
    anchor-walk script `tmp/audit/rerun_44.2/seed23_n3_audit.py` (shares no
    code with author or EXECUTE legs) reproduces the falsifier — seed 23
    first hop `(m,m',g)=(3,3,4)`, gcd 3, `15%3=0`, `17%3=2`. The
    byte-match promise was located verbatim at the pin
    (`evidence/verify/_index.md`: "the fresh scratch output must match the
    committed `results.json`") and is structurally unsatisfiable: the
    committed `bounds.output` embeds
    `.fractal/main.collatz.g1.verify_clearance_chain/harness/L579/results.json`
    while the documented rerun writes `/tmp/L579_verify_results.json`.
  - The L580/L428 card-surface findings read verbatim at the pin by this
    seat: L580's sources note says its primary-pass lead page "arrives with
    the next scout merge" while `leads/evertse_primary_pass/_index.md`
    exists at the same pin (`git cat-file -e` exit 0), and its Current
    standing calls L580 the docket's "fifth row" against the binding fourth;
    L428's `depends_on` lists L579, consumes it as "FIRST FRAGMENT IN
    HAND", and its Current standing five-row roster contradicts its `Next`
    four-row roster omitting L580.
  - The batch rule applied as commissioned: L428's (e) fails through
    refuted-as-stated L579; dual premise/all-citations readings filed on
    L579 (through L578) and L580 (through L579); Batch ordering states the
    acceptance rule and order exactly.
  - All three new disjoint legs re-run fresh at their stated commands
    (outputs in `tmp/audit/rerun_44.2/`): each prints all twelve saturation
    skeletons and a named failing input per mutation — no decorative leg
    (L579 seed-23 N3 falsifier plus six more; L580 `v2(x-1)` mutation at
    `2^32-1` plus five more; L428 eight named inputs, zero failures).
  - The (e) dependency reads re-verified live at audit time:
    `git show main.collatz.g1:math/lemmas.md` at parent ref `4baa7f02…`
    hashes to `9931272d…`, byte-identical to all three filing snapshots; no
    cited row's tier moved.
  - The eight 44.2 radios exist in `fractal radio sent` with honest bodies
    and correct priorities (F7BF9CD7/4744D461/D27F4759 at 9,
    B5EBEB0D/98EB1A8C/DE341341/EB0CAF25 at 8, report-ready 10B3082B at 7
    with all five verdicts in the subject); findings were sent as they
    landed; explicit no-L577(C)/(D)-tripwire statements; no tier asserted.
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
