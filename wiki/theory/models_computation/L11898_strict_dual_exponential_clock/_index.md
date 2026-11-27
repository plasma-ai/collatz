---
name: theory/models_computation/L11898_strict_dual_exponential_clock
desc: "Strict dual binary clocks can have exponentially expensive final directions and height-one source charges."
tags: []
sources: []
id: L11898
statement: |
  For every ell>=11 set b=ell-1, a=ell-6, m=2ell-1. Start with period p(x)=1 and extend by e^0_(j+ell)-e^0_j=1_(j=a mod b) to length3m, then flip its penultimate digit from0 to1. The word is binary, and y=S_ell S_(ell-1), padded to length m, satisfies y^T Q=(1,...,1,2)>0. Thus ker Q has no nonzero nonnegative vector. Its last sup-norm successive minimum is at least T, while m-1 independent directions have height1, where T is the exponent of Z[x]/(S_ell,1-x^5+x^6). There exist fixed c>0,M>1 such that T^6>=c M^ell for every ell>=11. At every positive integer binary9/8 realization the height-one vector P=(x-1)y has P.f>=8^m, so the actual source bill B_(m,2m)<1. This refutes polynomial completion bounds on arbitrary strict-dual binary chains, not an eventual exponential bound with arbitrary prefactor.
status: proved
tier: 0
depends_on: [L11897]
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11898_strict_dual_exponential_clock

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11898_strict_dual_exponential_clock/_proof|_proof]]: Strict dual binary clocks can have exponentially expensive final directions and height-one source charges.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E9 exclusion or Collatz boundedness proof is claimed.

For every ell>=11 set b=ell-1, a=ell-6, m=2ell-1. Start with period p(x)=1 and extend by e^0_(j+ell)-e^0_j=1_(j=a mod b) to length3m, then flip its penultimate digit from0 to1. The word is binary, and y=S_ell S_(ell-1), padded to length m, satisfies y^T Q=(1,...,1,2)>0. Thus ker Q has no nonzero nonnegative vector. Its last sup-norm successive minimum is at least T, while m-1 independent directions have height1, where T is the exponent of Z[x]/(S_ell,1-x^5+x^6). There exist fixed c>0,M>1 such that T^6>=c M^ell for every ell>=11. At every positive integer binary9/8 realization the height-one vector P=(x-1)y has P.f>=8^m, so the actual source bill B_(m,2m)<1. This refutes polynomial completion bounds on arbitrary strict-dual binary chains, not an eventual exponential bound with arbitrary prefactor.

The argument is in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/_index|The research owner states the full conditional consumer, scope limits and unresolved source-price supplier]].

**Dependency roles.** [[theory/models_computation/L11897_boundary_clock_primitive_quotient/_index|L11897 supplies the primitive coordinate and integer-basis construction]].

## How to verify

Read the argument and run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/primitive_quotients/evidence/main.py
```

The evidence index states the exact finite coverage; it does not prove the open universal supplier.

## Roadmap

The stated result is complete at author standing. The universal source-qualified supplier and the separate arbitrary-endpoint DEPTH and matching FAST inputs remain open.
