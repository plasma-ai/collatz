---
name: theory/models_computation/relational_induction/L8267_unbounded_escape_clause
desc: "An unbounded native mixed-state escape has an asynchronous helper paid at the unchanged original price."
id: L8267
statement: "Let V=OOOOEOOOEEE, B=EO V^5, P=OOEOOEEEOOEOEEEO and W=OOE V^r B^(7t) P with r>=37,t>=1. Suppose a positive n divisible by 9 follows W to k, k+1=2^s w with s>=2 and w odd, u=(3^(s-1)w-1)/4 is integral, and u+1=2^(3q)z with q>=0,z odd. Put a=2q+2, M=3^a z and lambda=3^(7r+252t+10)/2^(11r+399t+19). If M=183 modulo 256, then z has ternary valuation one, m=2^(a-1)(z/3)-1 is a positive integer, and n along W O^s EO (OEO)^q EEEEOOEO meets m along O^(a-1) E O^5 EE at Z=(3^(a+3)z+179)/256. If 3^(s-2)lambda<=2^(q+s), then m<n. For every fixed r,t,s there are arbitrarily large qualifying q and an infinite native original progression for each. For fixed r>=38,t,s these clauses include hard originals with Z/n unbounded as q increases. No unconditional convergence of all helpers is asserted."
status: proved
tier: 0
depends_on: [L8261, L8262, L8263]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:07:31Z
---

# theory/models_computation/relational_induction/L8267_unbounded_escape_clause

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8267_unbounded_escape_clause/_proof|_proof]]: An unbounded native mixed-state escape has an asynchronous helper paid at the unchanged original price.

[[theory/models_computation/relational_induction/L8267_unbounded_escape_clause/evidence/_index|evidence/]]: Exact retained checks for L8267, with infinite scope supplied by its proof.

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
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8267_unbounded_escape_clause/evidence/main.py
```

## Roadmap

The stated claim has no open proof obligation at author scope.
Independent review remains unperformed. Universal guard coverage and a
sound global decreasing trace remain open in the linked construction.
