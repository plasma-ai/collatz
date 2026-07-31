---
name: memory
desc: Durable current state and isolation record for the booking-fidelity countersign.
tags: []
sources: []
created: 2026-07-31T04:47:52Z
updated: 2026-07-31T05:52:19Z
---

# memory

[[audits|audits]]: The audit ledger — one entry per iteration's AUDIT verdict on the central product.

[[isolation|isolation]]: PREPARE isolation checks, recorded from command output rather than recollection.

[[state|state]]: Current node state — the countersign walk's position and next move.

***

This wiki holds only the node's current countersign state and its isolation
invariants; the full evidentiary record lives in `REPORT.md` and `harness/`.
