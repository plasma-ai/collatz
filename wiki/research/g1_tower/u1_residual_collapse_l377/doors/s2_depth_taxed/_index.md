---
name: research/g1_tower/u1_residual_collapse_l377/doors/s2_depth_taxed
desc: |
  Open approach: kill the depth-taxed census rows (307 at the 2^71
  floor) — each realizable only from a start anchor of forced depth
  d_A > tax, i.e. x_0 >= 2^{1+tax} - 1 with taxes up to ~O bits — by
  showing such deep anchors are unreachable, or by any orbit-value
  ceiling 2^{71+tax}.
tags: []
sources: []
status: open
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T22:30:45Z
---

# research/g1_tower/u1_residual_collapse_l377/doors/s2_depth_taxed

[[research/g1_tower/u1_residual_collapse_l377/doors/_index|..]]

***

**The question.** A depth-taxed row (E_min > E_nat) forces any
realization to start at an anchor congruent to -1 mod 2^{tax+1} with
tax = E_min - E_nat (start depth d_A > tax and x_0 >= 2^{1+tax} - 1)
— for the worked row O = 85,231,069,331 the tax is 10,960,349,601
bits, a ~10-billion-bit start anchor. These rows die against any
orbit-value ceiling 2^{71+tax}; unconditionally they stand until such
deep anchors are shown unreachable on real orbits.

**The shape of a kill.** Either a reachability obstruction for deep
anchors (the tower/atlas custody question: what feeds arrivals at
depth d grows like 2^d, and the required depths here are ~O — the
standing instrument for that question is
[[theory/g1_tower/L305_arrival_depth_atlas_ii/atlas|L305's arrival-depth
atlas page, whose preimage depth-spectrum theorem counts what feeds deep
arrivals]]), or a
dwell argument as in the s1 door but with the forced-depth head
spending the budget. LEMMA TOWER already folds any would-be
unbounded deep class into this finite per-row form (Dd <= O - 1), so
the target is a finite list, each row carrying its own tax.

**Status.** Open. Nothing here is claimed beyond the forced-depth
necessity; reachability of ~10^10-bit-deep anchors is exactly the
open question this door names. The anchor congruence reads
mod 2^{tax+1} (corrected 2026-10-07 from mod 2^{tax+2}, following
the L377 census page).
