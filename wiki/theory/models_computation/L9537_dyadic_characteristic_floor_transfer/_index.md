---
name: theory/models_computation/L9537_dyadic_characteristic_floor_transfer
desc: "The dyadic standard-power condition implies an exponential characteristic floor and hence an exponential all-factor gap floor."
tags: []
sources: []
id: L9537
statement: |
  With the definitions in L9536, if DP(eta) holds then for every sufficiently
  large k the characteristic prefix h_k has mu(h_k)>=2^(eta*k/24).
  Conversely an eventual exponential all-factor gap floor implies DP(eta)
  for some eta>0. Thus the two existential conditions are equivalent.
status: proved
tier: 0
depends_on: [L9533, L9535]
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9537_dyadic_characteristic_floor_transfer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9537_dyadic_characteristic_floor_transfer/_proof|_proof]]: Author-recorded proof of L9537, including its hypotheses, exact scope and limitations.

***

Author-recorded proof, tier 0; no independent examination or formal verification.

The [[theory/models_computation/L9537_dyadic_characteristic_floor_transfer/_proof|proof]] gives the
complete argument and its scope. Finite checks support their stated
finite clauses; they are not an independent proof review or an asymptotic
survivor-floor certificate.

## Roadmap

The implication is proved using an explicit classical word identity. DP itself is open; neither this equivalence nor its name supplies a keystone or strict-weakness certification.

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
