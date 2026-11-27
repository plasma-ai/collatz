---
name: theory/models_computation/sparse_transport/L5178_pade_margin_counterexamples
title: "L5178: Exact failures of three positive Pad\u00e9 margins"
desc: "Primitive evaluated forms for the stated direct, paired and even-denominator constructions have negative valuation-minus-height margins on legal finite prefixes."
tags: []
sources: []
id: L5178
statement: "For the exact coefficient streams and approximants defined on this card, primitive integer forms AH-B have (height bit length, exact v2) equal to (1374,1233) for the retained irregular direct code at degrees (21,14); (1965,1964) for the period-two perturbed affine direct code at (24,16); (1482,1404) for its paired scalar series at (9,6); and (4017,4009) for its common even denominator with m=52,s=13. In each case the least remainder valuation is unique and lies below a certified bound for every omitted term. Thus a uniformly positive valuation-minus-height bound is false for each displayed construction. These witnesses do not exclude other shapes, subsequences, or approximation methods."
status: proved
tier: 0
depends_on: ["L5170"]
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:53:05Z
---

# L5178: Exact failures of three positive Padé margins

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5178_pade_margin_counterexamples/_proof|_proof]]: Exact primitive integer pairs and unique least remainder terms refute the stated uniform positive margins without ruling out other approximants.

***

For the exact coefficient streams and approximants defined on this card, primitive integer forms AH-B have (height bit length, exact v2) equal to (1374,1233) for the retained irregular direct code at degrees (21,14); (1965,1964) for the period-two perturbed affine direct code at (24,16); (1482,1404) for its paired scalar series at (9,6); and (4017,4009) for its common even denominator with m=52,s=13. In each case the least remainder valuation is unique and lies below a certified bound for every omitted term. Thus a uniformly positive valuation-minus-height bound is false for each displayed construction. These witnesses do not exclude other shapes, subsequences, or approximation methods.

**Dependency roles.** The finite calculations use only the rational coefficient streams and approximation definitions below. No irrationality theorem is assumed. [[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|L5170 supplies positive original representatives for the finite code prefixes]], explaining their relevance to integer transport.

## Conventions and exact inputs

For a center sequence k_i>=19 put K_n=sum_(i=1)^n k_i,
`f_n=2^(K_n+11n)/3^K_n` and H(X)=sum f_n X^n. The direct Padé
construction has Q(0)=1, deg Q<=n, and deg P<=m, with coefficients
m+1,...,m+n of QH equal to zero. Evaluate at X=1 and clear Q(1),P(1)
to a primitive integer pair A,B. Height means
`bit_length(max(|A|,|B|))`.

The irregular sequence is the exact 96-term list in
`wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/assets/pade_witnesses.json`.
Every later extension with centers at least 19 has the same certified
least valuation. The perturbed affine sequence is
`k_i=20+(i-1)+(-1)^(i-1)`.

For the paired construction use `g_n=f_(2n)+f_(2n+1)` and apply the
same Padé equations to sum g_n X^n. For the common even denominator,
put q=c=2/3, u=2048(2/3)^20,

    H_0(X)=sum_(t>=0)c^[t odd]q^(t(t-1)/2)X^t,
    Q_(m,s)(X)=sum_(j=0)^s(-1)^j[s;j]_(q^2)q^(j(2m-j))X^(2j).

Take P as the degree-m truncation of QH_0, evaluate Q,P at u, and
reduce to primitive A,B. The bracket denotes the Gaussian binomial.
The proof supplies the cancellation identities and exact tail certificates.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The mathematical argument and its exact
scope are retained in that proof. Finite checks are supplied by
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/_index|the return-code evidence]], whose checks do not
establish the universal statements by themselves. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its use and the
unresolved all-code and occupation estimates are set out in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|the arithmetic of changing return codes]].
No convergence theorem or all-source occupation bound is claimed here.
