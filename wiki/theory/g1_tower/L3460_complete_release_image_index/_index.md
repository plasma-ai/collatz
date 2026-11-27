---
name: theory/g1_tower/L3460_complete_release_image_index
desc: Fully released contact has an exact source-dependent image index and bounded odd factor; arbitrary contact windows need not.
tags: []
sources: []
id: L3460
statement: |
  Let a be positive and odd, Phi=sum c_j X^j have integer
  coefficients, and gamma=min_(j>=1,c_j!=0) v2(c_j) be finite,
  attained at j_0. For D>=j_0, the full image of integral pairs
  deg P,deg Q<=D with Q Phi-P=O(X^(D+1)), evaluated as
  (a^D P(2/a),a^D Q(2/a)), has index
  2^(D+1+gamma) odd(gcd(c_1,...,c_D)) in Z^2. Its exact common
  precision relative to Phi_2(2/a) is D+1+gamma. The index in the
  corresponding dyadic congruence lattice is therefore bounded by
  odd(c_(j_0)). This proves a bounded image index on these fully
  released windows, not a coefficient-lift cost bound or an H1 supplier.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3460_complete_release_image_index

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3460_complete_release_image_index/_proof|_proof]]: Sparse monomial relations determine both primary parts of the released image index and expose the missing index in a capture converse.

[[theory/g1_tower/L3460_complete_release_image_index/evidence/_index|evidence/]]: Twenty-seven exact fully released images check the sparse relation, full index, exact precision and bounded odd part.

***

**Standing.** Author-recorded proof and exact finite checks, tier 0.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3460_complete_release_image_index/evidence/main.py`.
The finite checks cover 27 fully released binary, irregular burst,
cyclic and rational-control windows; odd factors 1, 3 and 7 occur.

## Roadmap

This repairs the missing index hypothesis in an unweighted image-existence
argument on a specified contact family. It does not infer nonintegrality
from H1. The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|original-bank supplier]] still needs a guarded row with paid source cost and independently warranted precision on cofinal actual cuts.
