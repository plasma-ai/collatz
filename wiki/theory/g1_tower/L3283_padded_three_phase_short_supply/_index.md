---
name: theory/g1_tower/L3283_padded_three_phase_short_supply
desc: |
  Exact bulk jets give bounded rank defect and unconditional short supply
  after dyadic padding, while common repeated-factor escape remains open.
tags: []
sources: []
id: L3283
statement: |
  Use the aligned d=1 three-phase lattice Lambda_n of L3000, with n=7b,
  shifts a=0,...,n, compatible seed rho, common precision V*, and
  coefficient matrix B_n. Put alpha=1483/3528 and
  G_n=Lambda_n+2^V* Z[X]_(degree<=n).
  For every n>=126, rank_Q(B_n)>=n-119. The full-rank lattice G_n has
  power-of-two index and, as n tends to infinity through multiples of seven,
  log2[Z^(n+1):G_n]<=(n+1)V*-alpha n^4+O(n^3).
  Consequently G_n contains two Q-linearly independent integer polynomials
  p_n,q_n with max(log2||p_n||_1,log2||q_n||_1)
  <=V*-alpha n^3+O(n^2).
  Every Q in G_n retains all L3281 jet inequalities, in particular
  v2(H_k(Q)(rho))>=max(0,V*-k ell_n), 0<=k<=n,
  where H_k is the kth Hasse derivative and ell_n=89b^2+45b-4.
  These assertions hold for multipliers 3 and 5 and either offset sign,
  with their corresponding seed and aligned forms. No cofinal full rank
  of the original B_n, squarefree common gcd of the two short vectors,
  or integer-orbit exclusion is asserted.
status: proved
tier: 0
depends_on: [L3000, L3164, L3281, L3282]
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:14:56Z
---

# theory/g1_tower/L3283_padded_three_phase_short_supply

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3283_padded_three_phase_short_supply/_proof|_proof]]: Homogeneous condensation and stable tail packets isolate bulk jets;
their strict Monge minor gives a cofinal dyadic index saving after padding.

[[theory/g1_tower/L3283_padded_three_phase_short_supply/evidence/_index|evidence/]]: Exact homogeneous bases and condensation identities, with certified
finite padded-lattice transformations and all-order jet checks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses the
finite homogeneous bases retained here and L3282's finite cyclic bases,
each with its explicit induction or stability argument. No independent
review or Lean proof is recorded.

This is a controlled replacement for the full-rank premise in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree|aligned squarefree sketch]].
The original lattice has proved bounded rank defect; adjoining the stated
monomials gives full rank and a cofinal volume saving while preserving
the required evaluations and jets. The resulting lattice need not equal
the odd saturation of the original lattice, and no such equality is used.

If its short vectors had squarefree common gcd cofinally, L3164's pencil
would give a short squarefree polynomial, and L3001's one-bank argument
would exclude an integer realizer of this three-phase tape. That arithmetic
escape remains unproved. The theorem supplies the two short directions,
not their nonzero value or first derivative at a hypothetical bank.

## Roadmap

The padded short-supply assertion is closed at author standing. Short
repeated-factor escape, full rank of the unpadded matrix, and the
arbitrary-H1 replacement needed for L527 remain open.
