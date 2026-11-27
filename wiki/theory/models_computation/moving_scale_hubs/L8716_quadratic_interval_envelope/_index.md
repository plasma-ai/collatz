---
name: theory/models_computation/moving_scale_hubs/L8716_quadratic_interval_envelope
title: Interval characterization of bounded quadratic weights
desc: An exact supremum envelope characterizes coherent scalar weights and gives a finite rational fitting benchmark.
id: L8716
statement: Let A_i=2^i A_* with A_*>0, E_i>0 for i>=0, mu=12/5 and K>=0. There exists a sequence P_i with E_i<=P_i<=4E_i and P_(i+1)<=mu P_i+K A_i for every i if and only if E_(i+r)<=4mu^r E_i+K A_i(mu^r-2^r)/(mu-2) for every i>=0 and r>=1. When these inequalities hold, P_i=sup_(r>=0)[mu^(-r)E_(i+r)-K A_i(1-(2/mu)^r)/(mu-2)] is such a sequence.
status: proved
tier: 0
depends_on:
- L8710
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# Interval characterization of bounded quadratic weights

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L8716_quadratic_interval_envelope/_proof|_proof]]: Iteration gives necessity; an exact supremum gives sufficient coherent scalar prices.

***

The [proof](_proof.md) is a scalar sequence argument, not an upper estimate
for the Collatz energy. The conditional existence equivalence is
author-recorded, tier 0; its all-interval hypotheses are unproved.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L8710_exact_scale_return/_index|L8710's linear direct-source price]]
is consumed in the corollary comparing full energy and reinforced returns.
The scalar envelope itself is elementary.

## Finite benchmark

For the plus energies at \(A=256,512,1024,2048,4096\), the least
nonnegative full-energy \(K\) is \(500183/5824\), attained at the interval
512 to 4096. A coherent scalar weight sequence is
\[
 (61163/29484,\ 4,\ 278797/121303,\ 6953488/4382287,\ 1).
\]
Both control panels permit \(K=0\). The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
recomputes the energies and all ten interval constraints in its pairs-only
mode; no unlisted scale is covered.

## Roadmap

The envelope has no remaining author-proof gap.
[[theory/models_computation/moving_scale_hubs/L8711_reinforced_return_bound/_index|The uniform return supplier]]
still needs an actual all-scale upper estimate. Finite optimal fits and the
[[research/models_computation/moving_scale_hubs/record_climbs|forward record consequence]]
do not prove it or a converse.
