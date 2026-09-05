---
name: research/wall/wallk/backward_walk_duality_certificates_l564/routes/minima_growth_law/evidence/FORMULATION
title: P-1 formulation registered before computation
desc: |
  P-1 pre-registered formulation for the c'(tau) census — the finite
  BOUNDED/UNBOUNDED classifier, thresholds, and guards, fixed before
  computation.
tags: []
sources: []
created: 2026-07-31T11:31:03Z
updated: 2026-07-31T11:31:03Z
---

# P-1 formulation registered before computation

## Route formulation (verbatim)

> Compute c'(tau) = log_{3/2}((3/2)^tau / min_offstem(tau)) /
> log_{3/2}(tau) over the committed table 2 <= tau <= 53, and extend
> the census past 53 at a raised threshold (the claim's roadmap already
> carries the extension). Bounded, slowly varying c' is the 3-adic
> mirror of Rozier's C ~ 1; a drifting c' KILLS the ansatz as posed.

The ansatz being diagnosed is, verbatim:

> min{ rep_{3^tau}(gamma_w) : w in {1,2}^tau off the two stems }
> >= tau^(-C') (3/2)^tau for some C' >= 0 and all tau >= 2.

## Sharpening used by this finite probe

Let m_tau be the exact least positive representative off the two stems. The displayed c'(tau) is independent of logarithm base and satisfies

    c'(tau) <= C  iff  m_tau * 2^tau * tau^C >= 3^tau.

The pre-registered finite-range trend classifier is:

1. `BOUNDED-TREND` if the exact C=1 envelope
   `m_tau * 2^tau * tau >= 3^tau` holds at every freshly recomputed complete depth through tau=53 and at every newly certified depth past 53, with at least one newly certified depth. This is deliberately stronger than merely fitting some finite C.
2. `UNBOUNDED-TREND` only if the C=1 envelope fails and the last five newly certified depths are successive strict record highs of c'(tau). This is a finite drift diagnostic, not a disproof from finite data.
3. `INCONCLUSIVE-AT-RANGE` otherwise, including failure to certify any depth past 53 inside the wall guard.

For readability, c'(tau) itself may be evaluated with high-precision Decimal logarithms, but every envelope decision and every minimum/witness check is integer-exact. The route idea is not proved or disproved by any finite trend verdict. The standard sign/ghost scope fence remains the route page's own: this probes backward-census growth only, not a forward-orbit exclusion.

## Bounds

Breadth recomputation: Y=5,000,000,000 and depth 56, internal wall guard 600 seconds. Deepening, only after all three breadth probes: raised thresholds under a cumulative 1,800-second P-1 wall guard; every reported depth must be complete and its minimum <= Y.
