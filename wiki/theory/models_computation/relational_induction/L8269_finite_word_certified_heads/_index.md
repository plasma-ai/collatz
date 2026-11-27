---
name: theory/models_computation/relational_induction/L8269_finite_word_certified_heads
desc: "Every finite source word can occur beside a positively certified generic head; full top-bit provenance is additional information."
id: L8269
statement: "For the shortcut 3x+1 map, every finite native parity word F is the initial word of a positive integer y that subsequently reaches 2 using only even steps. For every integer k>=1 and finite word W there is a positive explicitly convergent y such that y+3^k has initial word W. If k may vary, y<3^k can also be imposed. The same statements with displacement a^k hold for the native maps (ax+c)/2 on odd inputs and x/2 on even inputs, for (a,c)=(3,-1) and (5,1). These are finite-word realizations by separate ordinary integers, not assertions that the pair arises from a hard top-bit original or that an infinite word has a convergent realization."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:07:31Z
---

# theory/models_computation/relational_induction/L8269_finite_word_certified_heads

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8269_finite_word_certified_heads/_proof|_proof]]: Every finite source word can occur beside a positively certified generic head; full top-bit provenance is additional information.

[[theory/models_computation/relational_induction/L8269_finite_word_certified_heads/evidence/_index|evidence/]]: Exact retained checks for L8269, with infinite scope supplied by its proof.

***

The [proof](_proof.md) establishes the stated native identities and their
exact original-price scope. Every parameter denotes an ordinary integer.
The result is author-recorded, tier 0; no independent or Lean warrant
is claimed. It is not a proof or refutation of convergence.

[[research/models_computation/relational_induction/original_price_clauses/_index|The original-price construction]] uses this result
with its displayed hypotheses. Its remaining coverage and global-trace
obligations are separate from the theorem.

## Evidence and standing

The [evidence specification](evidence/_index.md) identifies the finite
checks and the mathematical argument carrying the infinite quantifiers.
From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8269_finite_word_certified_heads/evidence/main.py
```

## Roadmap

The stated claim has no open proof obligation at author scope.
Independent review remains unperformed. Universal guard coverage and a
sound global decreasing trace remain open in the linked construction.
