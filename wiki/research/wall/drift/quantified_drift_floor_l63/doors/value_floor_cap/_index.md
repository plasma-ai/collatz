---
name: research/wall/drift/quantified_drift_floor_l63/doors/value_floor_cap
desc: |
  Dormant door: sharpen the packing cap (ii) by feeding it a value
  floor. The unconditional cap is attained at k_p = 3 (the orbit of
  3 attains C(3) = 128/81 exactly), so it cannot be lowered there
  without a floor; with a verified floor V as conditional input the cap
  improves to E_p <= (1/3) log(1 + k_p/V). Nothing on the claim
  page consumes this; it waits for a consumer whose margin needs
  the conditional constant.
tags: []
sources: []
status: dormant
created: 2026-07-23T20:10:00Z
updated: 2026-10-31T22:10:48Z
---

# research/wall/drift/quantified_drift_floor_l63/doors/value_floor_cap

[[research/wall/drift/quantified_drift_floor_l63/doors/_index|..]]

***

**Status: dormant** (nothing wrong, nobody has pushed; the claim
page deliberately ships the unconditional form).

**The approach.** The cap (ii) packs the odd-step values against the
smallest odd positive integers 1, 3, 5, ... -- the worst case with
no further information. That worst case is attained at k_p = 3 (the
orbit of 3 has odd values {3, 5, 1}, so P = C(3) exactly) and at
k_p = 1, so there the cap cannot be lowered without more information;
at every other count k_p >= 1 it is not attained (at k_p = 2 the
largest realized value is 64/45 < C(2) = 40/27), but no unconditional
pricing of that slack is known, and the constant 1/2 + (1/6) log k_p is the
unconditional shape the claim ships. But a divergent orbit's values must
exceed any computationally verified floor V, and packing distinct
odd values above V improves the cap to
E_p <= (1/3) log(1 + k_p/V) -- for the empirically verified floors
(V on the order of 2^71) a dramatic constant improvement. The same
mechanism appears independently in the corpus's value-floor terrain
(L10), which informs this door; the claim page consumes none of it.

**What opening it would take.** A consumer with a concrete margin
demand: a downstream argument (density-edge rate, crash-stratum
constant, or a packing-consumption ledger in the style of L259)
whose conclusion fails at the unconditional constant but closes at
the conditional one, together with an explicit, auditable statement
of the verification floor consumed. The price is honesty about
conditionality: everything on the claim page is unconditional, and
a conditional sharpening must carry its floor as a named
hypothesis, never silently.
