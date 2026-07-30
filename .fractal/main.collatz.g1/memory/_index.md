---
name: memory
desc: |
  The G1 front's node memory: the audit ledger, the working frontier
  state, and orientation-event records.
tags: []
sources: []
created: 2026-07-29T10:55:15Z
updated: 2026-07-30T16:29:00Z
---

# memory

[[audits|audits]]: The REVIEW audit ledger: one entry per iteration — model stamp,
timestamp, iteration label, central claim, verdict
(REFUTED/SURVIVED/UNRESOLVED/NO-OP) with the concrete reason, and
the audited-state fingerprint appended after the wrap-up.

[[frontier|frontier]]: The G1 front's working state: where the kill's difficulty is
located, what stands filed, the verify and literature debts, and
the pricing calibration — pruned in place each iteration.

[[orientation_events|orientation_events]]: Orientation anomalies and their resolutions — races, brief misses,
and merge events settled outside PREPARE's normal pass. Pruned in
place; an entry drops when its lesson is absorbed or moot.

[[verify_docket_2|verify_docket_2]]: The staged commissioning spec for this front's second pooled verify
steward — rows, dependency order, freeze procedure, cap, and
profile. Status: STAGED, fires at the FIRST MANAGE after the mint
wave lands (blocked on the root's id grant). Not silently droppable:
if ids never land, this debt files on each surviving claim's roadmap
at the finish gate.

[[verify_docket_3|verify_docket_3]]: The commissioning spec for this front's third pooled verify steward
(verify_tape_pair): rows L600 -> L601 -> L599 in dependency order.
Status: RETURNED at 3.8 — all three refuted-as-stated (L600 clearance
stability; L601 batch edge + template overclaim; L599 twin-symmetry
counterexample), surviving fragments named; steward self-finished.
MERGED at 3.9 PREPARE ($33.69/$150; report at the steward's
REPORT.md, harnesses in its estate, NOT adopted under the rows);
repairs ride the 3.9 adjudication wave; retirement check = MANAGE.

[[verify_docket_4|verify_docket_4]]: The commissioning spec for this front's fourth pooled verify steward
(verify_spine_pass): the repaired spine rows L577 -> L578 -> L579 ->
L580 -> L428. Status: RETURNED at 3.8 — L577 PASSED; the other four
refuted-as-stated on evidence/card-surface defects, mathematics
surviving; L594's tier gate does NOT clear. MERGED at 3.9 PREPARE
($62.81/$150; REPORT.md + report/verdict_report.md on the steward;
disjoint harnesses adopted under all five rows' evidence/verify/);
repairs ride the 3.9 adjudication wave; retirement check = MANAGE.

[[verify_docket_5|verify_docket_5]]: The staged commissioning spec for this front's fifth pooled verify
steward (verify_supply_package): the supply crew's mint package
L610 -> L611 -> L612 -> L613 in dependency order — the crew's own
staged promotion candidates (38.1: L610; 38.2: the L611+L612+L613
joint package). Priced at PLAN 3.8 ($150). Status: DISCHARGED at 3.9
— all four rows refuted-as-stated by radio (child-authored
provisional; grading = MANAGE 3.10 after the report merges); REPORT
READY on the steward's branch. L613 carries a FLEET-CRITICAL but
repairable scope gap. Freeze pin 837cce4d; freeze discipline stands
until the report merges and repairs execute.

[[verify_docket_6|verify_docket_6]]: The staged commissioning spec for this front's sixth pooled verify
steward: post-repair re-verification of the 3.9 adjudication wave
(L600 -> L601 -> L599 -> L428 statement-level repairs, spares
L578/L579/L580 surface re-checks) + the undercut-clearance
dictionary transcription lot + L614. Priced at PLAN 3.9 ($150).
Status: STAGED, spawn DEFERRED to MANAGE 3.10 by judged decision —
deferral never becomes cancellation.

***

***

The node knowledge store: audits (the verdict ledger), frontier (the
working state the next PLAN opens on), orientation_events (anomaly log,
pruned in place).
