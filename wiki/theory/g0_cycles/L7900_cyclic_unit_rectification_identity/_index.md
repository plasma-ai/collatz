---
name: theory/g0_cycles/L7900_cyclic_unit_rectification_identity
desc: "Periodic height choices give the full unit target, exact signed correction and strict rank consumer, without supplying a choice."
tags: []
sources: []
id: L7900
statement: |
  Let a positive ordinary 3x+d cycle, d positive and odd, have length
  2t and exponent total 2a, with D=2^a-3^t>0. Use its coupled
  coordinates P,Q,U=P-Q, heights ell,r,H and positive word alpha
  of total a, so P_t=Q_0. Set A_j=sum_(i<j)alpha_i and
  c_j=3^(t-1-j)*2^A_j. For every periodic integer q with min q=0
  and v_i=alpha_i+q_(i+1)-q_i>=1, put N(q)=sum_j c_j*2^q_j.
  The unique periodic rational solution of
  2^alpha_i R_(i+1)=3R_i+2^q_i is positive and satisfies
  R_0=N(q)/D=2^q_0*rho(v)/D. These q parametrize all positive
  t-letter words v of total a. For E_i=R_i-P_i,
  D*E_0=sum_i c_i*(2^q_i-d*2^ell_i)-2^a*U_0.
  The conditions D dividing N(q), E_0 integral, every R_i
  integral, and every y_i=R_i/2^q_i an ordinary positive odd
  integer are equivalent. If the source is unit, primitive of
  odd period 2t, and a<2t, any such integral target avoids 1,
  has primitive odd period dividing t and primitive shortcut
  period at most a, and shares no odd source value.
status: proved
tier: 0
depends_on: [L2100]
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T09:25:43Z
---

# theory/g0_cycles/L7900_cyclic_unit_rectification_identity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_proof|_proof]]: Exact cyclic reconstruction, unrestricted height parametrization and the ordinary integer target consumer.

***

The [proof](_proof.md) separates target reconstruction from target
selection. The source may have any positive odd forcing d; the target
has literal forcing one.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 supplies the normalized source coordinates and their half-period exchange]].
The proof includes the identities needed for the specialization.

**Standing.** Author-recorded proof, tier 0. No ordinary-source selection
theorem, independent verification or formal proof is asserted.

**How to verify.** Read the algebraic proof and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact fixture and target checks]].
The finite checks illustrate the formulas; they do not establish the
open supplier.

## Roadmap

The identity and conditional consumer are complete.
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|L7902 states the missing unit-source existence assertion]].
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/_index|rectification sketch]]
keeps its unrestricted formulation separate from the sufficient height strip.
