---
name: memory
desc: |
  Node memory for the G0 front (main.collatz.g0): the audit ledger,
  the current thread state (verify pool, frontier, children), and
  the burn-calibration rows PLAN prices from.
tags: []
sources: []
created: 2026-07-29T10:55:13Z
updated: 2026-08-01T13:19:51Z
---

# memory

[[audits|audits]]: The REVIEW seat's adversarial audit ledger: one entry per iteration
-- model stamp, timestamp, iteration ref, central claim, verdict
(REFUTED / SURVIVED / UNRESOLVED / NO-OP) with concrete reason, and
the audited-state fingerprint addendum.

[[calibration|calibration]]: Observed burn per seat and pricing divergences -- the rows PLAN
prices the next iteration's line items from.

[[handoff|handoff]]: The G0 front's terminal handoff (filed at the 154.3 closeout):
approaches with outcomes, exact roadblocks, coverage honesty, the
mint map, and every live thread pinned at its frontier.

[[state|state]]: The G0 front estate map of record (drained at 154.3): claims and
warranted tiers, ranked open questions with named walls, artifact
homes, priced open items, the r3 composition row, and the
post-drain standing rules.

***

The G0 front's durable brain. `audits.md` is the REVIEW seat's audit
ledger (the one sanctioned stamped surface); `state.md` is the single
present-tense where-am-I page; `calibration.md` carries the observed
step costs PLAN prices against.
