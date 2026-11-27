---
name: theory/g2_divergence/L4783_thue_morse_macro_exclusion
title: "Positive approximants exclude a Thue-Morse macro future"
desc: "An explicit rational approximant excludes three Thue-Morse macro languages at a fixed positive ordinary root, with the full source height paid."
tags: []
sources: []
id: L4783
statement: |
  Put D={z>=4:v_2(z) in {2,3}} and
  f_d(z)=(3^d*z+2^d)/2^(d+1). Choose (u,v) from
  (23,32), (223,232), (233,323). Write
  f_w(z)=(3^o*z+E_w)/2^t for either macro, and put
  a=3^o, b=2^t, Q=a-b, Delta=E_u-E_v>0,
  delta=v_2(Delta), V_0=Q*z_0+E_v.
  Let epsilon_j be the parity of the number of binary ones in j.
  Suppose z_0 is a positive ordinary integer and the first m macros
  of its literal future are u when epsilon_j=1 and v when epsilon_j=0,
  with every departure and endpoint in D. For every integer r>=1,
  put h=2^r. If t*(m-3h)>delta, then
  (3t-(3/2)*log_2(a))*h < log_2(2Q*(V_0+Delta/2))-delta.
  Consequently no fixed positive ordinary root has this infinite
  macro future. The conclusion also holds when this entire code
  begins after any fixed finite ordinary prefix.
  The three slopes (t,o) are (7,5), (10,7), (11,8).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:20:00Z
updated: 2026-10-28T07:38:17Z
---

# Positive approximants exclude a Thue-Morse macro future

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_proof|_proof]]: A nonzero positive numerator converts approximation precision into a paid height bound; exact denominator cancellation supplies a nonperiodic instance.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
derives its rational approximant and valuation directly from formal
power series; it imports no approximation or transcendence theorem.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/evidence/_index|shared finite evidence]]
checks the identities, original-power realizers, paid denominators and
native controls. Those checks do not constitute independent review.

## Roadmap

The stated exclusion is proved at author level. Its source term is the
full ordinary height, including for nonpowers. On Z_N=7(3^N-1)/22 it is
N log_2(3)+O(1), with the same N retained at every cut. The resulting
time coefficient does not give the required power-boundary separation.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/_index|research argument asks for positive approximants with an unbounded fully paid gain on arbitrary relevant futures]].
Its fixed-order and automatic-positivity versions have exact
counterexamples, while adaptive order remains open. Neither
[[theory/g2_divergence/L4776_uniform_paid_power_bank/_index|W6's uniform power price]]
nor [[theory/g2_divergence/L4780_uniform_macro_price/_index|D12's uniform macro price]]
is proved or refuted here. All-root coverage and the unrestricted-H2
bridge to [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's whole target]]
remain open. No strictly weaker keystone classification is claimed.

The same construction excludes this particular code for the quinary
23/32 alphabet too. Its hypotheses do not cover the literal quinary
prefix or the signed positive cycle; excluding one prescribed code is
compatible with other cycles and divergent codes.
