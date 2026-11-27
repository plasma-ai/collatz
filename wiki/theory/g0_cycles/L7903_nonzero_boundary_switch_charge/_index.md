---
name: theory/g0_cycles/L7903_nonzero_boundary_switch_charge
desc: "A legal boundary half target has an exact switch charge; zero charge would anchor it to the primitive source and is impossible."
tags: []
sources: []
id: L7903
statement: |
  Let a positive rational 3x+d cycle, d positive and odd, have
  primitive odd period 2t and exponent total 2a, with t,a positive
  integers. Assume each source
  value has 2-adic valuation zero. Use the coupled coordinates
  P,Q,U=P-Q, alpha, h, H, and A_j=sum_(i<j)alpha_i, with
  D=2^a-3^t>0 and c_j=3^(t-1-j)*2^A_j. For a periodic boundary
  choice q_i in {0,H_i} with v_i=alpha_i+q_(i+1)-q_i>=1,
  put N=sum c_i*2^q_i, sigma_i=1 if q_i=0 and -1 otherwise,
  s_i=sign(h_i), choosing either sign at zero, and let J be the
  union of the maximal intervals [k,k') in [0,t) where sigma_i*s_i=-1.
  Set Uhat_k=2^A_k*3^(-k)*U_k and
  Phi_d=U_0+sum(Uhat_k'-Uhat_k), summing over those maximal intervals.
  Then d*N=D*Q_0-3^t*Phi_d, and Phi_d is nonzero.
  If all source values are ordinary integers, I=3^t*Phi_d is an
  integer and D divides d*N if and only if D divides I; any such
  integral half target therefore has a nonzero charge divisible by D.
status: proved
tier: 0
depends_on: [L2100]
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T12:05:14Z
---

# theory/g0_cycles/L7903_nonzero_boundary_switch_charge

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7903_nonzero_boundary_switch_charge/_proof|_proof]]: Unrolling both modes gives the exact charge; zero charge would force a return to an original odd value in half the primitive period.

***

The [proof](_proof.md) keeps the exact charge before reducing modulo D.
It rules out seeking Phi_d=0, not seeking a zero residue modulo D.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 supplies the coupled half-period exchange]].
The cyclic target algebra parallels
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900]],
and is repeated here for rational sources and the common forcing d.

**Standing.** Author-recorded proof, tier 0. No independent verification
or ordinary unit-source selection theorem is asserted.

**How to verify.** Read the proof and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact switch and source checks]].
They include an ordinary forcing-2617 target with nonzero charge and
an internal switch interval that cannot be replaced by one endpoint.

## Roadmap

The stated identity and zero-charge obstruction are complete.
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|Selecting a nonzero multiple of D by a finite ordinary correction]]
remains open for every eligible unit source.
