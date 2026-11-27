---
name: theory/g1_tower/L3282_stable_partial_packet_valuations
desc: |
  A finite cyclic-ring calculation stabilizes every incomplete Fourier
  packet and gives exact three-phase tail valuations at all large orders.
tags: []
sources: []
id: L3282
statement: |
  Let A be 3 or 5, eta be 1 or -1, q=A/2 and z=4/A. Use the d=1
  three-phase function phi of L1464, the seed
  rho=-eta A^(-1)sum_(l>=0) z^l q^(-phi(l)), and
  v_j(X)=q^phi(j)(-eta A X-sum_(l=0)^j z^l q^(-phi(l))).
  Put D_(r,a)(X)=det(v_(i+j+a)(X))_(0<=i,j<r), and let R_r(a)
  be the first-r-node packet expression defined in L3281.
  For every integer r>=112 and a>=0,
  v2(D_(r,a)(rho))=R_r(a)+epsilon_A(r mod7,a mod3).
  The three entries in each row below correspond to a mod3=0,1,2.
  For r mod7 in {0,3,6}, the row is (0,0,0) for both multipliers.
  For r mod7=1, it is (11/3,1/3,0) for A=3 and (26/3,1/3,0) for A=5.
  For r mod7=2, it is (2/3,0,1/3) for both multipliers.
  For r mod7=4, it is (2/3,0,1/3) for both multipliers.
  For r mod7=5, it is (0,17/3,1/3) for A=3 and (0,8/3,1/3) for A=5.
  In particular every stated raw determinant is nonzero at its compatible
  seed. This makes no assertion about primitive coefficient height,
  the rank of a coefficient lattice, or existence of an integer realizer.
status: proved
tier: 0
depends_on: [L1464, L3281]
created: 2026-10-26T12:20:00Z
updated: 2026-10-26T12:44:18Z
---

# theory/g1_tower/L3282_stable_partial_packet_valuations

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3282_stable_partial_packet_valuations/_proof|_proof]]: Cyclic products encode the last Fourier packet; a finite dyadic base
and an explicit separation from other level subsets give exact valuations.

[[theory/g1_tower/L3282_stable_partial_packet_valuations/evidence/_index|evidence/]]: Two exact arithmetic implementations verify the finite cyclic base;
independent determinant pencils test its Fourier-phase conventions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes a
finite exact arithmetic base and an all-order stability argument. Its
[executable evidence](evidence/_index.md) recomputes the base with two
arithmetic implementations. No independent review or Lean proof is recorded.

The complete-packet method in
[[theory/g1_tower/L1464_three_phase_hankel_valuation/_index|L1464 proves exact valuations at orders divisible by seven]].
The present calculation resolves the cancellations in partial final
packets. It supplies the consecutive tail minors needed in a higher-jet
cofactor analysis. Generalized minors with holes, homogeneous minors,
and the final coefficient-matrix assignment remain separate steps.

In particular the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree|short squarefree supplier]]
does not follow from this nonvanishing theorem. Its short-vector
arithmetic and the transfer to arbitrary integer H1 tapes remain open.

## Roadmap

The stated large-order raw valuation is closed at author standing.
The cutoff 112 is sufficient and is not asserted to be optimal.
