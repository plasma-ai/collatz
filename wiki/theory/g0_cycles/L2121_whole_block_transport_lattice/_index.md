---
name: theory/g0_cycles/L2121_whole_block_transport_lattice
desc: "A globally integral whole-B-block transport decreases the macro minimum; the exact W/Y lattice discrepancy is a bounded factor."
tags: []
sources: []
id: L2121
statement: |
  Put p=3^12,q=2^17,s=3^10,r=2^16,K=111031013. Let
  A(X)=(pX+d*c_A)/q, B(X)=(sX+d*c_B)/r, where d is a positive integer
  and (c_A,c_B) is (K,0) or (607537,70025). Let a mixed cyclic word
  T with m As and n Bs have a positive ordinary integer closure.
  Cut before a B entering its global minimum. In this linear word,
  write the disjoint maximal B^(g_j) A^(k_j) blocks in order; leave
  trailing Bs alone. Choose 0<=l_j<=g_j with l_1=0, not all zero,
  and replace each block by B^(g_j-l_j) A^(k_j) B^l_j.
  Set D=q^m*r^n-p^m*s^n, E_k=(p^k-q^k)/(p-q),
  H_l=(r^l-s^l)/(r-s), H_0=0, kappa=(r-s)*c_A+(p-q)*c_B, and
  z=sum_j E_(k_j)*H_(l_j)*q_(P_j)*r^(g_j-l_j)*p_(Q_j), where
  P_j,Q_j are the original prefix and suffix outside the block.
  The edited closure is ordinary if and only if D divides d*kappa*z.
  If ordinary, all its phases are positive integers and its global
  minimum is strictly smaller. Counts are preserved; no primitive-period
  rank decrease or existence of such a choice is asserted.
  At unit forcing the coordinates satisfy 6487Y=288W+70025.
  Ordinary Y closure implies ordinary W closure; the converse holds
  when g=gcd(D,6487)=1. Here g=13^[12 divides m]*499^[166 divides m],
  so g=1 for odd m. Starting from an ordinary Y closure, for the same
  defect sum z the Y and W edit-integrality moduli are M_Y=D/gcd(D,K)
  and M_W=D/gcd(D,6487K), with M_Y=g*M_W.
  A W-integral choice z=M_W*b is Y-integral exactly when g divides b.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:13:56Z
updated: 2026-10-26T20:22:06Z
---

# theory/g0_cycles/L2121_whole_block_transport_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2121_whole_block_transport_lattice/_proof|_proof]]: Exact additive transport defects, ordinary closure propagation, minimum comparison and the exceptional coordinate quotient.

[[theory/g0_cycles/L2121_whole_block_transport_lattice/evidence/_index|evidence/]]: Complete bounded transports in both coordinates and exact exceptional W/Y lattice checks.

***

The [proof](_proof.md) gives both the exact transport consumer and the
coordinate-lattice test. It extends the complete-run one-B move of
[[theory/g0_cycles/L2118_proper_run_swap_minimum_descent/_index|L2118]]
to arbitrarily many Bs crossing an A-run, without assuming the edited
closure integral. The bounded quotient g separates a W-congruence
supplier from the literal Y supplier.

**Standing.** Author-recorded, tier 0. No logarithm estimate is used.
The existence of a nonzero choice satisfying the full unit congruence
remains open. Single-coordinate integrality is not silently substituted
for ordinary literal source closure.

The [evidence](evidence/_index.md) repairs the four-run modulo-seven
control by moving three Bs, then checks the exceptional factors 13 and
499 with explicit scaled W-integral/Y-nonintegral controls. The
[[theory/g0_cycles/L2122_forcing_modified_macro_minimum/_index|global rearrangement control]]
shows why that local repair does not prove a forcing-covariant supplier.

## Roadmap

Use ordinary unit source closure to supply a globally compatible
nonzero transport, or replace this operation. The conditional
[local-edit obstruction](../../../research/g0_cycles/coupled_height_excursions/macro_transport.md)
requires a distributed edit for primitive unit sources. Arbitrary-source
coverage by A/B and the original half-period target remain separate
obligations.
