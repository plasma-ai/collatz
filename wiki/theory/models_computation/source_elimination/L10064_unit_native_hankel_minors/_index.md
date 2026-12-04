---
name: theory/models_computation/source_elimination/L10064_unit_native_hankel_minors
desc: "Arbitrarily large Hankel matrices of finite native ceiling carries have odd determinants, including all three specified block languages."
tags: []
sources: []
id: L10064
statement: "Let p>q>=2 be coprime and let c0 be an even integer with 0<=c0<=q-2. For every k>=1 there are arbitrarily large positive integers u_0 whose first 2k-1 stopped-ceiling carries are c_i=c0+1_(i=k-1), where q*u_(i+1)=p*u_i+c_i and the domain permits only carries c0,c0+1. Their k-by-k Hankel determinant det(c_(i+j))_(0<=i,j<k) equals (-1)^(k*(k-1)/2)*(1+c0*k), hence is odd. In particular such finite positive carry witnesses exist for (p,q,c0)=(9,8,0),(243,128,106),(2187,2048,0). No infinite positive survivor is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:00:38Z
updated: 2026-10-28T22:13:47Z
---

# theory/models_computation/source_elimination/L10064_unit_native_hankel_minors

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10064_unit_native_hankel_minors/_proof|_proof]]: Arbitrarily large Hankel matrices of finite native ceiling carries have odd determinants, including all three specified block languages.

***

Let p>q>=2 be coprime and let c0 be an even integer with 0<=c0<=q-2. For every k>=1 there are arbitrarily large positive integers u_0 whose first 2k-1 stopped-ceiling carries are c_i=c0+1_(i=k-1), where q*u_(i+1)=p*u_i+c_i and the domain permits only carries c0,c0+1. Their k-by-k Hankel determinant det(c_(i+j))_(0<=i,j<k) equals (-1)^(k*(k-1)/2)*(1+c0*k), hence is odd. In particular such finite positive carry witnesses exist for (p,q,c0)=(9,8,0),(243,128,106),(2187,2048,0). No infinite positive survivor is asserted.

The [proof](_proof.md) is author-recorded, tier 0; no independent
verification or whole-target conclusion is asserted.



These are ordinary positive finite witnesses, not a rational or 2-adic substitute for an infinite integer trajectory. They leave fixed-original eventual estimates open.

From the repository root run
`uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part analytic`.
The finite exact checks test the stated constructions and counterexamples;
the universal conclusions use the written argument.

## Roadmap

The displayed statement is proved at author scope. The
[[research/models_computation/native_quotient/_index|general original-priced selector and same-integer exhaustion]]
remain open; this result does not supply either obligation.
