---
name: audits
desc: AUDIT-step verdict ledger — one entry per iteration, model-stamped, fingerprinted.
tags: []
sources: []
created: 2026-07-31T05:53:43Z
updated: 2026-07-31T05:53:43Z
---

# audits

## 84.1 — lot 2 verification report

**Model:** Claude Fable 5 (claude-fable-5, attached AUDIT seat)
**Timestamp:** 2026-07-31T05:53:43Z
**Iteration:** 84.1
**Central product:** the lot-2 verdict-bearing report at
`.fractal/main.collatz.verify_fence_chain/REPORT.md` (sections `Lot 2 — (a)`
through `Lot 2 — Independence` + cross-lot interface), verdict
**refuted-as-stated** (whole-page), carried by
`harness/lot2/verify_lot2.py`.

**Verdict: SURVIVED** — not refuted by this pass.

Reasons, each re-checked from disk/output in `tmp/audit/`:

1. **Contract complete.** Header block (vehicle/branch/freeze/rooted paths);
   (a) whole-statement restatement carrying rung labels and fences; (b) all 8
   canonical modes + all 8 named patterns + both pointed-home disciplines,
   not-applicable filed as verdicts; (c) four named weakest steps re-derived;
   (d) attacks exhibited with printed output and exact rerun commands;
   (e) live-ledger dependency check (`git show main.collatz:math/lemmas.md`,
   parent `5b452fa9`, merge-base unmoved at the freeze) with the dual reading
   filed for the tier-0 lead citations; Independence carries the four
   isolation facts as command output plus the disclosed commissioner arrival
   `A404A1EC` (priority 8, procedural pin-resolution only — no claim
   content; graded by the commissioner). Verdict word spelled in full.
2. **Verdict evidence re-runs fresh.** `verify_lot2.py` re-run into
   `tmp/audit/verify_lot2.audit.out`: byte-identical to the report's quoted
   output (`diff` clean), tail `checks=11 failures=0`,
   `LOT2_REPRODUCTION_VERDICT=refuted-as-stated`.
3. **All three decisive refutation targets exist in the frozen bytes as
   cited.** (i) `_index.md` Consequences block asserts
   `E_w(N)→∞ ⟹ DIV*(w)`; the counterexample word `∏ 1^i 0^(2i+2)` was
   re-derived at this seat (E is a running window max forced up by the `1^i`
   runs; H collapses through `(1/2)(3/8)^i` at block ends) — the implication
   is false. (ii) The H1 ceiling block says "**exactly** when
   `3d_{i+1} < 5d_i + 2`" while the page's own EXTREMAL
   (`d_{i+1} = ⌊(5d_i+2)/3⌋`, "anchor drops in {0,1,2}, all anchors pd")
   carries equality transitions — strict `<` is sufficient, not necessary.
   (iii) `fhi_main.py` labels rows `least_good_q` while scanning ≤ 250 below
   a heuristic start; audit leg `tmp/audit/audit_least_q.py` called the
   FROZEN driver's own `full_language_and_height` at the verifier's smaller
   q values: q = 4/15/27/63 all pass at K = 4/5/6/7 against frozen printed
   73/658/2172/5968, and the control q=3 at K=4 fails richness —
   `AUDIT_LEAST_Q=refutation-confirmed` on the frozen test itself, so the
   refutation cannot be a verifier-test artifact.
4. **No report-killers.** No claimed-but-unexhibited attack (all decisive
   attacks print their witnesses); no tautological leg (every leg names a
   concrete failing input; the harness's flagged divisions all operate on
   `Fraction`-initialized state — `h = Fraction(1)`, `y = Fraction(1)` — and
   the `1e-8` extremal threshold is `Fraction(1, 10**8)`). The float-verdict
   finding against the frozen probes is accurate at both cited files
   (`slope_floor_probe.py:170-174` float in the 19/10 tail predicate;
   `vacuity_probe.py:238,252` float slopes in V7/mutation predicates).
5. **The mid-run harness change (32→40 recurrence terms) that moved
   `unresolved`→`refuted-as-stated`** extended a convergence depth for the
   extremal-ratio leg; the decisive refutation legs (R3/R4/R6) are
   independent of it, and the change is disclosed in the execute record.
6. **RECORD.md** is stamped 84.1 and points at the verdict section and both
   harness legs.

No REFUTED-label correction is owed: the report's labels match what its
evidence supports (it claims a whole-page refutation and separately states
that the core exclusion theorem survived its attacks; both statements are
what the artifacts show). This SURVIVED verdict says "not refuted by this
pass", never "verified"; the pass earns no tier.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — the corpus surface outside the excluded memory wiki
and node tree is untouched, exactly as a verify steward's must be), recorded
after all writes. Exact command run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_chain/.fractal/main.collatz.verify_fence_chain" && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_chain/.fractal/main.collatz.verify_fence_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_chain/.fractal/main.collatz.verify_fence_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```

## 84.2 — lot 1 verification report (docket close)

