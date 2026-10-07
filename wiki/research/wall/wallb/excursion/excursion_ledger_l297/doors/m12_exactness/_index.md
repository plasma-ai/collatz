---
name: research/wall/wallb/excursion/excursion_ledger_l297/doors/m12_exactness
desc: |
  Dormant door: promote m_obs(12) = 105 from an upper bound to an
  equality. The in-budget census (E <= 26) cannot exclude a
  smaller deep end at higher letter sum; an unbounded-budget
  forward sweep over odd u < 105 (checking no u has plus-side
  forward-depth 12) decides it. The row keeps the conservative
  flag deliberately; upgrading to equality requires a committed
  evidence leg, not a rerun claim.
tags: []
sources: []
status: dormant
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T20:55:18Z
---

# research/wall/wallb/excursion/excursion_ledger_l297/doors/m12_exactness

[[research/wall/wallb/excursion/excursion_ledger_l297/doors/_index|..]]

***

**The gap.** The census pins m(l) exactly for l <= 11 by a budget
argument (a smaller deep end would be forced into the in-budget
window), but at l = 12 the same argument overruns the E <= 26 cap:
a deep end below 105 riding a letter sum above 26 is not excluded
by the committed run. The row therefore files m_obs(12) = 105 as an
upper bound on the honest flag.

**Why it stays dormant.** Exactness here moves nothing downstream:
the certified conclusion (all twelve windows empty, hence both
floors, hence B_1^+(r) = 2r for r <= 12) is independent of whether
105 is exact — the value-floor data are reported as data, and the
margin table's no-decay-trend reading survives either way: a deep
end below 105 would need E >= 27, hence u >= 2^27 (3/10)^12 > 71 by
VF2's factor cap, so the l = 12 margin would stay at or above
73/t(12) ~ 4.62, inside the table's band from ~3.20 to ~14.34. The
conservative flag was kept deliberately rather than asserting an
exactness strengthening without a committed leg; this door records
that posture and the closing move.

**What closing would take.** One committed evidence leg: a forward
sweep over odd u < 105 with no letter-budget cap, checking that no
such u has plus-side forward-depth exactly 12 (each orbit reaches 1
quickly at these sizes, so the sweep is finite and fast). If it
lands green, the flag upgrades to (exact) and the statement's
upper-bound sentence tightens — a fenced, self-contained
strengthening.
