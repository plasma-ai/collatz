---
name: research/g2_divergence/c2/pin_graft_calculus_l162/doors/close_the_subfloor_band
desc: |
  Door on L162: close the band A in [8, ~894) -- exhibit a
  certified-exponent R1 model with a class-1 element of size below
  the cap constant, or prove the pin must cost exponent there.
  Either outcome sharpens the missing-ingredient characterization.
  Open.
tags: []
sources: []
status: open
created: 2026-07-23T21:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/c2/pin_graft_calculus_l162/doors/close_the_subfloor_band

[[research/g2_divergence/c2/pin_graft_calculus_l162/doors/_index|..]]

***

**Target.** A witness model of (i)-(vii) + (vii''_{2,A}) with counting
exponent < 1 for some A in [8, ~894) -- below the cap constant of the
certified sigma*-unfolding family -- or a proof that none exists.

**Why the band is exactly this.** The pin is satisfiable in-class all
the way down to the exact floor A = 3^2 - 1 = 8: the
union-of-true-trees witnesses of
[[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]] realize
it (they defeat co-completeness derivations), but true backward trees
have unknown counting exponent, so they certify no exponent. From the
other side, certified-exponent coverage stops at the cap constant
K = 893.9... of the certified witness's vector: the claim's corollary
covers every A >= 894 by root-size uniformity, and nothing below.

**The two ways through.**

- **Close it:** graft a SMALL pinned component onto a certified
  witness under the cap-composition law K1/c1 + K2/c2 <= 1 -- the
  exact shape the pin-graft theorem prepares. The obstruction is
  supply: a certified-cap component whose root (or any class-1
  element) sits below ~894. Sharper Perron vectors shrink K --
  the machine evidence's fresh vector already has a much smaller
  constant at evidence grade -- so one route is to certify a
  better vector at dependency grade and re-run the corollary.
- **Wall it:** prove that every R1 model of (i)-(vii) with a class-1
  element of size < K_0 (some absolute constant) has counting
  exponent 1. That would be a genuine mixed-axiom obstruction -- the
  pin costing exponent below the cap constant -- and would be
  missing-ingredient territory: it would show sub-floor value-pins
  carry real arithmetic content that level data cannot absorb.

**Status.** Open: no certified-exponent sub-894 pinned model is
exhibited, and no walling theorem is known. Either outcome sharpens
the missing-ingredient characterization (L151, this theme).
