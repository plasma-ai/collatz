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
  closing the spray residual needs ~(2+eps) log2 j bits per entry.
tags: []
sources: []
status: walled
created: 2026-07-23T23:30:00Z
updated: 2026-09-05T00:54:50Z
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
modulus with density EXACTLY 4/9 of block odds (complete
mod-24-by-band-cell derivation in the source's fence record;
reachability: entry-reachable iff coprime to 3). The pinning
exponent is therefore log2(9/4) = 1.17 bits, CONSTANT in j (census
flat to j = 20-22, and in-vivo realized extra pinning of dwell-1
landings statistically zero). The impossibility layer: any slot set
that is a union of residue classes at bounded modulus has density
bounded below by a constant, hence never o(1/j^2) -- while closing
the spray residual by entry-charged occupancy-blind pricing needs
about (2+eps) log2 j pinning bits per entry. The deficit is
positive on the bounded-gap band at every scale: the mechanism
cannot close, structurally, not merely at census depth. This is the
quantitative form of the qualitative blocker already recorded on
the program (dwell-1 runs are invisible to word pinning).

**The boundary of the wall.** Occupancy-BLIND counting is what is
walled. Mechanisms that read the orbit's own occupancy (the
self-referential coupling carried on L325's program door) or that
chain consecutive entries (joint pinning across runs) are outside
this wall and remain open approaches.
