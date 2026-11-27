---
name: theory/g2_divergence/L4750_joint_cut_lattice_height
title: Height cost in the joint cut lattice
desc: Exact simultaneous-cut determinants and a lower bound for power-bearing integer row combinations, scoped to the unweighted cut lattice.
tags: []
sources: []
id: L4750
statement: |
  Let z_0 be one positive integer following a word in P5 blocks
  f_d(z)=(3^d*z+2^d)/2^(d+1), d in {2,3}. At each actual cut j
  write 2^T_j*y_j=3^O_j*z_0+E_j, with E_empty=0 and
  E_wd=3^d*E_w+2^(T_w+d). Fix nonzero integers lambda,c,P and an
  integer gamma such that lambda*z_0=c*P-gamma, and put
  D_j=lambda*E_j-gamma*3^O_j and
  v_j=(lambda*2^T_j*y_j,-D_j,-c*3^O_j). Then v_j equals
  D_j*(1,-1,0)+c*3^O_j*(P,0,-1). For i<j and the intervening
  carry E_ij, v_j-3^(O_j-O_i)*v_i=lambda*2^T_i*E_ij*(1,-1,0)
  and v_i cross v_j=-c*lambda*3^O_i*2^T_i*E_ij*(1,1,P).
  If O_min is the least O_j in any fixed nonempty set of cuts, every
  integer combination of their rows with nonzero coordinate beta in
  the second displayed basis vector has |beta|>=|c|*3^O_min and
  sup norm at least |beta*P|/2. For a nonempty subword v_3(E_ij)=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:01:43Z
updated: 2026-10-27T09:11:49Z
---

# Height cost in the joint cut lattice

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4750_joint_cut_lattice_height/_proof|_proof]]: The exact power remains in the lattice metric; integer elimination supplies no uncharged short vector.

***

**Standing.** Author-recorded proof, tier 0; no independent review or Lean
warrant. The conclusion concerns this unweighted lattice only. It is not an
impossibility theorem for power-sensitive certificates.

For a fixed positive integer orbit, retain every endpoint and the original
integer P. A vector which keeps a nonzero P-coordinate has the height cost in
the statement; eliminating that coordinate leaves a return identity.
The [proof](_proof.md) establishes the formulas and their scope.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/exponent_carry|exponent-carry construction]]
uses a nonlinear representation outside this lattice, but still has an open
carry estimate. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/_index|fixed-history evidence]]
checks both exact powers, both nonpower controls, and six literal periodic
boundaries without changing their parameters between cuts.

## Roadmap

The scoped lattice identities and lower bound are complete at author standing.
They leave weighted, nonlinear and multiscale separation open, as explained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/_index|the joint residue proof sketch]].
