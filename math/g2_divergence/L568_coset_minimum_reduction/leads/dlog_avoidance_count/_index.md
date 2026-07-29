---
name: g2_divergence/L568_coset_minimum_reduction/leads/dlog_avoidance_count
desc: |
  Open lead: published subgroup-interval counts bound the
  NUMBER of small coset elements, so the windowed bound restates
  equivalently as discrete-log avoidance -- the dlogs of the few
  small elements avoid the wall-relevant windows. Relocates the
  mystery from minimum size to dlog position. Tier-0 lead
  material, not probed; adoption reads the probed copy on L419's
  ladder.
tags: []
sources: []
status: open
created: 2026-07-26T07:37:13Z
updated: 2026-07-26T07:40:35Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/dlog_avoidance_count

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

***

**Status: open.** Published counts
(statement shapes verified against the literature; exponents to be
recomputed before leaning):
Garaev and Cilleruelo-Garaev subgroup-interval estimates,
Bourgain-Konyagin-Shparlinski multiplicative translates in residue
rings, Heath-Brown-Konyagin via Stepanov's method, Shkredov energy
refinements -- upper bounds on the number of coset elements below y,
nontrivial once the order of 2 mod D is a power of D (author-recorded
at computed rungs: ord ~ D^0.84 and D^0.90, subgroup index 4).

**Pre-probe copy.** This copy predates the lead's bridge-pricing
probe: the probed copy, with its transcribed anchor, named
obligations (DL-DOMAIN, DL-POSITION, DL-ANCHOR), and evidence leg,
rides L419's ladder at
[[g2_divergence/L419_coset_minimum_reduction/leads/dlog_avoidance_count/_index|L419's copy]],
and adoption reads the probed copy, never this one.

**The reformulation (equivalent).** Given |C ∩ [1, y]| <= E, the
windowed statement becomes: the window violates the bound only if the
base-2 discrete log of one of at most E small elements lands in it --
**windowed repulsion = dlog avoidance of a short list**. The pinned
(19,12) picture is the worked case: one small element, dlog
period-deep, anchored window clean. The surviving pooled null is the
statistical version; the pointwise avoidance clause is the missing
object, relocated to where
[[g2_divergence/L568_coset_minimum_reduction/leads/window_zone_localization/_index|window_zone_localization]]
shows it lives.

**Escape statement (Fourier fence).** Stepanov and energy methods are
polynomial-method and divisor-counting arguments, not the
completion/moment detour the fence prices; equidistributing the dlogs
themselves by character sums IS priced terrain and is not proposed --
the avoidance clause stays the honest residual.

**Bridge obligation.** Per-rung certified order/index data (order
lower bounds are free; index caps need factoring -- data-starved past
the factoring wall, priced honestly) plus a genuinely new
zero-density statement for dlogs in short anchored windows.
**Upgrade:** persistent index caps make E explicit. **Kill:** if
ord/D^theta degrades along rungs, the counts trivialize.

**Sign-site.** Thinner than the transport routes but placeable: the
counted objects are the run-closing carry artifacts of the digit
ledger at the conductor.
