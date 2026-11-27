---
name: theory/g0_cycles/L2128_maximum_selector_forcing_error
desc: "Choosing the larger normalized source value gives a positive closed half word with an explicit forcing error and an unproved divisibility supplier."
tags: []
sources: []
id: L2128
statement: |
  Let x be a primitive positive odd-rational 3x+d cycle of length
  2t and exponent total 2a, where t,a are positive integers,
  d is a positive odd integer and D=2^a-3^t>0.
  Use the normalized R,T,U,h,alpha of L2100.
  Let L_i=max(R_i,T_i), q_i the normalization exponent of that
  chosen coordinate, z_i=L_i/2^q_i, and
  v_i=alpha_i+q_(i+1)-q_i. Then q,z are t-periodic,
  v_i>=1 and sum v_i=a. The crossing set J, defined by
  U_i*U_(i+1)<0 for 0<=i<t, has odd cardinality.
  Put C_i=2^alpha_i*abs(U_(i+1)) at crossings and zero elsewhere.
  Then 2^v_i*z_(i+1)=3*z_i+d+C_i and
  D*z_0=d*rho(v)+Omega, where
  Omega=sum_i 3^(t-1-i)*2^sum_(j<i)v_j*C_i>0.
  The positive literal rational v-cycle is strictly below z at every
  phase. If the full source is ordinary, its literal v-target is
  ordinary if and only if D divides Omega.
  For an ordinary source, following one source path and switching
  upward at any single crossing also gives a positive closed half
  word; its target is ordinary if and only if D divides abs(U_(j+1)).
  No assertion that either divisibility holds is made.
status: proved
tier: 0
depends_on: [L2100]
created: 2026-10-27T00:45:00Z
updated: 2026-10-27T00:50:57Z
---

# theory/g0_cycles/L2128_maximum_selector_forcing_error

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2128_maximum_selector_forcing_error/_proof|_proof]]: Positive maximum and single-crossing half words, the exact global forcing error, and the restriction on ordinary unit crossings.

***

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100]]
supplies the coupled normalization and positive alpha word.
The [proof](_proof.md) retains the forcing error introduced by changing
the selected source path, instead of assuming it vanishes.

**Standing.** Author-recorded, tier 0; no independent verification.
This is a conditional target consumer. At unit forcing, if the target
is integral, [[theory/g0_cycles/L2111_half_cell_target_equivalence/_index|L2111]]
supplies changed values, period decrease and exclusion of 1.

The [selector analysis](../../../research/g0_cycles/coupled_height_excursions/height_strip/maximum_selector.md)
records exact failed relaxed suppliers and repairs by changing crossings
or allowing interior heights. The full ordinary unit-source supplier
remains open.

## Roadmap

Choose globally compatible heights whose weighted forcing error
vanishes modulo D. Neither a smaller rational target nor integer U
alone provides the required divisibility.
