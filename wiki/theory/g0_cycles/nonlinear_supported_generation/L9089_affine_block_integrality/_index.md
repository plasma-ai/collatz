---
name: theory/g0_cycles/nonlinear_supported_generation/L9089_affine_block_integrality
desc: "A common affine map with denominators at 2 and m transfers ordinary integrality across equal-clock blocks."
tags: []
sources: []
id: L9089
statement: |
  Let m be an odd prime and c in {-1,1}. For a positive exponent word v
  put K=length(v), A=sum(v), C(v)=sum_i m^(K-1-i) 2^(a_0+...+a_(i-1))
  and D(v)=2^A-m^K. Replace each block v_j of a positive ordinary cyclic
  source for mn+c=2^a n_next by a word v_j' with the same K and A.
  Suppose common rational lambda>0 and mu satisfy
  C(v_j')=lambda C(v_j)+mu D(v_j) for every block. Then H(x)=lambda x+c mu
  conjugates all block maps. If lambda and mu lie in Z[1/(2m)], the joined
  target is a positive ordinary cyclic orbit. For m=3,c=1 and a nontrivial
  source, the target is nontrivial. This conclusion does not include prime
  support containment.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:28:46Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9089_affine_block_integrality

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9089_affine_block_integrality/_proof|_proof]]: Proof and exact scope of L9089.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the stated proposition at author standing. No independent verification or
solution of L526 is asserted.

The [[research/g0_cycles/nonlinear_supported_generation/_index|source-conditioned descent sketch]]
states this result's role and the missing cyclic selection hypotheses.

## How to verify

Read the proof. From the repository root, replay the finite witnesses and
controls with:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/evidence/_index|evidence account]]
states the checked domains. Finite replay does not replace the universal
argument or confer an independent tier.

## Roadmap

The proposition is closed at author standing. Its role toward L526 remains
limited by the coverage, support and ordinary closure gaps in the linked
research sketch.
