---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count
desc: |
  Open lead: published subgroup-interval counts bound the
  NUMBER of small coset elements, so the windowed bound restates
  equivalently as discrete-log avoidance -- the dlogs of the few
  small elements avoid the wall-relevant windows. Relocates the
  mystery from minimum size to dlog position. Tier-0 lead
  material, not probed here; the probed copy with its evidence is on
  L419's ladder (L419 itself is refuted-as-written terrain:
  citable, never relied on).
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-26T07:37:13Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

***

**Status: open.** Published counts
(statement shapes verified against the literature; exponents to be
recomputed before leaning):
[[../library/garaev_2018_steklov/_index|Garaev]] and Cilleruelo-Garaev subgroup-interval estimates,
Bourgain-Konyagin-Shparlinski multiplicative translates in residue
rings, Heath-Brown-Konyagin via Stepanov's method, Shkredov energy
refinements -- upper bounds on the number of coset elements below y,
nontrivial once the order of 2 mod D is a power of D (author-recorded
at computed rungs: ord ~ D^0.84 and D^0.90, subgroup index 4). Staleness
caution: this copy says "exponents to be recomputed" while the L419
twin says "no longer provisional"; the print fixes the exponents 1/2,
1/2, 3/8, 1/8 as the L419 twin has them.

**Pre-probe copy.** This copy predates the lead's bridge-cost
probe: the live probed material — the transcribed anchor, the named
obligations (DL-DOMAIN, DL-POSITION, DL-ANCHOR), the (PRUNE)
incidence sieve with its census, and the evidence leg — is
[[research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/_index|the probed copy]],
and any use of this lead reads that probed material, never this one. Its
host claim L419 is refuted-as-written terrain: citable, never relied on —
the probed copy is consumed as the lead's own record, and nothing
taken from it consumes L419's claim surface.

**The reformulation (equivalent).** Given |C ∩ [1, y]| <= E, the
windowed statement becomes: the window violates the bound only if the
base-2 discrete log of one of at most E small elements lands in it --
**windowed repulsion = dlog avoidance of a short list**. The pinned
(19,12) picture is the worked case: one small element, dlog
period-deep, anchored window clean. The surviving pooled null is the
statistical version; the pointwise avoidance clause is the missing
object, relocated to where
[[research/g2_divergence/coset_minimum_reduction_l568/leads/window_zone_localization/_index|window_zone_localization]]
shows it lives.

**Escape statement (Fourier fence).** Stepanov and energy methods are
polynomial-method and divisor-counting arguments, not the
completion/moment detour the fence closes; equidistributing the dlogs
themselves by character sums is terrain the Fourier fence closes and is not
proposed --
the avoidance clause stays the honest residual.

**Bridge obligation.** Per-rung certified order/index data (order
lower bounds are free; index caps need factoring -- data-starved past
the factoring wall, a stated limitation) plus a genuinely new
zero-density statement for dlogs in short anchored windows.
**Upgrade:** persistent index caps make E explicit. **Kill:** if
ord/D^theta degrades along rungs, the counts trivialize.

**Sign-site.** Thinner than the transport routes but placeable: the
counted objects are the run-closing carry artifacts of the digit
ledger at the conductor.
