# Countersign record

Mission: booking-fidelity countersign of g1 docket #6 lots L578, L579, and
L580 at `e6870cdc2986eeecde8f1314de3e7c2674313b85`.

## Verdict pointers

- **L578 — `countersign-defect`:**
  `REPORT.md#l578-walk` and `REPORT.md#l578-verdict`.  Structurally disjoint
  carrier:
  `harness/disjoint_reproduction.py --lot L578`; preserved output:
  `harness/runs/L578_disjoint_stdout.txt`.
- **L579 — `countersign-defect`:**
  `REPORT.md#l579-walk` and `REPORT.md#l579-verdict`.  Structurally disjoint
  carrier:
  `harness/disjoint_reproduction.py --lot L579`; preserved output:
  `harness/runs/L579_disjoint_stdout.txt`.
- **L580 — `countersign-defect`:**
  `REPORT.md#l580-walk` and `REPORT.md#l580-verdict`.  Structurally disjoint
  carrier:
  `harness/disjoint_reproduction.py --lot L580`; preserved output:
  `harness/runs/L580_disjoint_stdout.txt`.

The exact booking carrier and machine-readable verdicts are
`harness/booking_fidelity.py` and
`harness/runs/booking_fidelity_results.json`.  Fresh keeper commands are
encapsulated by `harness/keeper_rerun.sh`; their complete preserved outputs
and byte comparisons are the `L*_keeper_*` files under `harness/runs/`.

## Delivered versus open

Delivered in EXECUTE: all three complete report skeletons, each four-part
booking walk, three fresh keeper reruns, three independent exact-arithmetic
reproductions, byte-stability manifests, scoped booking diff, live dependency
check, exact defect locations and repair shapes, and the command-output
Independence record.

The EXECUTE pre-gates were freshly read: `wiki update --path=math --check`
printed `Nothing to update.`; `wiki lint --path=math` ended
`No issues found (303 notes).`; `tools reflint` printed
`No reference issues found.`; and `tools ledger --check` printed
`lemmas.md is up to date.`  Exact outputs are in `harness/runs/gates/`.

Open to the later loop seats: fresh-context AUDIT of `REPORT.md`, then the
04-COMMIT gates, commit, outbox/radio announcement, and node finish.  No
claim, ledger, wiki, or helm page was edited by this countersign seat.
