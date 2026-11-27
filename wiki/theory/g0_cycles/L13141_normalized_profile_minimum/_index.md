---
name: theory/g0_cycles/L13141_normalized_profile_minimum
desc: "Normalized legal heights give a complete finite min-plus test for smaller native cycles of fixed counts."
tags: []
sources: []
id: L13141
statement: |
  Let g>=3 be odd, let e_i>=1 have length K and sum A, and let
  D=2^A-g^K>0. For the least positive odd native source
  2^e_i X_(i+1)=g X_i+c, take G=gcd(D,rho), c=D/G and
  X_i=rho_i/G, rotated so X_0=min X. Put B=A-K and
  w_i=g^(K-1-i)*2^(sum_(j<i)e_j). There exists a positive odd
  integer cycle of the same forcing c, represented by counts K,A,
  with minimum less than X_0, if and only if some normalized
  integer H in [0,B]^K satisfies min H=0, H_0=r>0,
  e_i+H_(i+1)-H_i>=1, C=sum_i w_i(2^H_i-1)=0 modulo G,
  and C<G(2^r-1)X_0. For each r=1,...,B the minimum such cost
  C is computed exactly by retaining the least cost at each
  (last height, zero seen, residue modulo G), with the seam
  imposed at the end. There is no assumption that H_0=max H.
  Targets whose primitive period divides K are included.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:12:20Z
---

# theory/g0_cycles/L13141_normalized_profile_minimum

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13141_normalized_profile_minimum/_proof|_proof]]: Normalized legal heights give a complete finite min-plus test for smaller native cycles of fixed counts. Complete argument and exact finite domain.

***

**Standing.** Complete author argument with exact finite evidence, tier 0.
No independent examination or proof of L526 is claimed.

The [proof](_proof.md) establishes the stated scope. The
[[research/g0_cycles/source_context_carries/profile_selection/_index|profile-selection sketch]] gives its role in
ordinary minimum descent; the
[[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|portable evidence]] gives the complete
declared input domains and command.

## Roadmap

The fixed-count decision theorem is complete. Uniform existence on
an ordinary nontrivial source, including on a repeated word, remains
the L526-equivalent selection gap.
