---
name: theory/models_computation/relational_induction/L8270_fixed_core_price_region
desc: "A fixed incoming native core admits exactly sixteen inverse OOE copies and has an exact finite region of original-price validity."
id: L8270
statement: "In the full native source family n=0 modulo 9, W=OOE V^r B^(7t) P, r>=37,t>=1, of L8261, let k be the endpoint and let G be the length-74, 47-odd word displayed in the proof, with carry C_G. Then z0=(2^74*(2k+1)-C_G)/3^47 is positive integral and v3(z0+5)=32. For exactly j=0,...,16, m_j=(8/9)^j*(z0+5)-5 is integral and follows (OOE)^j G to 2k+1. The helper m_16 is below every corresponding original n exactly in the parameter region (t=1,37<=r<=52), (t=2,37<=r<=47), (t=3,37<=r<=43), (t=4,37<=r<=39); outside it all these helpers exceed n. On the complementary mixed departure k+1=2^s w, s>=2, w odd, 3^(s-1)w=1 modulo 4, the further word O^(s+1) EE from 2k+1 meets the source word O^s EO from k. This is a statement about this core only."
status: proved
tier: 0
depends_on: [L8261, L8262]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:07:31Z
---

# theory/models_computation/relational_induction/L8270_fixed_core_price_region

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8270_fixed_core_price_region/_proof|_proof]]: A fixed incoming native core admits exactly sixteen inverse OOE copies and has an exact finite region of original-price validity.

[[theory/models_computation/relational_induction/L8270_fixed_core_price_region/evidence/_index|evidence/]]: Exact retained checks for L8270, with infinite scope supplied by its proof.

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
uv run --no-sync python wiki/theory/models_computation/relational_induction/L8270_fixed_core_price_region/evidence/main.py
```

## Roadmap

The stated claim has no open proof obligation at author scope.
Independent review remains unperformed. Universal guard coverage and a
sound global decreasing trace remain open in the linked construction.
