---
name: audits
desc: |
  The attached AUDIT seat's verdict ledger: one entry per iteration on the
  iteration's central product, landed before COMMIT consumes it.
created: 2026-07-31T19:12:14Z
updated: 2026-07-31T19:12:14Z
---

# audits

## 115.1 — L601 whole-statement fidelity re-audit report

Model stamp: Claude Fable 5 (`claude-fable-5`), attached AUDIT seat.
Timestamp: Fri Jul 31 19:11:11 UTC 2026.
Iteration: `115.1`.
Central product: `REPORT.md` (node dir) — the verdict-bearing L601 fidelity
re-audit, verdict `fidelity-defect`, with harness `report_checks/` (7 legs).

**Verdict: REFUTED** — scoped to the report's Independence/header reporting
surfaces; the mathematical core survived this pass in full.

What survived (all re-run fresh under `tmp/audit/`, judged by printed output
produced at AUDIT): `check_pin_bytes.sh` PASS; `check_repair_delta.sh` PASS
(old false sentence 0 at pin; continuum disclosure counts Statement=0,
Fidelity=1, card=0); `check_quote_location.sh` classification PASS and
`--require-located` FAIL(1) with `WB_FAMILY_SOURCE_MATCH_COUNT=0`,
`CONTINUUM_SOURCE_MATCH_COUNT=0` — the finding reproduces;
`check_cylinder_numerics.py` PASS with `--inject-parity-after` failing at
`seed=1 N=1: 4 != 1`; `check_pdfree_family.py` PASS with `--growth-base 1`
failing; `check_h1_not_divstar.py` PASS with `--zero-multiplier 7` failing
(`18 <= 19`) — every load-bearing leg has an exhibited failing input, none is
decoration. The three cited byte ranges were read directly from the pin and
match the report (`Statement.lean:31-41` vacuity-only, `Fidelity.lean:150-157`
boundary pin citing "the fidelity report's `w_b` family",
`_index.md:190-198` card note without the continuum materiality). An
independent broader source hunt (case-insensitive `w_b|fidelity
report|continuum` over the claim-page tree incl. `evidence/verify/`, the four
Lean modules, the L527 math directory, and `helm/` at the pin) confirmed no
source for the `w_b` family or the continuum-stratum ruling exists in
sanctioned pinned paths — the L527 lead pages' continuum families are
different objects with no pd-free stratum claim. Dependency table verified
against the live ledger at audit time (parent tip `02cb3887`, merge-base
still `7840f2ce`): L260/L261/L315 tier 2, L379/L577 tier 1, L527/L529 open,
L601 tier 0 — as tabled. RECORD.md points at the verdict section; verdict
words spelled in full throughout.

The defect (why REFUTED): three reporting-surface statements the evidence
does not support, all in the report's own custody/contract surfaces:
1. Independence §1 asserted "the commissioning parent confirmed that the
   mission pin above governs this docket" — FALSE: the inbox printed 0 total
   for the entire run, the seal admits only KILL/STOP, and the seed-defect
   radio `4E58118B` has zero replies; the pin resolution rests on the seed's
   own custody clause, not on any confirmation.
2. Independence §4 recorded "Verify subscriptions printed `[]`" without the
   required check record: PREPARE found TWO auto-wired subscriptions
   (`main.collatz` public + outbox, created at node init) and removed both
   before any feed read, zero messages consumed; and "the explicitly
   sanctioned pinned correspondence paths were used" — the seed named none
   and none were read.
3. The header block omitted the branch (`main.collatz`) the report contract
   requires beside vehicle, pin, and paths.

CORRECTION EXTENSION: all three corrected in place in `REPORT.md` at this
AUDIT (label pen only — no check, verdict, or mathematical content touched):
Independence §1 now states the outbound radio `4E58118B` with no reply
received or required and the custody-clause basis; Independence §4 now
records the two removed auto-wired subscriptions with zero-consumption
forensics, the zero-total inbox, both outbound sends (`4E58118B`,
`5A65306F`), and that no correspondence paths were named or read; the header
block now names the branch. The report's `fidelity-defect` verdict, all six
docket checks, the checklist verdicts, and the harness stand as filed —
nothing further to repair on this product beyond the corrections above; the
next PLAN's business is completion (COMMIT gates, announce, finish), noting
EXECUTE's parked gate blocker (pre-existing L528 wiki-index staleness,
radioed as `5A65306F`).

Audited-state fingerprint (run after all writes, command text exact):
```bash
cd "$(git rev-parse --show-toplevel)" &&
{ git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l601_fidelity2/.fractal/main.collatz.verify_l601_fidelity2/memory" ":(exclude)${NODE_DIR%/*}";
  git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.verify_l601_fidelity2/.fractal/main.collatz.verify_l601_fidelity2/memory" ":(exclude)${NODE_DIR%/*}" \
    | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
```
Run with `NODE_DIR=".fractal/main.collatz.verify_l601_fidelity2/x"` so that
`${NODE_DIR%/*}` resolves to the node directory.
Token: `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-stream hash: the
tracked project diff and untracked project files outside memory and the node
tree are both empty — the corpus claim-bearing surface is untouched).
