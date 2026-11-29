---
name: theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport
title: "L5190: Compatible transport from a shadow into a new climb"
desc: "A second unbounded parameter is retained exactly after the negative-five shadow, with whole-progression no-descent certificates on six instances."
tags: []
sources: []
id: L5190
statement: "For every p,q>=1 and K>=4, the r=2 branch of L5188 has positive originals with boundary X=2^K v-1 and Y=2^(q+2)3^q u+1, where u=(1+2^(K-2)v)/3^(2q) and v lies in the ternary class specified in the proof. Both are positive odd 3-units. The next K literal source steps preserve pi(X) and reach 3^K v-1 before its even tail is stripped. For the six parameter triples in the proof, exact seed and slope inequalities certify no original-rank descent on the entire original progression through the last odd state of that climb. No payment after its variable even tail is asserted."
status: proved
tier: 0
lean: Collatz.L5190.claim
depends_on: ["L5188", "L5184", "L5150", "L5167"]
created: 2026-10-27T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# L5190: Compatible transport from a shadow into a new climb

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport/_proof|_proof]]: A second unbounded parameter is retained exactly after the negative-five shadow, with whole-progression no-descent certificates on six instances.

***

For every p,q>=1 and K>=4, the r=2 branch of L5188 has positive originals with boundary X=2^K v-1 and Y=2^(q+2)3^q u+1, where u=(1+2^(K-2)v)/3^(2q) and v lies in the ternary class specified in the proof. Both are positive odd 3-units. The next K literal source steps preserve pi(X) and reach 3^K v-1 before its even tail is stripped. For the six parameter triples in the proof, exact seed and slope inequalities certify no original-rank descent on the entire original progression through the last odd state of that climb. No payment after its variable even tail is asserted.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5188_injective_shadow_boundary/_index|L5188 supplies the full boundary congruence, clocks and reconstruction]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. The declaration named
in the `lean:` field, `Collatz.L5190.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its proof uses the Lean modules of L5188 (the exit family,
its boundary and its original condition) and, through them, those of L5184,
L5150 and L5167. The six whole-progression
certificates are decided by the kernel on the exact seed and slope
inequalities. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded and no independent review is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exact exit and boundary evidence]] reconstructs the stated finite certificates;
the universal conclusions use the written reductions, not sampling.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its application
to every original remains open in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|the positive boundary transport sketch]].
