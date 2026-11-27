---
name: theory/models_computation/source_elimination/L5485_binary_carry_coverage
desc: "Termination is equivalent to coverage by smaller literal companions with binary guards and nonpositive affine carry."
tags: []
sources: []
id: L5485
statement: "For T(n)=n/2 on even integers and T(n)=(3n+1)/2 on odd integers, every positive integer reaches 1 if and only if every n>=2 admits literal forward words w,u from n,m respectively, with m positive and T_w(n)=T_u(m), such that delta=d_w/d_u<1, beta=(s_w-s_u)/d_u<=0 and k<=q. Here T_v(x)=d_v x+s_v is the affine formula of a word v, t=length(w), r=length(u), q=#O(w), k=#O(u). Such a certificate has r<t and lifts to every N=n+2^t C, C>=0, with M=m+2^r 3^(q-k)C satisfying the same literal words and 0<M<N. If n reaches 1, a certificate can always be chosen with m=1 and u=(OE)^j for some j<=q."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-27T02:29:44Z
---

# theory/models_computation/source_elimination/L5485_binary_carry_coverage

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/_proof|_proof]]: A loop at 1 yields a binary carry certificate for each terminating positive source; literal smaller companions give the converse.

[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/evidence/_index|evidence/]]: Exact loop certificates, deep unchanged-source witnesses, quotient boundaries and complete native control cycles.

***

The [proof](_proof.md) is author-recorded at tier 0. This is an
equivalence with the full termination statement, not a proof of coverage
and not a weaker keystone. Its forward implication uses termination.

The binary guard language is therefore complete conditionally on the
target. The [finite witnesses](evidence/_index.md) also include literal
certificates before ordinary forward canonical-rank decrease. Their
existence does not supply a selector for all positive integers.

The result supplies the completeness interface used in
[[theory/models_computation/source_elimination/L5486_finite_clock_stages/_index|the finite-clock normalization and its residual limit]].
The open supplier is developed in
[[research/models_computation/recursive_source_guards/_carry_selection|the same-original carry comparison]].

## Roadmap

The coverage equivalence and lifting interface are closed at author
standing. An unconditional selector for every positive original remains
open in the linked research; the equivalence supplies no such selector.
