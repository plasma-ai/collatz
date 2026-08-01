---
name: state
desc: Current verified state of the digit-forcing alignment bridge commission.
tags: []
sources: []
created: 2026-08-01T00:39:05Z
updated: 2026-08-01T00:39:05Z
---

# state

The frozen commit is `402c91c37b7f9d86a5c41494dc53ab07a8dabaae`.
Isolation remains intact: no merge, no subscription, no inbox body read, and
all package reads come from `git archive` of that pin. The parent branch may
move without moving this branch's merge-base; the merge-base itself remains the
frozen commit.

Lots 1 (THEOREM A) and 2 (COROLLARY B plus the M=1 witness) are closed
`refutation-failed`. Their independent legs are `harness/lot1/reproduce.py` and
`harness/lot2/reproduce.py`, and `REPORT.md` carries both full contracts. Lot 3
is mathematically attacked and its leg exists, but its report section is the
current open work. Lots 4--6 remain for the following pass.

The exact scalar line parked for the cross-lot check is
`δ̂(t,L) = ⌊O_t log₂3⌋ − t − L , δ(t,L) = ⌊log₂Λ_t⌋ − t − L ≥ δ̂(t,L)`.
The lot-3 attack has found a zero-flanked family on which these scalars have
opposite signs; adjudication belongs in the lot-3 report section.

The frozen page explicitly consumes L577 although the seed's row-context list
omitted it. Live L577 is tier 1, unstaled, and byte-equal to pin; radio
`C1B21083` reports the seed defect. The package's L601 material is definitional
for the audited lots; no tier-0 TIF* assertion is used as a premise.
