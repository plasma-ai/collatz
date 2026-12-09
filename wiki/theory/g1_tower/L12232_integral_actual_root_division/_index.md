---
name: theory/g1_tower/L12232_integral_actual_root_division
desc: "Actual-root division is governed by an integral orbit series, but it need not preserve any conductor of the divided integer."
id: L12232
statement: |
  Let p be odd, q=2/p, F a formal power series with integer
  coefficients, and C in Z. Then U=(F+C)/(2-pz) has integer
  coefficients if and only if F(q)=-C in Z_2.
  For a literal shortcut source x->(px+1)/2 on odd states and x/2
  on even states, C=(p-2)x0+1, its coefficients satisfy
  u_k=2^(E_k-1)((p-2)y_k+1), where y_k is the odd state after
  the even block at each defined odd ordinal k and E_k the cumulative
  even count; F is the complete even-letter series of this source.
  For integers d>=1 and D>=0 and S in Z[z,Y] with
  deg_Y S<=d, deg_z S<=D, and S(q,-C)=0,
  there are unique A in Z[z,Y], deg_Y A<=d-1, deg_z A<=D, and
  B in Z[z], deg B<=D-1, with S=(Y+C)A+(pz-2)B.
  If U is integral, S(z,F)=O(z^N) iff B-U A(z,F)=O(z^N).
  Writing A_*(X)=p^D A(q,-X), the original polynomial is
  J=(C-X)A_*. For C>0, (2C/d)||A_*||_C<=||J||_C<=2C||A_*||_C.
  No binary conductor of A_*(C) follows from arbitrarily high contact
  order: the seed-seven exact contact has quotient -243.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L12232_integral_actual_root_division

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12232_integral_actual_root_division/_proof|_proof]]: Complete author argument, retained finite certificates and exact limitations.

***

The [proof](_proof.md) states the full argument and its limits.
**Standing.** Author-recorded, tier 0. No independent or formal warrant.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|exact finite replay of the declared controls]].
It reconstructs complete images and integral lifts. It does not establish
the cofinal H1 input in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|original-source proof sketch]].

## Roadmap

The stated integral orbit-series root division and conductor non-preservation result are closed at author standing (tier 0; no independent review or Lean formalization). Establishing the cofinal H1 input in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|the original-source residual-price sketch]] remains open.
