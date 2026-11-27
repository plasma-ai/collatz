---
name: theory/g1_tower/L3460_complete_release_image_index/evidence
desc: Twenty-seven exact fully released images check the sparse relation, full index, exact precision and bounded odd part.
tags: []
sources: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3460_complete_release_image_index/evidence

[[theory/g1_tower/L3460_complete_release_image_index/_index|..]]

[[theory/g1_tower/L3460_complete_release_image_index/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3460_complete_release_image_index/evidence/main.py
```

The driver constructs the monomial images and complete integer kernels
for 27 binary, irregular burst, constant-bank and rational-control
windows. It verifies each sparse relation, computes the HNF index and
source congruence independently, and checks the formula including odd
factors 1, 3 and 7. It imports the retained exact routines in
[[theory/g1_tower/L3459_orbit_convolution_identity/evidence/_index|the orbit-convolution evidence]].

Default and `--quick` run the same checks in a few seconds, with no
output cache. Checks remain active under `python -O`. The written proof
establishes the all-order result; the finite collection is not an H1 census.
