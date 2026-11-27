---
name: theory/g1_tower/L3845_shared_clock_prices
desc: Exact shared-clock and repeated-phase compression prices, including the necessary binary boundary factor.
tags: []
sources: []
id: L3845
statement: |
  All logarithms are base two. For q=3 (or q=5 where explicitly
  stated), out_q(n) removes every factor of 2 and q from |n|. For nonzero
  integer inputs x_i of nonzero sum z, include -z, divide by the full gcd g,
  and set H=max |x_i/g| including the endpoint, W=product out_q(x_i/g)
  including the endpoint, R=H/W and Phi=log R. Nondegenerate means that
  the full zero relation has no nonempty proper zero subsum.

  For q=3 or 5, N>b>=1, r_i,d_i>=1, and positive odd q-units
  w_i,c_i satisfying q^d_i w_i+c_i=2^b, form A_i=q^(r_i+d_i)w_i,
  C_i=-2^b q^r_i and B=2^N+sum_i c_i q^r_i. The full gcd is one.
  With Q=product w_i and s=v2(B), its complete norm is
  R=2^s/Q*max(1,2^b q^max(r_i)/B)
   <=2^s max(1,max_i 2^b/(w_i c_i)). Odd packet count gives s=0.
  More generally let positive odd q-units w_i, phases h_i,r_i>=1,
  A_i=q^h_i w_i, C_i=-2^b q^r_i, and nonzero B=2^N-sum(A_i+C_i).
  Group equal h and equal r, writing S_h=sum_(h_i=h)w_i,
  n_h=#{i:h_i=h} and K_r=#{i:r_i=r}. If R_g,H_g are the grouped
  primitive norm and height, H is the original primitive height,
  Hraw_g the grouped raw height and 2^t its full gcd, then
  R/R_g=(H/Hraw_g)2^t product_h out_q(S_h) product_r out_q(K_r)
  /product_i w_i <=product_h n_h product_r out_q(K_r), and H_g<=kH.
  Consequently, at the held fixed-dimensional upper premise, bounded
  numbers of h and r classes, log k=o(N), log H=O(N), and
  nondegeneracy imply limsup Phi/N<=0. Opposed residues are outside
  the one-sided maximum formula but inside the stated grouping formula.
status: proved
tier: 0
depends_on: [L1452]
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:53:11Z
---

# theory/g1_tower/L3845_shared_clock_prices

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3845_shared_clock_prices/_proof|_proof]]: Proof, finite scope and open application of L3845.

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
