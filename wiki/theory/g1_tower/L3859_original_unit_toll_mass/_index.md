---
name: theory/g1_tower/L3859_original_unit_toll_mass
desc: Oppositely ordered original unit tolls pay their suffix-gcd rounding cost through complete prefix valuations.
tags: []
sources: []
id: L3859
statement: |
  Let q be an odd prime, m>=1 an integer, X_0 a nonzero integer,
  b_i,p_i nonnegative integer exponents, and
  t_i=s_i 2^b_i q^p_i for signs s_i in {-1,1}, i=1,...,m.
  Assume 0=b_1<...<b_m<N=v2(z), z=X_0+sum t_i nonzero,
  p_1>=...>=p_m=0, and q^p_1 divides X_0. Put
  V_0=|X_0|+sum |t_i|, P_i=X_0+sum_(j<=i)t_j and
  B=sum_(i<m)(d_(i+1)/d_i)|t_i|, d_i=gcd(|t_i|,...,|t_m|).
  Then d_i=2^b_i and, for i<m,
  v2(P_i)=b_(i+1), q^p_i divides P_i, and
  (d_(i+1)/d_i)|t_i|=2^b_(i+1)q^p_i<=|P_i|<=V_0.
  Consequently B<=(m-1)V_0. Every prescribed integer output tuple with
  the same sum has the original-column transport of L3858. If m, its
  output count, and sum absolute outputs divided by V_0 are polynomially
  bounded in N, a transport exists with log2(M/V_0)=O(log N).
  This bounds expanded mass, not complete-norm defect or comparison count.
status: proved
tier: 0
depends_on: [L3858]
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:51:57Z
---

# theory/g1_tower/L3859_original_unit_toll_mass

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3859_original_unit_toll_mass/_proof|_proof]]: Proof and exact scope of L3859.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated scope. No independent verification or proof of L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3858_optimal_signed_column_rounding/_index|L3858 supplies the signed rounding and complete mass bound applied after the suffix-gcd estimate]].

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/_index|coupled-column argument]] states how this result changes the paid-transport construction and which cofinal inputs remain open. Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/evidence/_index|executable evidence]] reconstructs the finite witnesses and control charts; the general assertions rest on the written proof.

## Roadmap

The stated result is complete at author standing. The cofinal complete-norm and ranked-support estimates remain open in the linked research argument.
