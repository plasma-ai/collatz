---
name: theory/models_computation/sparse_transport/L5189_positive_stopped_boundary_transport
title: "L5189: Positive stopped occupation and the failed weight restart"
desc: "The exact shadow family has uniformly bounded positive prefix occupation, but its boundary measure cannot be bounded by a fixed multiple of the original weight."
tags: []
sources: []
id: L5189
statement: "Let F be the complete original family in L5188 and stop each source at its boundary X after h(n)=19+2p+q quotient steps. With a(j,v)=2^-j v^-2, its positive stopped occupation P_N has ell2 norm at most (4/N0)[20+13(ln N0+1)/(25 ln2)], uniformly in N. This includes all diagonal and merger terms. The boundary pushforward b0 retains each original weight, and the full occupation splits formally as P_infinity+sum_t L^t b0. There is no finite C with b0<=C*a: for r=1 and fixed p=1, b0(pi(X))/a(pi(X))>50*(9/8)^(2q) for arbitrarily large q. No estimate for the positive boundary tail is asserted."
status: proved
tier: 0
depends_on: ["L5188", "L5184"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:59:04Z
---

# L5189: Positive stopped occupation and the failed weight restart

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5189_positive_stopped_boundary_transport/_proof|_proof]]: The exact shadow family has uniformly bounded positive prefix occupation, but its boundary measure cannot be bounded by a fixed multiple of the original weight.

***

Let F be the complete original family in L5188 and stop each source at its boundary X after h(n)=19+2p+q quotient steps. With a(j,v)=2^-j v^-2, its positive stopped occupation P_N has ell2 norm at most (4/N0)[20+13(ln N0+1)/(25 ln2)], uniformly in N. This includes all diagonal and merger terms. The boundary pushforward b0 retains each original weight, and the full occupation splits formally as P_infinity+sum_t L^t b0. There is no finite C with b0<=C*a: for r=1 and fixed p=1, b0(pi(X))/a(pi(X))>50*(9/8)^(2q) for arbitrarily large q. No estimate for the positive boundary tail is asserted.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5188_injective_shadow_boundary/_index|L5188 supplies the complete family, original clocks and injective boundary pushforward]]; [[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|L5184 supplies the exact initial height and terminal-P valuation]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exact exit and boundary evidence]] reconstructs the stated finite certificates;
the universal conclusions use the written reductions, not sampling.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its application
to every original remains open in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|the positive boundary transport sketch]].
