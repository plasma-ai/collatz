---
name: theory/g2_divergence/L4928_finite_representation_prime_anchor_obstruction
title: "A prime obstruction to a finite transported integer-anchor atlas"
desc: "A finite collection of nonzero rational affine representations has a unit-gap pole whose image retains a nonternary denominator under every later transport and source step."
tags: []
sources: []
id: L4928
statement: |
  Start with finitely many rational affine maps H(z)=az+b, a!=0,
  and transport each only by exact two-source shortcut word recurrences.
  There exists r>=3 for which Q_r=3^r-2^(r+1)>1 is coprime to six
  and the image of q_r=-2^r/Q_r under every such transported map
  has its reduced denominator divisible by Q_r. Its native x-coordinate
  and every later native ternary iterate retain that denominator factor.
  Thus these reference orbits never reach an ordinary integer anchor.
  One may choose r divisible by p-1 for every prime p!=2,3 appearing
  in an initial slope numerator or an initial slope/intercept denominator.
  This statement concerns fixed transported representations; a change
  of representation of the same actual pair, common futures, and a later
  different input block are not excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:46Z
---

# A prime obstruction to a finite transported integer-anchor atlas

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4928_finite_representation_prime_anchor_obstruction/_proof|_proof]]: A finite collection of nonzero rational affine representations has a unit-gap pole whose image retains a nonternary denominator under every later transport and source step.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted.

## How to verify

Read the proof and, from the repository root, run the [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact retained evidence]]:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

Finite checks verify the displayed identities and witnesses; they do not
supply an unrestricted infinite continuation.

## Roadmap

The fixed-representation obstruction is proved at author standing. Same-original changes of representation survive it, with an accumulated factor that remains to be bounded.
