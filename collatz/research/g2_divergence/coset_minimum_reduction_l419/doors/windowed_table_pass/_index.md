---
name: research/g2_divergence/coset_minimum_reduction_l419/doors/windowed_table_pass
desc: |
  Open door (cheapest promotion): the 18/18 windowed rung/sign
  table is author-recorded only -- one independent adversarial
  verification pass is owed before any consumer leans on the
  windowed constants; the table is the form the missing bound
  quantifies over.
tags: []
sources: []
status: open
created: 2026-07-24T12:10:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l419/doors/windowed_table_pass

[[research/g2_divergence/coset_minimum_reduction_l419/doors/_index|..]]

***

**Status: open.**

**The gap.** The reduction's full-period minima (nine rungs) were
verified within the source program, but the windowed table -- 18
rung/sign points of offset-windowed minima, the form the missing
bound actually quantifies over -- was verified only by the computation
that produced it. No independent pass ever ran. Until one does,
no consumer may lean on the windowed constants: the identity
clauses transfer (see `evidence/`), the table's numbers do not.

**Ways in.** One independent recomputation: recompute the 18 windowed rung/sign
minima independently (the window convention and the chain-dedup rule must be
taken from the statement's pinned form -- offset-windowed, chain-deduped,
per-prime, least chain heads), and file the result as an evidence leg on this
claim. This is the cheapest promotion on the whole road and it is prerequisite
work for any serious attempt on
[[research/g2_divergence/coset_minimum_reduction_l419/doors/windowed_minimum_bound/_index|windowed_minimum_bound]].
