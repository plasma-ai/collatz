---
name: audits
desc: |
  The node's audit ledger: one entry per iteration AUDIT verdict on the
  iteration's central product, with the audited-state fingerprint.
tags: []
sources: []
created: 2026-07-31T05:39:28Z
updated: 2026-07-31T05:39:28Z
---

# audits

## claude-fable-5 — 2026-07-31T05:38:54Z — 88.1

**Central product:** the verdict-bearing report
`.fractal/main.collatz.verify_ratio_corridor/REPORT.md` (verdict word
`refutation-failed`, pinned to the three custody shas), with `RECORD.md`
pointing at its Verdict section and the disjoint harness
`scripts/ratio_corridor_independent.py`.

**Verdict: SURVIVED** — not refuted by this pass; never "verified".

Grounds, each from fresh printed output produced this step under
`tmp/audit/`:

- Contract check, clause by clause against `wiki/nodes/verify.md`: header
  block present (vehicle, branch, pins 02a6bcdb + e6870cdc, all paths and
  the three custody shas); (a) whole-statement restatement with every
  quantifier and both open endpoints and the tier-0 rung carried; (b) all
  16 checklist items (8 canonical + 8 named patterns) verdicted item by
  item, not-applicable filed as a verdict; (c) all five docket weakest
  steps re-derived (whole-run summation incl. the boundary term, unique
  first-tail valuation, same-numerator Archimedean bound, corridor
  membership DIV*/WordH1, prefix stability, plus the Fibonacci
  specialization); (d) attacks exhibited with rerun commands beside
  printed output; (e) against the live ledger at main.collatz =
  5b452fa9 with the L601 dual reading; Independence section carries the
  four isolation results as command output; verdict word spelled in full.
- Load-bearing rerun, fresh, via
  `timeout 90 tmp/venv/bin/python scripts/ratio_corridor_independent.py > tmp/audit/independent_rerun.json`:
  exit 0, sha256 fb890f2624ad0d1ec9a0523f42ad81b98183e1c2f1f57bc49f05f9d915f2fa06,
  byte-identical to the verdict-recorded output; decisive fields read from
  my rerun agree with the report on every value (checks 39985, controls
  -3 and 9, rational hits [], tail valuation row n=13 giving 7571, and
  separation indices middle 23, near_lower 45, near_upper 21,
  slow_oscillation 24).
- Author-checker rerun, fresh: copy sha-verified byte-identical to the
  frozen checker (100f15b2...), run in scratch, output byte-identical to
  frozen output.json (cmp silent), printed checks 34903 — the report's
  reproducibility finding (seed said 34,867; row records no count) is
  correct as filed.
- Custody: all three frozen shas re-verified equal to the 88.1 PREPARE
  baseline at audit time.
- Live-ledger claims re-read from `git show main.collatz:math/lemmas.md`:
  L260 proved tier 2, L261 proved tier 2, L527 open no tier, L601 proved
  tier 0, zero stale marks on those rows — the (e) table is accurate.
- Report-killer hunt: every claimed attack is exhibited in preserved
  printed JSON; the harness has a genuine failure path
  (`require(...)` raising AssertionError with the failing input named;
  0 float constants by AST walk; the rational hunt registers hits by
  signed-residue congruence and raises on any, the polarity that fails
  exactly when the claim would fall); the execute record documents a real
  red run (finite H1 transient `middle, block 1`) later bounded correctly
  to the theorem's eventual quantifier — the legs can fail.
- Mathematical spot re-derivations by this seat (tail-valuation
  uniqueness, the (rho-lambda)/(rho-1) corridor limit, the Delta_i anchor
  arithmetic, both control sums) agree with the report's (c).

**Recorded deviation (not a refutation, commissioner grades it):** inbox
message EB400B38 (commissioning parent, priority 8, pin-resolution
directive) was READ by the detached EXECUTE seat under the step template's
"Radio first; read priority 5+" instruction, in tension with the verify
seal's KILL/STOP-only exception. The report's Independence section records
this honestly. The message is authored by the commissioner itself and
carries an administrative pin correction, no verdict expectation; this
seat judges the blind's substance intact, and the final call is the
commissioner's at grading.

**NO-OP surfaces:** none; the iteration carries a claim of record.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash: the corpus surface outside the node tree and memory
carries no diff and no untracked files — the verify profile's product lives
entirely under the node's own tree, outside this hash by design). Exact
command run:

```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_ratio_corridor/.fractal/main.collatz.verify_ratio_corridor/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_ratio_corridor/.fractal/main.collatz.verify_ratio_corridor/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
