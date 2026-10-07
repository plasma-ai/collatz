---
name: research/g2_divergence/b1/kl_ladder_rung4_l149/doors/rung_five_and_the_fence
desc: |
  Dormant door: the k = 5 system (classes mod 243, min-over-lifts
  at mod 729, 162 classes, smax = 162) is mechanical from the k = 4
  template but deliberately unbuilt. The increment analysis that
  fences it: the certified-vs-gamma_k gap grew 0.0147 -> 0.0292 ->
  0.0485 (x2.0, then x1.7) while the untruncated ladder's own
  increments shrink; if both trends persist, the net certified
  increment turns negative around k ~ 6-7 -- measure before
  building.
tags: []
sources: []
status: dormant
created: 2026-07-23T21:50:00Z
updated: 2026-10-07T22:30:26Z
---

# research/g2_divergence/b1/kl_ladder_rung4_l149/doors/rung_five_and_the_fence

[[research/g2_divergence/b1/kl_ladder_rung4_l149/doors/_index|..]]

***

**The construction (mechanical).** Every ingredient of
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_proof|the k = 4 proof]]
iterates one more 3-adic level without new mathematics: a Lemma D5
(ord_243(4) = 81, so 81 consecutive branch nodes realize the 81
branch residues mod 243 once each; the child's mod-81 residue is
exact; the child's mod-243 class needs z mod 729, three lifts),
a 162-class system mod 243 with 54 fertile terms per class,
min-over-lifts at mod 729, smax = 162, and the same monotone
y-induction with base interval [0, 162]. Nothing in the format
breaks; the certificate search is a larger but routine
power-iteration-plus-bisection.

**The fence (why it is dormant, not open).** Three compounding
costs, measured across the built rungs k = 2, 3, 4:

- The certified increment fell x0.366 from the k = 3 rung to the
  k = 4 rung (0.16016 -> 0.05859); a k = 5 rung would add roughly
  +0.02 of exponent.
- The constant collapses with the base interval:
  Delta = lambda^{-smax}/c_max at smax = 162 puts c_5 near 1e-33
  (the k = 4 value is already ~1e-12).
- The certified-vs-gamma_k gap (gamma_k minus 27/64, 149/256,
  41/64: the advanced-term truncation cost plus rationalization,
  delta lag and window tail) GREW 0.0147 -> 0.0292 -> 0.0485 per
  level (x2.0, then x1.7); the truncation cost alone, the format's
  fixed toll, grew ~0.0016 -> ~0.0268 -> ~0.0444 (L148, L149
  cards). Meanwhile the untruncated ladder's own increments shrink
  (0.1747 -> 0.0778 -> 0.0445 -> 0.0272 toward k = 6, from the
  Krasikov-Lagarias Table 2 values pinned on the claim index).

If both trends persist, the net certified increment turns negative
around k ~ 6-7: the truncated, K = 1, explicit-constant format
plausibly has a FINITE SUPREMUM strictly below the untruncated
gamma_k ladder (whose printed values, numerical entries rather than
certificates, rise monotonically through k = 11). The
extrapolation rests on the three built rungs only -- the honest
first move behind this door is to MEASURE the truncated frontier of
the k = 5 and k = 6 systems in floats (cheap: power iteration, no
certification) and locate the supremum before deciding whether any
deeper rung is worth certifying.

**Scope note.** Deeper-residue window counting at k >= 5 is an
area-level program beyond this claim (window counts at those levels
interact with other engines); this door records only what the
ladder's own data says about the cost. The k = 4 rung stands
regardless: its value is the certified 41/64 floor, not the
prospect of a k = 5 sequel.
