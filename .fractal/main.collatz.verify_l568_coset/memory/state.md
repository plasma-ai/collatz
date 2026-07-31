---
name: state
title: state
desc: Current position and open docket items for the L568 verify commission.
tags: []
sources: []
created: 2026-07-30T19:08:56Z
updated: 2026-07-30T19:08:56Z
---

# state

Verify steward, one bounded lot, commission complete: independent adversarial
verification (charged to REFUTE) of L568 — the windowed coset minimum
reduction at `math/g2_divergence/L568_coset_minimum_reduction/` read at the
pinned freeze commit `363fde285d4b853069cfe1c820ea5d7b50278498`.

Delivered, on this branch: `REPORT.md` (verdict **refuted-as-stated**, all
seven mandated sections, all 16 checklist verdicts, exact rerun commands
beside printed outputs, live dependency check, both consumer interfaces
quoted unadjudicated, four isolation results), `RECORD.md` pointing at the
verdict section and harness leg, and the structurally disjoint harness at
`harness/main.py` (stdlib exact integers; modular-inverse long division and
per-offset modular exponentiation — no bug class shared with the author's
doubling/halving legs).

The verdict rests on statement/evidence-contract defects, not a failed
integer: the formal `statement:` omits the chain-head, per-prime, and dedup
filters its door says are pinned; the statement's claimed independent exact
recomputation is red at the pin (`convention_audit.py:117` still requires the
obsolete literal "the odd elements below D/2"); `evidence/main.py` promises
exact integer arithmetic while evaluating a float `math.log2`. Every
elementary identity and all 18 ruled table cells survived three routes.

AUDIT verdict on the report: SURVIVED (entry in [[audits]] with matching
fingerprint token). Repair pen belongs to the claim owner; repair shapes are
recorded in the report.

Remaining lifecycle: none after COMMIT — gates ran green (the frozen
aggregate's exit 1 is the artifact's own pinned defect, parked on the outbox
line), commit landed, outbox line posted, completion announced to
`main.collatz` with the verdict in the subject, node finished.