**Model:** Claude Fable 5 (claude-fable-5, attached AUDIT seat)
**Timestamp:** 2026-07-31T06:53:43Z
**Iteration:** 84.2
**Central product:** the lot-1 verdict-bearing report at
`.fractal/main.collatz.verify_fence_chain/REPORT.md` (sections `Lot 1 — (a)`
through `Lot 1 — Independence`, plus the rewritten `## Cross-lot composition`
and docket-level header), verdict **refuted-as-stated** (pinned lot: evidence
and reproducibility surface), with the analytic schedule-family theorem
explicitly recorded as surviving the mathematical attack
(`LOT1_MATHEMATICAL_ATTACK_VERDICT=refutation-failed`), carried by
`harness/lot1/mutation_teeth.py` (refutation leg) and
`harness/lot1/verify_lot1.py` (disjoint reproduction).

**Verdict: SURVIVED** — not refuted by this pass.

Reasons, each re-checked from disk/output in `tmp/audit/84.2/`:

1. **Contract complete.** `## Lot 1 — pending` stub gone; (a) whole-statement
   restatement carries all three Π inventory fences, the memberwise-vs-uniform
   constant split, the no-parameter-uniform-firing-depth disclaimer, the
   residual fences, and the rung labels; (b) all 8 canonical modes + all 8
   named patterns + both pointed-home disciplines, not-applicable filed as
   verdicts; (c) Lemmas A–E family uniformity re-derived one by one plus
   height/DIV*/H1 and exclusion/injectivity; (d) attacks exhibited with
   printed output and exact rerun commands, harness SHA-256 digests matching
   the files on disk; (e) live-ledger read at parent `5b452fa9`, base unmoved
   at the freeze, the literal-citation vs local-proof dual reading filed, the
   corrected cap law checked against its pinned carrier
   `band_to_digit_transfer`; Independence carries the four 84.2 isolation
   facts as command output. Verdict words spelled in full throughout.
2. **Verdict evidence re-runs fresh.** `verify_lot1.py` re-run into
   `tmp/audit/84.2/verify_lot1.audit.out`: byte-identical to
   `tmp/execute/lot1_reproduction.out` (`diff` clean), tail `checks_failed=0`
   / `LOT1_MATHEMATICAL_ATTACK_VERDICT=refutation-failed`. `mutation_teeth.py`
   re-run with a fresh work dir into `tmp/audit/84.2/mutation_teeth.audit.out`:
   output matches the report's quoted block exactly — four ordinary mutations
   each fire (returncode 1 + printed first FAIL), the b+5-capped schedule
   mutation stays silent (returncode 0, json PASS, 102 checks, zero FAIL
   lines), ending `caught_mutations=4 silent_clause_mutations=1
   audit_failures=0` / `MUTATION_TEETH=refutation-confirmed` /
   `LOT1_FROZEN_EVIDENCE_VERDICT=refuted-as-stated`.
3. **The decisive refutation is confirmed at this seat on an independent code
   path.** A fresh extraction of the frozen driver
   (`git show e6870cdc:...family_certificate.py`) was capped at `b+5` by this
   auditor's own single-anchor replacement script (unique-anchor asserted,
   never the verifier's harness) at `tmp/audit/84.2/own_cap/`: run printed
   zero FAIL lines, tail `checks=102 failures=0`, JSON `result=PASS`. The
   frozen bytes carry the refuted coverage claims exactly as cited: the row
   named `D_i nondecreasing and unbounded on certificate` (predicate:
   prefix-nondecreasing AND last>first — satisfied by any capped schedule)
   and `H1 driver h_i > D_i/2-8 (divergent schedule lower envelope)`
   (predicate: finite inequalities plus one i=10^6 comparison — also
   satisfied); docstring line 4 names `FAMILY_THEOREM.md` and the scoped
   `git ls-tree -r e6870cdc` probe, re-run fresh, printed 0 matches.
4. **No report-killers.** Every decisive attack exhibits its witness (the
   silent-mutation printed line, the empty filename match); no tautological
   leg — the mutation harness's silent-mutation clause fails loud (printed
   `FAIL SILENT MUTATION`, audit_failures>0, exit 1) if the frozen driver had
   caught the bounded schedule, and every independent leg prints the input
   that would fail it; AST scan of both harnesses: zero float constants, zero
   numeric true divisions (the one flagged node is a pathlib join at
   mutation_teeth.py:58).
5. **Fenced-surface deviation noted, accepted as truth-preserving.** EXECUTE
   edited ~10 single lines inside lot-2 report sections — solely re-pointing
   artifact paths to `tmp/execute/prev/84.1_lot2/` after the mandated
   archiving of 84.1 scratch (archived files verified present); no lot-2
   verdict, quote, or restatement text changed. Disclosed in the execute
   record; not a finding.
6. **RECORD.md** is stamped 84.2, carries both verdicts, and points at the
   lot-1 verdict section, both lot-1 harness legs, and the execution ledger.

No REFUTED-label correction is owed: the report's labels say exactly what the
artifacts show — the pinned lot is refuted on its evidence/reproducibility
surface while the analytic family theorem survived this pass's mathematical
attacks; neither statement is promoted. This SURVIVED verdict says "not
refuted by this pass", never "verified"; the pass earns no tier.

**Audited-state fingerprint:** `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391`
(the empty-input hash — the corpus surface outside the excluded memory wiki
and node tree is untouched, exactly as a verify steward's must be), recorded
after all writes. Exact command run:

```bash
export NODE_DIR="/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_chain/.fractal/main.collatz.verify_fence_chain" && cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_chain/.fractal/main.collatz.verify_fence_chain/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_fence_chain/.fractal/main.collatz.verify_fence_chain/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
