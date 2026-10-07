---
name: research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/realizability_miss_rate
desc: |
  Dormant (demoted to sharpening-only): the integer-realizability
  miss-rate probe -- for a word class w at level m ~ L*(j), does
  the unique residue representative mod 2^{E_w} land in arc(w)?
  Each miss kills a hover candidate; any polylog miss rate closes
  hover via (f). The hover target was since closed by the
  dwell-cap theorem L343, so this door survives only as a
  sharpening/independent-route probe.
tags: []
sources: []
status: dormant
created: 2026-07-24T00:20:00Z
updated: 2026-10-07T20:48:31Z
---

# research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/realizability_miss_rate

[[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/_index|..]]

***

**Status: dormant** (target discharged elsewhere; retains
sharpening and independent-verification value only).

**The probe.** The fences on this claim are loud: arcs bound
integer realizers from ABOVE, and nothing in this claim proves any
word is integer-realized inside the block. The attack surface that
leaves open: for a word class w at level m ~ L*(j), Lemma T pins all
realizers to one residue class mod 2^{E_w}; that class has at most
one representative x_w in B_j once E_w >= j + 1. Question: when x_w
exists, does it land in arc(w)?
Every miss kills a hover candidate outright. A positive-rate miss
theorem gives an effective dwell cap D_j strictly below capacity,
and by criterion (f) ANY polylog rate (D_j <= 2^j/j^{2+eps})
closes the hover channel. Starting material is exactly this
claim's machinery: the arcs as S_m-complement intervals with exact
rational endpoints, and the census fence (0 hovers at j <= 16, max
dwell hugging L*(j) from below) -- which says the truth is
plausibly "misses are rare but caps sit just sub-threshold":
measure, don't assume.

**Why it is dormant.** The target this probe was aimed at -- the hover residual
(H) -- is CLOSED by the dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]] (dwell_j <= 2 L*(j) - 1
on distinct-values orbits off eventual periodicity), which routes through
residue/suffix composition and fires criterion (f) directly. With (H)
discharged, this door demotes to sharpening-only: a miss-rate theorem would
sharpen the dwell-cap constant and provide an independent second route to the
same kill, but it no longer gates the program. The live program residual is the
spray count, carried on
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|spray_chain_pinning]]
-- note (c) here is structurally blind to it (dwell-1 runs carry an empty word,
E_min(1) = 0).

**If reopened.** The
[[research/g2_divergence/div/circle_pinning_run_count_law_l335/doors/eim_direct_hover_cap/_index|eim_direct_hover_cap]]
door names the coupling instrument that would feed this probe; the two doors are
one attack in two halves (coupling lemma -> miss rate -> cap).
