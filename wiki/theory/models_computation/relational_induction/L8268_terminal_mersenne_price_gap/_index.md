---
name: theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap
desc: "A full native source family has an explicitly certified smaller helper while two natural Mersenne substitutions remain above the original price."
id: L8268
statement: "Fix r=38,t=1,s=2,q=20,a=42 and W=OOE V^r B^(7t) P with V=OOOOEOOOEEE, B=EO V^5, P=OOEOOEEEOOEOEEEO. Write its affine data as (3^K,C,2^L), put d=3^(a+s-1), A=2^(s+3q+2), B0=A-2^s*3^(a+1)-d, N=K+a+s+1=573, and let e range over sufficiently large positive representatives of 2^e=(d*C*2^(-L)-B0)/A modulo 3^N. Define z=(2^e+1)/3^a, k=(A*2^e+B0)/d, and n=(2^L*k-C)/3^K. These are positive ordinary integers, n=0 modulo 9 follows W natively to k, and the complementary mixed state has u+1=2^(3q)z. The source reaches X=2^e-6. The integer m=2^(a+1)(2^e+1)/3^(a+1)-1 is below n and follows O^(a+1) E^e to 1. The source X follows EOEE O^(e-4) to 3^(e-3)-1 and co-orbits ell=2^(e-3)-1 and ell2=2^(e-4)-1, but ell2>n. The original has no descent through floor(log2 n). This does not exclude another original-paid closure and supplies no counterexample to B2 or convergence."
status: proved
tier: 0
depends_on: [L8261, L8264]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:03:37Z
---

# theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap/_proof|_proof]]: A full native source family has an explicitly certified smaller helper while two natural Mersenne substitutions remain above the original price.

[[theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap/evidence/_index|evidence/]]: Exact retained checks for L8268, with infinite scope supplied by its proof.

***

The [proof](_proof.md) establishes the stated native identities and their
exact original-price scope. Every parameter denotes an ordinary integer.
The result is author-recorded, tier 0; no independent or Lean warrant
is claimed. It is not a proof or refutation of convergence.

[[research/models_computation/relational_induction/original_price_clauses/_index|The original-price construction]] uses this result
with its displayed hypotheses. Its remaining coverage and global-trace
obligations are separate from the theorem.

## Evidence and standing

The entire stated r=38,t=1 family has another original-paid closure
from [[theory/models_computation/relational_induction/L8270_fixed_core_price_region/_index|L8270's fixed-core region]],
as the [[research/models_computation/relational_induction/original_price_clauses/terminal_ladders|explicit complementary composition]]
shows. This leaves the two price obstructions in this claim intact;
they are not an uncovered guard for the full clause bank.


The [evidence specification](evidence/_index.md) identifies the finite
checks and the mathematical argument carrying the infinite quantifiers.
From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap/evidence/main.py
```

## Roadmap

The stated claim has no open proof obligation at author scope.
Independent review remains unperformed. Universal guard coverage and a
sound global decreasing trace remain open in the linked construction.
