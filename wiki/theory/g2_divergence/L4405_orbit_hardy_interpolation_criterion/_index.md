---
name: theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion
title: Hardy interpolation and logarithmic criteria for a bounded orbit
desc: For one positive shortcut orbit, a uniform polynomial multiplier energy or bounded subsequential logarithmic mass of prefixes is equivalent to boundedness.
tags: []
sources: []
id: L4405
statement: |
  Fix an odd integer a>=3, c in {-1,1}, and a positive integer n
  whose whole orbit under T(x)=x/2 for even x and (a*x+c)/2 for odd x
  stays positive. Put x_t=T^t(n), F_N(s,u)=sum_(t<N)s^t*u^(x_t),
  and F=sum_(t>=0)s^t*u^(x_t). Use normalized circle measures.
  The following are equivalent:
  (i) the orbit is bounded;
  (ii) F belongs to Q(u)(s);
  (iii) along some N_j tending to infinity there are polynomials
        h_j(s,u), h_j(0,0)=1, with
        sup_j (||h_j||_(H^2(D^2))^2+||h_j*F_(N_j)||_(H^2(D^2))^2)<infinity;
  (iv) liminf_(N->infinity) integral_(T^2) log(1+|F_N|^2)<infinity.
  If the orbit has preperiod K and period p, the choice h=1-s^p
  has total energy at most 2+2K+2p for every N>=1.
status: proved
tier: 0
depends_on:
  - L4404
created: 2026-10-26T18:20:00Z
updated: 2026-10-26T20:35:38Z
---

# Hardy interpolation and logarithmic criteria for a bounded orbit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_proof|_proof]]: Two compactness constructions feed the integer Hardy quotient criterion; fixed-lag separation rules out a rational marked series for an unbounded shortcut orbit.

***

**Standing.** Author-recorded proof, tier 0. On actual positive
3x+1 orbits with cofinal bounded-depth pd times, either analytic
input is equivalent to L528. Neither input is established here
from those pd restrictions, and no weaker-keystone status is claimed.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/verify/consumer_review/_index|focused
examination]] on 2026-10-26 returned refutation-failed for the
frozen statement and supplied proof through the logarithmic
inequality, including the finite-prefix cycle bound. Its scope
excludes the terminal controls/application remarks and the
uniform H2 estimate. It supplies no grade or tier assertion.

The [proof](_proof.md) consumes
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404's
integer-polynomial Hardy quotient criterion]]. An explicit outer
factor in the time variable gives (iv) => (ii). Its spatial variable
is a circle parameter, so that step uses L4404's parameter version
and does not assert spatial analyticity of the outer factor.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/_index|fixed-source
multiplier sketch]] records the finite quadratic construction, its
tested repairs, and the exact open uniform bound.

**How to verify.** Read both proofs. Run the entry point in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|finite
control record]] for exact polynomial identities and the seed-21
coordinate-pruning counterexample. Signed positive cycles are
accepted; finite quinary histories warrant no divergence conclusion.

## Roadmap

The equivalences are complete at author standing. The next target
is the uniform estimate for one source with every infinite shallow-pd
restriction retained, not a further reformulation of boundedness.
