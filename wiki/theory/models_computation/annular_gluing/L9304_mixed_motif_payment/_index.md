---
name: theory/models_computation/annular_gluing/L9304_mixed_motif_payment
title: "One-original payment through a mixed-motif exit"
desc: "A coupled carry cap and an explicit source-clock premise pay every accepted prefix and the first incompatible native edge."
tags: []
sources: []
id: L9304
statement: "Fix a positive odd integer p>1. Suppose every complete initial concatenation of f=(1,2) and g=(1,1,2,2) on its native odd 3n+1 orbit, of weight h=#f+2#g, satisfies p+5>=2^h. Put L=bitlength(p+5), K=2(p+5)+12L+24, j(n)=floor(log2 n), x_t=2^A_t/3^t and S_t=x_t*n_t. The path through its first valuation incompatible with an initial f/g word is finite, and H_t=K-t-8j(n_t) satisfies H_t>=S_t+x_t and H_t-H_(t+1)=1+8(j(n_(t+1))-j(n_t)) at every step through that exit. L9283 therefore realizes compatible positive odd centers and matched exchange liabilities on that stopped path from one original bank."
status: proved
tier: 0
depends_on: [L9283]
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T14:27:56Z
---

# One-original payment through a mixed-motif exit

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9304_mixed_motif_payment/_proof|_proof]]: Original-weighted carry packing bounds the mass; a source clock bounds time and height, including the first exit liability.

[[theory/models_computation/annular_gluing/L9304_mixed_motif_payment/evidence/_index|evidence/]]: Exact retained checks with the finite domain and conditional scope stated on the owning claim.

***

The [proof](_proof.md) retains the actual scale at every motif change and
prepays the first incompatible edge. The uniform source-clock premise is
[[theory/models_computation/annular_gluing/L9302_mixed_motif_clock/_index|MC2, still open]].
The premise is known for every p+5<2^84 by
[[theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock/_index|the finite source theorem]],
so the stopped bank is unconditional on that finite source range.

**Dependency role.**
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]]
lifts the integer reserve to integral centers and cancels each exchange
against exactly its matched liability.

An L5000 maximal climb may continue beyond the paid exit. This theorem
does not cover that continuation or permit restarting its bank.
[[theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/_index|L9306]]
uses a larger bank chosen at the same original to include the following
falling tail and one rise. Arbitrary continuation remains open; neither
stopped theorem proves convergence on the finite source range.

## Standing and verification

Author-recorded, tier 0; conditional on the explicitly stated clock premise.
No independent review or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9304_mixed_motif_payment/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]]
includes fixed originals and aperiodic examples through their actual exits.

## Roadmap

The stopped consumer is complete. The
[[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|mixed-motif sketch]]
keeps uniform MC2 and the payment for arbitrary post-exit continuation
as separate open links.
