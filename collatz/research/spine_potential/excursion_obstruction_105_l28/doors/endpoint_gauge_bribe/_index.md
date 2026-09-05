---
name: research/spine_potential/excursion_obstruction_105_l28/doors/endpoint_gauge_bribe
desc: |
  Refutation approach to L28: choose a gauge whose values rescue
  the first-return obligation -- pay the window with a bribed
  g(t). Walled by endpoint cancellation: both endpoints have
  t = 1, so every gauge cancels identically.
tags: []
sources: []
status: walled
created: 2026-07-23T13:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/excursion_obstruction_105_l28/doors/endpoint_gauge_bribe

[[research/spine_potential/excursion_obstruction_105_l28/doors/_index|..]]

***

**The approach.** The quantifier "EVERY positive gauge" invites an
adversarial choice: make g(1) enormous or minuscule, or shape g on the
intermediate values 4, 3, 2, so that the potential
Phi(n) = n^alpha * g(t(n)) decreases over the window even though the
size grows.

The wall: the gauge enters Phi only through the window's two endpoints, and both
have t = 1 -- so Phi(Syr^4(n))/Phi(n) = (Syr^4(n)/n)^alpha * g(1)/g(1): the
gauge cancels identically, whatever its values anywhere, bounded or unbounded.
The intermediate t-values (4, 3, 2) never appear in the ratio. Honest judgment:
the wall is a two-line identity inside the theorem's own proof; no gauge family,
however exotic, re-opens it while the stopping rule is "first return to t = 1".
Bribing the STOPPING RULE instead of the gauge is the genuinely open move and
lives behind
[[research/spine_potential/excursion_obstruction_105_l28/doors/joint_stopping_rule/_index|the
joint-design door]].

**Machine leg.** `evidence/main.py` (cancellation leg) verifies the
ratio identity by cross-multiplied integer powers at five rational
alphas with g(1) bribed from 10^-9 to 10^9 -- the comparison is
exactly the size comparison at every bribe.
