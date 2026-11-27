---
name: theory/models_computation/L11904_native_integer_state_certificates
desc: "A qualified finite integer-state certificate excludes a positive native continuation, and informative filters detect every failed native guard."
tags: []
sources: []
id: L11904
statement: |
  For binary9/8 native increments f and any finite family of integer length-n filters B, set X_t=B f^(t), Phi_t=B delta^(t); then8X_(t+1)=9X_t+Phi_t. From a known native prefix and zero filtered state, retain the full digit window and integer state, accepting an appended bit exactly when the next state is integral. If the entire reachable graph is finite and every infinite path spells eventually periodic digits, no positive ordinary eternal source can have that entrance; outdegree at most one is a sufficient condition on a fully explored finite graph. Caps and arbitrary finite branching graphs are not certificates. For an informative filter c, a_c=8^(n-1)c(9/8) is a nonzero integer and8^n c(E)f_t=a_c g_t+b_t with b_t integral on every formal rational binary orbit. If g_tau is its first noninteger value and v_2(g_tau)=-u,1<=u<=3, then an integral filtered state at tau+j requires u+3j<=v_2(a_c). Thus failure is detected within at most n+floor(v_2(a_c)/3)+1 further appended digits; an odd final coefficient detects the first newly appended failed guard immediately. Given a compatible positive ordinary initial root and an informative family, infinite integral-state paths are exactly that source's native continuations. The uninformative filter8x-9 does not have this property.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T05:31:31Z
updated: 2026-10-30T05:31:31Z
---

# theory/models_computation/L11904_native_integer_state_certificates

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11904_native_integer_state_certificates/_proof|_proof]]: Exact full-state transition, periodic-tail exclusion and the valuation price of native guard exposure.

***

**Standing.** Author-recorded proof, tier0. This is a conditional
certificate and an exact guard interface, not a universal termination
theorem. The construction and proof are in [_proof.md](_proof.md).

[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/_index|The research owner retains the missing affordable-family and full-graph coverage inputs]].

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/source_pricing/modular_lattices/evidence/main.py
```

The evidence includes the ordinary1927 cubic zero entrance, graph caps,
the uninformative branching graph, coefficient masking, and actual
full-digit positive controls. The1927 entrance has m=0; it is not an
affordable positive-m asymptotic fixture.

## Roadmap

The stated consumer and guard relation are complete at author standing.
Source-qualified coverage by affordable certified graphs remains open.
