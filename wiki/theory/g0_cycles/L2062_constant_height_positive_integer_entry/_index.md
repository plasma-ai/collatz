---
name: theory/g0_cycles/L2062_constant_height_positive_integer_entry
desc: "Terminal shadow residues and a unique positive difference entry are necessary for a constant-height integer source."
tags: []
sources: []
id: L2062
statement: |
  In L2057's setting let P_i be the normal prefix of block i, E_i its
  total, n_i-1 its length, rho_i>=H+1 its final reversal. Write
  (rho(P_i)+2^E_i)/3^(n_i-1)=p_i/d_i in lowest terms and set
  V_i=(B-1)p_i-d_i U_i. Then d_i is a power of 3, v2(V_i)=E_i+1,
  V_i=(B-1)p_i mod d_i, and
  V_(i+1)=(B-1)(p_(i+1)+d_(i+1)2^(1-rho_i))
   -(d_(i+1)/d_i)(3^n_i/2^A_i)V_i.
  Every integral source has some i with 0<V_i<(B-1)(p_i+d_i/B).
  Thus, if for every i the least positive V satisfying the displayed
  valuation and residue is at least this upper bound, the source is excluded.
  Moreover every integral source has a block with positive odd input u and
  output v satisfying C=N u+q v, where C=(B-1)R, N=3^n, q=2^A.
  For that block the only possible input is u=C N^(-1) mod q in (0,q);
  v=(C-Nu)/q must be positive and odd. These are necessary local conditions,
  not sufficient conditions for ordinary-source closure.
status: proved
tier: 0
depends_on: [L2057]
created: 2026-10-26T13:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/g0_cycles/L2062_constant_height_positive_integer_entry

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2062_constant_height_positive_integer_entry/_proof|_proof]]: Proof of L2062: Terminal shadow residues and a unique positive difference entry are necessary for a constant-height integer source.

***

The [proof](_proof.md) establishes precisely the statement in the card.

**Dependency roles.** [[theory/g0_cycles/L2057_constant_height_digital_clock/_index|L2057 supplies the actual block coordinates, source bound and digital clocks]].



**Verification.** Author-recorded, tier 0. Neither the complete argument nor
its statement has independent adversarial verification. The shared
[[research/g0_cycles/global_large_reversal_returns/evidence/_index|exact evidence page]] identifies the finite
checks, arithmetic model and replay command. Those checks corroborate the
displayed proof; they are not an exhaustive proof of its unbounded scope.

## Roadmap

There is no open obligation within the stated hypotheses. The
[[research/g0_cycles/global_large_reversal_returns/_index|full constant-height ordinary-source exclusion]] remains
open beyond the families and conditional criteria proved here. No
whole-pillar or independently confirmed keystone conclusion is asserted.
