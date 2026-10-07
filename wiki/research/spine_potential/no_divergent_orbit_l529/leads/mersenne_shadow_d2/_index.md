---
name: research/spine_potential/no_divergent_orbit_l529/leads/mersenne_shadow_d2
desc: |
  Open lead on the bounded-depth cell at its first open depth: a
  depth-2 divergent orbit exactly shadows the negative
  Catalan-degenerate cycle -5 at climbing density >= 0.7095 forever
  -- exact dictionary (r climbing blocks iff x = -5 mod 2^(3r+1)),
  self-liquidating exit law, top-boundary cap. Open question: the
  shadow-scale bridge; a periodic enemy shows density alone does
  not force growing shadow scales.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T18:20:00Z
updated: 2026-10-07T20:54:52Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/mersenne_shadow_d2

[[research/spine_potential/no_divergent_orbit_l529/leads/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/mersenne_shadow_d2/evidence/_index|evidence/]]: Exhaustive exact check of the Mersenne-shadow dictionary at
modulus 2^(3r+1) and the self-liquidating exit law over all
positive odd integers below the bound, with both neighboring
modulus constants refuted.

***

**Status: open.** Tier 0 throughout.

**The reduction.** On the
[[research/spine_potential/no_divergent_orbit_l529/routes/three_cell_partition/_index|three-cell partition]]'s
bounded-depth cell, depth 1 is closed (L542(c)); depth 2 is the first open
case. There the only climbing block is `(t,g) = (2,1)` (+0.1699 bits per 3
steps against −0.4150 for the cheapest non-climbing block), so a depth-2
divergent orbit needs climbing-block density `>= 0.7095` (exactly
`(2−L3)/((2L3−3)+(2−L3))`, `L3 = log2 3`) at every scale forever, against
the natural share 1/6. The shadow dictionary is exact: **at least `r`
consecutive climbing blocks from `x` iff `x ≡ −5 (mod 2^{3r+1})`** —
equivalently the maximal initial run is `max(0, floor((v2(x+5)−1)/3))` —
verified exhaustively over all 8,388,608 positive odd `x < 2^24` with zero
failures and both neighboring constants refuted (x=3 kills `c=0`, x=11
kills `c=2`). Exit of a full stretch maps `2^{3L}s − 5 ↦ 9^L s − 5`
exactly: pure stretching is self-liquidating (an all-climbing orbit forces
`x = −5`, not positive), and a stretch of `r` blocks forces
`x >= 2^{3r+1} − 5`, the top-boundary cap `r <= log2(x)/3 + O(1)` — the
nonlocal archimedean input named as the recorded reopening condition on
the saturation-defect ground. The shadow target −5 is L45(iv)'s witness
and is an integer precisely because its cell denominator is the Catalan
unit `2^3 − 3^2 = −1`; the structure degrades at depth 3 (denominator −11)
and beyond.

**The open question (the bridge), with its enemy.** The recharge demand —
fresh Mersenne windows recurring in ×9-manufactured digits at density
0.7095 — does NOT follow from the density demand alone: the exact periodic
block word `(CCCN)^∞` (`C=(2,1)`, `N=(1,1)`) has climbing density
`3/4 > 0.7095` and positive drift `2187/2048 > 1` while its shadow scale
stays bounded (`v2(x+5)` cycles `10,7,4,1`; realizer `−3767/139`; positive
integer residues reproduce any finite number of periods — verified through
20). So the bridge "positive divergent depth-2 orbit with high climbing
density has unbounded `v2(x+5)`" must consume divergence and positivity,
not word statistics — without it the recharge target is a finite-word
statistic behind the ghost fence. A proposed collar import is dead: the
collar inequality `16·bitlen(m̃)·bitlen(d)² <= d` is empty at bounded `d`
(zero hits among 1,048,576 climbing states; at x=11 it reads 64 <= 2) —
bounded depth shrinks the collar rather than entering it.

**What the dictionary is for meanwhile.** It is the universal test bench
for the bounded-depth cell at depth 2: any instrument claiming that cell
must in particular decide this one rational shadow point, and the demand is
quantitative (0.7095 vs 1/6, a factor about 4.26 above natural at every scale —
outside every almost-sure regime).

**Sign-site.** R (0.17 bits/block growth) against Z_2 (3 bits/block shadow
agreement); the transfer is the hop congruence
`3^t m ≡ 1 − 2^g (mod 2^{g+t'})` at `t <= 2`; the +1 enters as the carry
making −5 integral at the Catalan unit and as the −1 inside
`g = v2(3^t m − 1)`. The constant-stride ghost has no mantissa stream;
every clause here reads it.
