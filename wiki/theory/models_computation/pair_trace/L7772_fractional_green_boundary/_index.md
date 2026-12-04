---
name: theory/models_computation/pair_trace/L7772_fractional_green_boundary
desc: "A fractional positive-source Green function is finite at every endpoint; its large-source contribution is summable, leaving a late fixed-source tail."
tags: []
sources: []
id: L7772
statement: |
  For positive shortcut Collatz put c(m)=1/2 at even m and 3/2 at odd m,
  lambda_t(m)=product_(j<t)c(T^j(m)), s=1/4, alpha=5/4, b=3/2,
  v(m)=2^{v_3(m+1)}/(m+1)^alpha and
  P_s w(x)=2^(-s)w(2x)+(3/2)^s 1_(x=2 mod3)w((2x-1)/3).
  The nonnegative Green series W(x)=sum_(t>=0) P_s^t v(x) is finite at
  every positive integer x and satisfies W=v+P_s W. With
  K=sum_(m>=1)v(m)m^(-s)<infinity, W(x)<=x^s K at every noncyclic
  endpoint, and W(x)<=x^s K/(1-rho^s) on a positive cycle of coefficient rho<1.
  Its extended total mass is sum_x W(x)=sum_m v(m) sum_t lambda_t(m)^s.
  The contribution with m>=2^t is at most
  4/((1-2^(-s))(1-(3/4)^s)). If the complementary contribution with m<2^t
  is finite, then M=sum_x W(x)<infinity and every coefficient stopping time
  obeys sigma(m)<=M/v(m)<=M(m+1)^(5/4); L6001 then implies L529.
  No finiteness of that complementary contribution is asserted.
status: proved
tier: 0
depends_on: ["L6001", "L7501"]
created: 2026-10-27T18:38:12Z
updated: 2026-12-04T02:12:50Z
---

# theory/models_computation/pair_trace/L7772_fractional_green_boundary

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7772_fractional_green_boundary/_proof|_proof]]: Fractional transfer, exact profile failures, positive Green closure, and the remaining late-source norm.

***

The [proof](_proof.md) keeps the same initial weight on every ordinary
source at every horizon. It proves pointwise finiteness, including cyclic
endpoints, and a global bound for the large-source portion.

The [[research/spine_potential/fixed_source_phase_discrepancy/fractional_green|construction and first tests]]
retain failures of the initial valuation profile and its complete even
resolvent. The full Green closure repairs all local inequalities but leaves
[[theory/models_computation/pair_trace/L7773_fractional_green_summability/_index|global summability open]].

## Verification

Author-recorded, tier 0. The proof is analytic. The shared
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|evidence]]
checks finite exact profile failures, divisor counts, parity periods and
control maps. Floating finite Green sums are diagnostic only.

## Roadmap

The stated theorem is closed. Bound the late fixed-source mass in L7773;
the complete-residue means and pointwise bound do not provide that estimate.
