---
name: research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/dwell_one_entry_pinning
desc: |
  Walled door: extend L329(c)'s residue pinning to dwell-1 runs
  (empty internal word, E_min(1) = 0 -- the law prices nothing at
  L = 1). Walled by an exact census-plus-derivation fence: the
  dwell-1 entry-slot set has density EXACTLY 4/9 of block odds
  (complete mod-24 x band-cell derivation), pinning exponent
  log2(9/4) CONSTANT in j; slot sets are unions of residue classes
  at bounded modulus and can never have density o(1/j^2), while
  closing the spray residual needs more than 2 log2 j bits per entry.
tags: []
sources: []
status: walled
created: 2026-07-23T23:30:00Z
updated: 2026-10-07T21:06:34Z
---

# research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/dwell_one_entry_pinning

[[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/_index|..]]

***

**Status: walled.**

**The approach.** The run-count law L329(c) is empty at L = 1: a
dwell-1 run has no internal letters, E_min(1) = 0, so word pinning
prices nothing -- and dwell-1 runs are exactly where non-summable
occupancy can hide (the spray residual; see the
spray_chain_pinning program door on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]]).
The hope: dwell-1 ENTRIES are still arithmetically special (their
one visible step must exit the block), so perhaps their slot set
within B_j is thin -- extra pinning bits growing with j, closing the
entry-count gap by occupancy-blind counting.

**The wall (an exact fence, derivation plus census).** The dwell-1
entry-slot set of B_j is a union of residue classes at BOUNDED
modulus with density EXACTLY 4/9 of block odds. The derivation is
mod 24 by band cell: an odd x in B_j is entry-reachable iff 3 does
not divide x (its Syracuse preimages are then unbounded, so some lie
outside B_j), and by L329(a) its one step leaves B_j iff x == 1
(mod 4) on the low band x <= b_j (a third of the block) or
x != 1 (mod 8) on the high band x > b_j (two thirds), giving density
(2/3)(1/3 * 1/2 + 2/3 * 3/4) = 4/9; per block the count is within
O(1) of 4/9 of the 2^{j-1} odds. The pinning exponent is therefore
log2(9/4) = 1.17 bits, CONSTANT in j (author-recorded, with no
census record retained in this corpus: census flat to j = 20-22, and
in-vivo realized extra pinning of dwell-1 landings statistically
zero). The impossibility layer: any nonempty slot set that is a
union of residue classes at bounded modulus has density bounded
below by a constant, hence never o(1/j^2) -- while closing the
spray residual by entry-charged occupancy-blind pricing at the
sufficient shape R_j = O(2^j/(j^2 (log j)^{1+eps})) needs about
2 log2 j + (1+eps) log2 log j pinning bits per entry. The deficit is
positive on the bounded-gap band at every scale: the mechanism
cannot close, structurally, not merely at census depth. This
quantifies why dwell-1 runs are invisible to word pinning.

**The boundary of the wall.** Occupancy-BLIND counting is what is
walled. Mechanisms that read the orbit's own occupancy, or that
chain consecutive entries (joint pinning across runs, the
contraction question of the
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
door), are outside this wall and remain open approaches. The floor
itself holds through the Garcia-Tal import
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0);
this wall concerns only the internal floor program's own route.
