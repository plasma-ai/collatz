---
name: theory/g0_cycles/L2330_height_modulus_valuation_reduction
desc: "Odd scaling reduces the necessary eligible valuation to the three-free height modulus."
tags: []
sources: []
id: L2330
statement: |
  For every odd positive n, let S(n) be the union of the orbits of
  Y -> oddpart(3Y+n) from oddpart(n-3v), for odd v with 0<3v<n.
  Let Lambda(n) be the supremum of v_2(3Y+n) over Y in S(n) whose odd
  output s satisfies 3s>=n, with empty supremum -1 and infinity allowed.
  For odd positive h, h*S(n) is contained in S(hn), and Lambda(n)<=Lambda(hn).
  Consequently every positive ordinary integer 3x+1 cycle with length 2t,
  total exponent 2a, 2^a>3^t, and constant nonzero absolute half-window
  height H has H<Lambda(n_H), where n_H is the three-free part of 2^H-1.
  The uniform assertion Lambda(n_H)<=H for all H>=1 is equivalent to
  Lambda(d)<=ord_d(2) for every odd d>3 prime to three.
status: proved
tier: 0
depends_on: [L2017]
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2330_height_modulus_valuation_reduction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2330_height_modulus_valuation_reduction/_proof|_proof]]: Scaling preserves seed reachability, valuations and eligibility; the source event then lifts to the height modulus.

***

**Conventions.** The half-window height of a word $(e_i)$ is
$h_i=\sum_{j<t}e_{i+j}-a$. All supremums are extended supremums; no
termination or finiteness of a seed orbit is assumed.

**Dependency role.**
[[theory/g0_cycles/L2017_first_large_event_valuation/_index|L2017 supplies the necessary eligible event at the actual difference denominator]].
The [proof](_proof.md) gives the scaling and the equivalence with order.

**Standing.** Author-recorded, tier 0. The reduction is independent of a
global-minimum hypothesis and of either sum/difference gcd guard. Its
ordinary-source implication consumes L2017 at its recorded standing.
The scaling alone applies to abstract integer seed maps.

## Roadmap

The reduction is complete. The uniform bound is open in
[[theory/g0_cycles/L2336_uniform_height_valuation_bound/_index|L2336]]; [[theory/g0_cycles/L2332_seed_return_comparison/_index|L2332 states a stronger seed-return comparison]].
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/_index|The valuation/order argument]] records the remaining source and sum-conductor obligations.
