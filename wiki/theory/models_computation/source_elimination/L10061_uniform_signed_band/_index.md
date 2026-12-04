---
name: theory/models_computation/source_elimination/L10061_uniform_signed_band
desc: "Uniform signed native maps and their exact nearest-integer correspondence, with the necessary ceiling-offset range."
tags: []
sources: []
id: L10061
statement: "For coprime integers p>q>=2 put h=p-q and define M(2qj+delta)=2pj+delta for integers j and delta in {-1,1}, undefined outside these two residue classes. There is an infinite positive integral M orbit other than the fixed point 1 if and only if some real eta>0 satisfies ||eta*(p/q)^n||<1/p for every n>=0. This is an all-invariant-class equivalence. Each M orbit preserves sigma modulo 2h. For every integer r with 1-q<=r<=-1, sigma=2h*u-(2r+1) conjugates the ceiling map u -> ceil(pu/q), stopped unless pu modulo q is r or r+1, to the corresponding invariant class of M."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:00:38Z
updated: 2026-10-28T22:13:47Z
---

# theory/models_computation/source_elimination/L10061_uniform_signed_band

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10061_uniform_signed_band/_proof|_proof]]: Uniform signed native maps and their exact nearest-integer correspondence, with the necessary ceiling-offset range.

***

For coprime integers p>q>=2 put h=p-q and define M(2qj+delta)=2pj+delta for integers j and delta in {-1,1}, undefined outside these two residue classes. There is an infinite positive integral M orbit other than the fixed point 1 if and only if some real eta>0 satisfies ||eta*(p/q)^n||<1/p for every n>=0. This is an all-invariant-class equivalence. Each M orbit preserves sigma modulo 2h. For every integer r with 1-q<=r<=-1, sigma=2h*u-(2r+1) conjugates the ceiling map u -> ceil(pu/q), stopped unless pu modulo q is r or r+1, to the corresponding invariant class of M.

The [proof](_proof.md) is author-recorded, tier 0; no independent
verification or whole-target conclusion is asserted.



The correspondence is a representation theorem, not a nearest-integer exclusion. The three native specializations and their published problem interfaces are stated in [[research/models_computation/native_quotient/_arithmetic_survivors|the arithmetic-survivor analysis]].

From the repository root run
`uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part closure`.
The finite exact checks test the stated constructions and counterexamples;
the universal conclusions use the written argument.

## Roadmap

The displayed statement is proved at author scope. The
[[research/models_computation/native_quotient/_index|general original-priced selector and same-integer exhaustion]]
remain open; this result does not supply either obligation.
