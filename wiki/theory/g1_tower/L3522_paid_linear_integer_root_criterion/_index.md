---
name: theory/g1_tower/L3522_paid_linear_integer_root_criterion
title: Integer-root criterion for paid linear images
desc: After the cost is paid, root separation for the constructed sources is exactly finite integer-bank nonrealization.
tags: []
sources: []
id: L3522
statement: |
  Under L3521's hypotheses, fix an integer b>=1 and S_b={-1,...,-b}. For any choice of one primitive collision in L3521 at each k, the following are equivalent: (i) eta=f(2/p) is not in S_b; (ii) all sufficiently late constructed images have no root in S_b and have full primitive gain greater than one; (iii) there is a nonzero integral evaluated image of an integral polynomial source, with evaluated contact nu at eta, nonzero at every member of S_b, and full primitive gain 2^nu oddpart(content)/W_(L,b)>1. If eta=-M for a positive integer M, every sufficiently late normalized collision pair (u,v), v>0, in L3521 is (M,1), and its image is h(z+M). This is an equivalence for the stated source class and bank set, not a strict weakening of L527 or a proof of H1 root escape.
status: proved
tier: 0
depends_on: [L3498, L3521]
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T17:01:19Z
---

# Integer-root criterion for paid linear images

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3522_paid_linear_integer_root_criterion/_proof|_proof]]: After the cost is paid, root separation for the constructed sources is exactly finite integer-bank nonrealization.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent review or Lean verification is claimed.

**Dependency roles.** [[theory/g1_tower/L3498_graded_source_ceiling/_index|L3498 supplies the ordinary integer ceiling]]; [[theory/g1_tower/L3521_cofinal_paid_linear_images/_index|L3521 constructs the cofinal paid linear family]].

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images|whole-target construction]] explains the remaining H1 root-separation obligation. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|portable evidence]] checks finite witnesses and controls, not an infinite parameter census.

## How to verify

Read the proof and its stated hypotheses. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/main.py
```

## Roadmap

The stated result has no remaining proof gap at author-recorded standing. H1-specific integer-root escape remains open and is not part of this claim.
