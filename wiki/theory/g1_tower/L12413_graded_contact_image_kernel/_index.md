---
name: theory/g1_tower/L12413_graded_contact_image_kernel
desc: The entire integer contact-image kernel descends one grade through2-3z, with all binary tail restrictions transported as recurrence congruences.
tags: []
sources: []
id: L12413
statement: |
  For F in Z⟦z⟧, integers 1<=n<=N, and the full contact module
   K(n,N)={integral(Q,R):deg Q<=n,deg R<n,QF-R=0 mod z^N},
   let I_n(Q,R)=3^n(Q(2/3),R(2/3)) and s=2-3z.
   Then ker(I_n|K(n,N))=s K(n-1,N) as integer modules.
   If K_t restricts q_j by 2^max(0,t-alpha_j)|q_j, its entire
   image kernel is s times the set of (Q',R') in K(n-1,N) satisfying
   2^max(0,t-alpha_j)|(2q'_j-3q'_(j-1)) for every 0<=j<=n,
   with q'_-1=q'_n=0. An independently imposed lower-grade raw-tail
   restriction need not be that transported module. No bound on the
   positive image height or a weighted quotient norm follows solely
   from this kernel identity.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T11:37:48Z
---

# theory/g1_tower/L12413_graded_contact_image_kernel

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12413_graded_contact_image_kernel/_proof|_proof]]: The entire integer contact-image kernel descends one grade through2-3z, with all binary tail restrictions transported as recurrence congruences.

***

Author-recorded proof, tier 0. No independent review or formal verification is asserted. The complete argument is in [_proof.md](_proof.md).

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the arithmetic exclusion of parity schedules]].



The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/_index|whole-source argument]] explains how this result is used and identifies the unproved actual-H1 supplier. The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/positive_optimization/evidence/_index|shared executable evidence]] states its exact finite domain and reconstructs the original lifts from deterministic inputs. Finite checks confer no independent tier.

## How to verify

Read the statement and proof, then run the shared evidence command from its evidence page. The proof, rather than a success log, warrants the general conclusion. The finite arithmetic and every normalization are checked with explicit failure paths.

## Roadmap

The stated result is complete at author scope. A cofinal original-source supplier for arbitrary actual H1 remains open in the linked argument.
