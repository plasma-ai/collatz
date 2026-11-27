---
name: theory/g1_tower/L11118_quartic_complete_prices
desc: A complete quartic circuit has negative signed credit but positive full return price, even at unrestricted degree in its enlarged lattice.
tags: []
sources: []
id: L11118
statement: |
  Let x_t=T^t(871) for the positive shortcut 3x+1 map,
  Z_N=sum_(t<N)s^t chi(x_t+1), w=s chi(3/2),
  z_1=s^8 chi(8/25), z_2=s chi(96/191), z_3=s^22 chi(80/23),
  and L=<s,w,z_1,z_2,z_3> in Z x Q_(>0). Let E_N(L) be the
  infimum of ||h||_2^2+||h Z_N||_2^2 over the full time-Hardy
  space with spectrum in L and h(0,chi)=1. Then E_76(L)<48.06,
  E_84(L)>51.51, hence E_84(L)-E_76(L)>69/20. If instead the
  normalization is integral log|h(0,chi)|>=0 and the infimum is
  E_N^log(L), then E_84^log(L)/E_76^log(L)>=1+1/119025.
  The time-76 head is globally present-dominated of depth six;
  cut 84 includes its entire following halving return. The balanced
  quartic relation eta_18 eta_46^2 eta_54=w eta_4 eta_38 eta_45 eta_76
  gives a normalized finite correction of energy 16764929/262016
  at cut 84. Marking rows [76,84) by one independent phase leaves
  moments through power six unchanged but decreases the eighth moment
  by 1782720. At lambda=10^-10 the actual signed mass credit is
  strictly negative while the complete increment from cut 76 is positive.
  These are finite-source and specified-lattice results, not a cofinal
  H1 bound or an obstruction to corrections using other characters.
status: proved
tier: 0
depends_on: [L3718, L3752]
created: 2026-10-29T01:30:58Z
updated: 2026-10-29T01:36:20Z
---

# theory/g1_tower/L11118_quartic_complete_prices

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11118_quartic_complete_prices/_proof|_proof]]: Exact circuit, coercive full-gradient bounds and a complete one-circle factorization prove the restricted return-price increase.

***

Author-recorded, tier zero. The [proof](_proof.md) combines exact
finite source identities with analytic estimates on the full allowed spaces.
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/_index|the complete exact evidence]] recomputes the source, all relevant finite coefficients, moments,
complete dyadic trial products and untruncated dual gradients. No numerical
quadrature or cached success is an input.

**Dependency roles.**
[[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752 supplies the complete shifted block decomposition]].
[[theory/g1_tower/L3718_logarithmic_moment_upper_bounds/_index|L3718 supplies normalized polynomial approximation of the logarithmic optimum]].
The one-circle factorization and coercive gradient inequality are derived here.

## Roadmap

The stated finite comparison is complete. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/_index|the cumulative source-price problem]] requires a cumulative
bound using additional actual head relations or later compensation.
[[theory/g1_tower/L11120_correction_rank_cost/_index|L11120 constructs a correction outside this lattice]];
its finite savings do not supply that bound.
