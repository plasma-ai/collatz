---
name: theory/g0_cycles/L2513_unbounded_denominator_shadows
desc: >-
  L2513: Entire denominator prime powers can survive the opposite-anchor certificate while being absent from true content, beyond every fixed height threshold.
tags: []
sources: []
id: L2513
statement: >-
  For every real H_0>=3 and B_0>0, there is a primitive positive cyclic
  label word e, normalized at a minimum of K*S_i-E*i, with every
  e_i in {1,2,3}, D=2^E-3^K>0 and literal unit source minimum greater
  than H_0, such that gcd(D,C_pm0)>B_0*g, where g=gcd(D,P_e(3))
  and C_pm0 has the conventions of L2507. Explicitly, a family of
  L2512 with p=7 and q=3*5^t has v_5(D)=t+1, v_5(g)=0 and
  5^(t+1)*g dividing gcd(D,C_pm0) for every t>=1. Hence C_pm0/g
  and gcd(D,C_pm0)/g are unbounded on every such height tail.
status: proved
tier: 0
depends_on: [L2512, L2507]
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# theory/g0_cycles/L2513_unbounded_denominator_shadows

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2513_unbounded_denominator_shadows/_proof|_proof]]: Full argument location, exact scope and author standing for L2513.

***

The [proof](_proof.md) constructs the literal words by a principal-unit
logarithm and retains the closing edge. These are rational sources;
the displayed five-part prevents them from being integer cycles.
The result refutes a uniform constant norm/content loss, not the
strict supplier C_pm0<D.

Dependency roles: [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]]
supplies primitive normalized lanes, the exact factor and the height
bound; [[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]]
retains g in both resultants, coprime to the constructed surplus.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-target solution is claimed.

## How to verify

The [[research/g0_cycles/shared_integer_values/residual_shadows/evidence/_index|exact evidence contract]]
gives the complete command, inputs, arithmetic model and finite scope.

## Roadmap

No gap is claimed in the stated result. The
[[research/g0_cycles/shared_integer_values/residual_shadows/_index|whole-target sketch]]
retains the uniform strict divisor gap and the tested carry construction.
