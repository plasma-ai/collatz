---
name: theory/g1_tower/L10458_no_cofinal_affine_h1_profile
title: Formal H1 can exclude even cofinal changing straight profiles
desc: A dyadically alternating cumulative even count forces linear error at every sufficiently large original-prefix cutoff.
id: L10458
statement: |
  For s>=0 put H(s)=floor((1/8)sum_(j>=0) a_j max(0,min(s,2^(j+1))-2^j)), with a_j=1 for even j and 3 for odd j. Let d_i=(i+4)^2, S_0=0, S_(i+1)=S_i+d_(i+1), r_i=H(S_(i+1))-H(S_i). The formal word 1^(d_0)0^(r_0)1^(d_1)0^(r_1)... has full positional tending-pd H1. Its exit series has c_(S_i)=2^H(S_i)(2^r_i-1). For every large X and every real beta, max_(S_i<=X)|H(S_i)-beta S_i| >= X/72-o(X), uniformly in beta. Thus even cofinally chosen changing slopes cannot give uniform sublinear error on complete original prefixes. The multiplier tends to infinity and the real series at 2/3 converges; no ordinary integer realizing the infinite word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Formal H1 can exclude even cofinal changing straight profiles

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10458_no_cofinal_affine_h1_profile/_proof|_proof]]: A dyadically alternating cumulative even count forces linear error at every sufficiently large original-prefix cutoff.

***

The [_proof.md](_proof.md) gives the argument at author standing.
No independent review or Lean construction is claimed.

**Application and limits.** [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms|The complete source-price sketch]]
states the paid selection and actual-H1 coverage still required for L527.

**How to verify.** Read the written proof for the universal statement.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/_index|exact evidence and its finite scopes]]
are replayed from the repository root with
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/main.py`.
The tests do not prove a cofinal height bound or an infinite integer realizer.

## Roadmap

The stated result is proved at tier 0. Its limitations in the application
remain explicit in the linked research sketch; it does not settle L527.
