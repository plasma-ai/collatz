---
name: theory/g1_tower/L10457_selected_character_transference
title: Transference for a specified nonzero ternary character
desc: The distance of the selected dual coset controls one head vector; the shortest vector of the whole dual can be unrelated.
id: L10457
statement: |
  Let Lambda be an integral lattice of positive rank r in its Euclidean span and h:Lambda -> Z/3Z a nonzero homomorphism. Let mu_h be the least Euclidean norm of a vector with nonzero h, and delta_h the least Euclidean norm in D_h={w: <w,v> congruent to h(v)/3 modulo Z for every v in Lambda}. Then 1/3 <= mu_h delta_h <= 2^(r/2). The whole-dual minimum cannot replace delta_h in an equivalence: Lambda={(a,b,Lb):a,b in Z}, h=a mod3, has mu_h=1 and delta_h=1/3 but lambda_1(Lambda*)=1/sqrt(1+L^2), for every integer L>=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Transference for a specified nonzero ternary character

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10457_selected_character_transference/_proof|_proof]]: The distance of the selected dual coset controls one head vector; the shortest vector of the whole dual can be unrelated.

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
