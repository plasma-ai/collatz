---
name: theory/models_computation/annular_gluing/L5013_periodic_height_coverage
title: "Coverage by primitive local-period height certificates"
desc: "Refuted coverage of coherent rational failing windows, even after retaining every original prefix, local period, primitive factor and real window constraint."
tags: []
sources: []
id: L5013
statement: "For every positive rational q with odd numerator and denominator, form the c=16 finite windows, T, lambda, X and R as below. Suppose X(q)>0, R(S^t q)>=R(q) for every 1<=t<=T, E_T<1/10, and all states in the complete closure word are at least 33. Let k=floor(log2(q)). Among all original-prefix, primitive local-period forms of that closure word, at least one has maximum absolute value over the odd integers in [2^k,2^(k+1)) strictly less than its required power-of-two divisibility threshold and has no odd integer zero in that annulus."
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:25:39Z
---

# Coverage by primitive local-period height certificates

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_refutation|_refutation]]: Soundness of the primitive-period criterion, a complete finite counterexample to coverage, and failure of the real-interval repair.

[[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/evidence/_index|evidence/]]: Complete replay of the compact rational counterexample and the earlier successful anchored repair.

***

The [refutation](_refutation.md) defines the word, all local periods and
the exact certificate. Its soundness on an actual integer is proved;
the claim that these certificates cover the stated relaxed class is
false. An explicit rational source between 207450897437 and 207450897439
has a 797-letter closure word and defeats all 318003 forms.

**Standing.** Refuted by author-recorded exact computation, tier 0.
No independent or formal verification is claimed. This is not a
counterexample to Collatz or to the integer predicate
[[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/_index|\(P_{16}\)]].
The witness's complete cylinder has no integer in its source annulus.

Both adjacent odd integers satisfy all the real affine horizon and rank
conditions for the witness word. Every periodic point-height test also
fails at both integers. Their exact valuations disagree with the word,
and their actual integer orbits have immediate rank descent. Thus real
localization does not repair this particular coverage policy.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5013_periodic_height_coverage/evidence/main.py
```

The exact rational source and closure word are retained as small inputs.
The replay reconstructs every horizon, all periodic forms, both real
neighbor tests, and the least residue. The large search that found the
source is not needed.

## Roadmap

The stated relaxed coverage claim is refuted. A policy using additional
integer-specific information is outside its scope. The
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|remaining source-residue problem]]
has not acquired a uniform supplier from these tests.
