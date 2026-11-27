---
name: theory/g0_cycles/L8704_finite_return_minima
desc: "L8704: Exact finite prefix coverage determines the first eight ordinary survivor minima and a four-return minimum with incoming restrictions."
id: L8704
statement: >-
  For P_a(n)=[3^(a+4)(n+1)+2^(a+1)]/2^(a+8), let n_r be the least positive odd integer n=50 mod81 that admits r consecutive odd integer returns P_a, with nonnegative paddings. For r=1,...,8 the values are respectively 20381,654611,15530909,81015862685,5562481682615,824619846877367,2606205935809949,14273775859645982903. Among positive odd n satisfying n=131 mod486, v2(n+1)>=4, and 5<=v3(128n-1)<=7, whose first four canonical successors are all at least n, the least is 6718442632655; it is attained by paddings (3,5,4,0) and has fourth successor 8736629850311. These are finite-depth minima; no assertion at a greater depth or asymptotic lower bound is included.
status: proved
tier: 0
depends_on: [L8703]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:49:17Z
---

# theory/g0_cycles/L8704_finite_return_minima

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8704_finite_return_minima/_proof|_proof]]: An attained upper bound makes exact composite congruence coverage finite without an arbitrary padding cutoff.

***

The [proof](_proof.md) reduces each minimum to a finite exact traversal
with an attained upper bound and no arbitrary padding cutoff. Its
executable obligations are part of the author-recorded proof.

**Standing.** Tier 0, author-recorded. Agreement between two author
implementations is not independent review. No conclusion about a closed
positive unit cycle is inferred from these finite depths.

## How to verify

Read the bounded-cover argument and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|exact shared entry point]].
The durable direct-CRT replay recomputes every admissible prefix below
the bound and replays the attaining words as actual integer paths.

## Roadmap

All stated finite minima are established at author standing. The
[[theory/g0_cycles/L8705_minimum_return_survival/_index|uniform minimum-survival statement]]
is open. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/integer_returns|research account]]
records why extrapolation and fixed-block descent do not supply it.
