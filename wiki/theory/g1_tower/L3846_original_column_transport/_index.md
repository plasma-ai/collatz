---
name: theory/g1_tower/L3846_original_column_transport
desc: The exact original-toll ideal, a bounded Bezout certificate, signed mass, and a paid fixed first-stretch split.
tags: []
sources: []
id: L3846
statement: |
  All logarithms are base two. For q=3 (or q=5 where explicitly
  stated), out_q(n) removes every factor of 2 and q from |n|. For nonzero
  integer inputs x_i of nonzero sum z, include -z, divide by the full gcd g,
  and set H=max |x_i/g| including the endpoint, W=product out_q(x_i/g)
  including the endpoint, R=H/W and Phi=log R. Nondegenerate means that
  the full zero relation has no nonempty proper zero subsum.

  Let z=X_0+sum_(i=1..m)t_i with nonzero integer tolls and d=gcd(t_i)>0.
  An integer redistribution with every original column summing to one,
  source coefficient one only in output zero, and desired output sums
  Y_0,...,Y_l totaling z exists iff d divides each Y_j for j>0.
  If sum e_i t_i=d, k_j=Y_j/d and K=sum_(j>0)k_j, take
  M_ji=k_j e_i for j>0 and M_0i=1-K e_i.
  For a_i=t_i/d and A=max |a_i| a centered certificate satisfies
  sum |e_i|<=(m-1)A+1. The complete expanded absolute mass is
  V_M=|X_0|+sum_i |(1-K e_i)t_i|
   +(sum_(j>0)|Y_j|/d)sum_i |e_i t_i| >=sum_j |Y_j|.
  For an actual positive complete-prefix row with n input coordinates,
  expanding only the first fixed complete stretch into its positive
  smooth even-letter contributions changes the full ratio by
  R_after/R_before=(s/g')out_q(t_1)/e^n, where old gcd g=s e,
  e=out_q(g), s is smooth, and the new gcd g' divides s.
  After primitive normalization the expanded toll ideal is one.
  For one fixed source B_0 this split adds a fixed number of coordinates
  and loses at most n log out_q(B_0), hence o(N) when n=o(N).
  Neither this arithmetic matrix nor the split supplies binary ranks
  or preserves strict phase order.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:53:11Z
---

# theory/g1_tower/L3846_original_column_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3846_original_column_transport/_proof|_proof]]: Proof, finite scope and open application of L3846.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
retains the construction, its hypotheses and its limits. No independent
verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/_index|coherent transport sketch]] explains its role in
the remaining whole-target gap. The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/evidence/_index|exact evidence]]
regenerates the finite witnesses and checks both control charts.

## Roadmap

The stated result is complete at author standing. Cofinal preservation
with a useful upper consumer and a ranked source assignment remain open.
