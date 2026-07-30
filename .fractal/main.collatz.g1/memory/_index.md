---
name: memory
desc: |
  The G1 front's node memory: the audit ledger, the working frontier
  state, and orientation-event records.
tags: []
sources: []
created: 2026-07-29T10:55:15Z
updated: 2026-07-30T09:19:56Z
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

[[verify_docket_3|verify_docket_3]]: The staged commissioning spec for this front's third pooled verify
steward (verify_tape_pair): rows L600 -> L601 -> L599 in dependency
order, dip coset lemmas as spare capacity, freeze procedure, cap,
and profile. Status: DEFERRED TO MANAGE 3.7 — priced at PLAN 3.6
($150), commissioning interrupted by the 3.6 step deaths; the
freeze pin is the 3.6 COMMIT (the mints are on that commit). Not
silently droppable: if the steward never spawns, this debt files
on each row's roadmap at the finish gate.

[[verify_docket_4|verify_docket_4]]: The staged commissioning spec for this front's fourth pooled verify
steward (verify_spine_pass): the repaired spine rows
L577 -> L578 -> L579 -> L580 -> L428 in dependency order, the
re-verification debt carried since the docket-#1 repairs. Gates
hanging on it: L594's tier-1 assertion (survived verification,
conditional on L579(iv)/L577 ground). Carries the L577(C)/(D) root
tripwire term. Priced at PLAN 3.7 ($150); freeze pin = the 3.7
mid-iteration freeze commit (set at commissioning).

***

***

The node knowledge store: audits (the verdict ledger), frontier (the
working state the next PLAN opens on), orientation_events (anomaly log,
pruned in place).
