---
name: theory/g1_tower/L3819_two_endpoint_source_integrality
desc: "Two-endpoint defect elimination retains a rational source lattice whose ordinary-integer sublattice has the residual gcd as its index."
tags: []
sources: []
id: L3819
statement: |
  Let 2^N_i m_i=3^S_i M+B_i for i=j,k, with M,m_i integers, N_k>N_j>=1,
  S_k>S_j>=1, and primitive rays (r_i,b_i) having positive coprime entries,
  r_i odd and 3 not dividing b_i. Put Q_i=2^N_i b_i-3^S_i r_i,
  Delta_i=r_i m_i-b_i M, L=N_k-N_j, T=S_k-S_j,
  B=(B_k-3^T B_j)/2^N_j, Lambda=2^L b_k r_j-3^T b_j r_k,
  and suppose B is integral. Then B_j Lambda-Q_j r_k B=Q_k Delta_j-2^L Q_j Delta_k.
  Writing g=gcd(abs(Q_j),abs(Q_k)), all integral defect pairs satisfying this
  identity are Delta'_j=Delta_j-2^L Q_j t/g and Delta'_k=Delta_k-Q_k t/g,
  t in Z. Their reconstructed common sources are M'=M+2^N_k t/g;
  M' is integral exactly when g divides t, and then both reconstructed banks
  are integral. For a finite set of such endpoints with compatible defects,
  the source lattice is M+(2^N_max/G)Z, G=gcd_i abs(Q_i).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:51:00Z
updated: 2026-10-28T22:00:00Z
---

# theory/g1_tower/L3819_two_endpoint_source_integrality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3819_two_endpoint_source_integrality/_proof|_proof]]: Two-endpoint defect elimination retains a rational source lattice whose ordinary-integer sublattice has the residual gcd as its index.

***

The [argument](_proof.md) is author-recorded. No independent verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/_index|The packet-tree sketch]] states the remaining cofinal upper-cost input. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/_index|Its portable evidence]] replays every declared finite word from one original integer and checks the exact costs. Finite checks do not establish an asymptotic supplier.

## Roadmap

The stated result is closed at author standing. The cofinal fully paid arithmetic construction remains open.
