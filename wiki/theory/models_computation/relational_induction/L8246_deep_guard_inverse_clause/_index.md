---
name: theory/models_computation/relational_induction/L8246_deep_guard_inverse_clause
title: "A long inverse clause pays on a compatible deeper ternary guard"
desc: "A finite ternary lift constructs a native original-priced inverse head on a nonempty deeper subfamily of the unbounded separation sources."
id: L8246
statement: >-
  Use the r=13,q=5 source progression Y=Ystar mod3^273 of L8244. The finite even exponent e retained in Conventions satisfies 4^(e/2)=-2/(3Ystar-17) mod3^274. Put a=2e+9 and N(Y)=1+2^(e-1)(3Y-17). The condition 3^a|N(Y) defines a class modulo3^(a-1) extending Ystar. For each s>=84 this class is compatible with Y=5+4^s U, U positive odd, and contains arbitrarily large original positive integer sources. On every sufficiently large such source, h=2^a N(Y)/3^a-1 satisfies 0<h<n and its native word O^a E^(e-1) reaches 3Y-17. This proves nonempty deeper guards, not coverage of the full original progression.
status: proved
tier: 0
depends_on: [L8244]
created: 2026-10-28T01:11:29Z
updated: 2026-10-28T03:34:59Z
---

# A long inverse clause pays on a compatible deeper ternary guard

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8246_deep_guard_inverse_clause/_proof|_proof]]: A compact ternary lift constructs a very long but finite native inverse clause on a nonempty deeper source guard.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification, formalization, or solution of the Collatz conjecture is claimed.

**Scope.** Use the r=13,q=5 source progression Y=Ystar mod3^273 of L8244. The finite even exponent e retained in Conventions satisfies 4^(e/2)=-2/(3Ystar-17) mod3^274. Put a=2e+9 and N(Y)=1+2^(e-1)(3Y-17). The condition 3^a|N(Y) defines a class modulo3^(a-1) extending Ystar. For each s>=84 this class is compatible with Y=5+4^s U, U positive odd, and contains arbitrarily large original positive integer sources. On every sufficiently large such source, h=2^a N(Y)/3^a-1 satisfies 0<h<n and its native word O^a E^(e-1) reaches 3Y-17. This proves nonempty deeper guards, not coverage of the full original progression.

**Conventions.** The field `detour` in the shared witness file specifies e by its
integer value and 273 ternary lifting digits for e/2. Its final native
word is certified by the symbolic formula, not literally expanded.
Ystar is the unique reachable residue modulo 3^273 defined in the proof.

The shared exact input is
`wiki/research/models_computation/relational_induction/paired_refill/evidence/assets/words.json`.

**Dependency roles.** [[theory/models_computation/relational_induction/L8244_unbounded_bank_separation/_index|L8244 supplies the actual separation family and its unchanged source price]].

**Consumer.** [[research/models_computation/relational_induction/paired_refill/_index|The paired-refill calculus]]
uses this result at its displayed scope and retains the open complete
guard-coverage and decreasing-trace obligations.

The underlying r=13 sources also have an earlier elementary smaller
head. This clause tests a different inverse-word construction; its
nonempty deeper class is not an uncovered convergence residual. The
[[research/models_computation/relational_induction/prefix_grafts/_index|r=15 prefix-graft analysis]]
states the corrected residual and a compatible287-digit version of
this construction.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/paired_refill/evidence/main.py
```

[[research/models_computation/relational_induction/paired_refill/evidence/_index|The exact evidence specification]]
distinguishes finite word certificates and calibrations from the mathematical
arguments that establish the unbounded quantifiers.

## Roadmap

The displayed proposition is complete at author standing. The linked
research explains the remaining coverage and trace problem; this card
asserts no solution of that problem.
