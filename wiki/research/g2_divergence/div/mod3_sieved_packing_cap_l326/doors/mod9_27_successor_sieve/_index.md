---
name: research/g2_divergence/div/mod3_sieved_packing_cap_l326/doors/mod9_27_successor_sieve
desc: |
  Dormant door: deepen the mod-3 sieve to mod-9/27 successor
  constraints (the class of the next odd point is fixed by the
  current class and the valuation; bare pairs of classes are free
  beyond the mod-3 lemma). Never explored beyond this record, and
  pre-capped by L327's structural localization: any yield is
  constants-only -- sharper prices, never closure of the floor.
tags: []
sources: []
status: dormant
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T20:46:09Z
---

# research/g2_divergence/div/mod3_sieved_packing_cap_l326/doors/mod9_27_successor_sieve

[[research/g2_divergence/div/mod3_sieved_packing_cap_l326/doors/_index|..]]

***

**Status: dormant.**

**The idea.** L326 exploits only the first congruence layer: the
mod-3 lemma thins the admissible value multiset to coprime-3 odds,
one packing factor per value, with no constraint linking consecutive
values. But the Syracuse step x' = (3x+1)/2^v links the residue of
x' to the residue of x and the valuation v: given x mod 9 and v, the
residue x' mod 9 is determined. The bare pairs (x mod 9, x' mod 9)
carry no constraint beyond the mod-3 lemma -- (3x+1) mod 9 depends
only on x mod 3, and v is free mod 6 relative to x mod 9 by the
Chinese remainder theorem, so every x' mod 9 coprime to 3 occurs
after every x mod 9 -- so the linkage lives in the triples
(x mod 9, v, x' mod 9), and with it the 2-adic data that fix v. A
sieve on those triples (rather than on values) would thin the
extremal packing further and cut the cap's constants -- and possibly
the 1/9 exponent's coefficient -- below what any value-multiset
argument can see.

**Why it is dormant, not open-and-live.** The route was recorded but
never explored, and it is pre-capped: the structural localization of
[[theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index|L327]]
proves that packing/sieve density arguments at ANY fixed modulus cap
per-block occupancy density at a constant, while closing the floor
needs summable density across scales. A mod-9/27 successor sieve is
therefore worth at most sharper constants and prices (which do feed
every counting route's arithmetic) -- it cannot be a closer. Work
here is justified only when some consumer needs the sharper
constants, not as a path to the floor.

**What reopening looks like.** Enumerate the admissible successor
triples (x mod 9, v, x' mod 9) (with the valuation split v = 1, 2,
>= 3), compute
the pair-level extremal packing analog of L326's m_i scale, and
re-run the cap derivation; the deliverable is a sharpened
ln(10/9) + 1/3 + (1/9) ln(3k-2) with certified constants. Any claim
beyond constants (a decaying-density mechanism) would have to break
out of the value-packing frame entirely -- see L327's walling.
