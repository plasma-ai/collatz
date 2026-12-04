---
name: theory/models_computation/annular_gluing/L9306_mixed_falling_continuation
title: "One-bank payment after a mixed exit"
desc: "A conditional mixed bank extends through any following falling tail and one rise, including a terminal liability."
tags: []
sources: []
id: L9306
statement: "Fix a positive odd integer p>1. Assume p+5>=2^h for every complete initial f=(1,2), g=(1,1,2,2) word of weight h=#f+2#g on its native odd 3n+1 orbit. Continue through the first incompatible edge, then through every subsequent edge of valuation at least 2 until hitting 1 or encountering valuation 1; in the latter case include that one edge and stop. This stopped path is finite. With L=bitlength(p+5), K=3(p+5)+12L+36, x_t=2^A_t/3^t, S_t=x_t*n_t and j(n)=floor(log2 n), the integer H_t=K-t-8j(n_t) satisfies H_t>=S_t+x_t throughout the path and H_t-H_(t+1)=1+8(j(n_(t+1))-j(n_t)) on each edge. Hence L9283 realizes compatible positive odd centers and matched exchange liabilities from one original bank."
status: proved
tier: 0
depends_on: [L9304, L9283]
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:27:56Z
---

# One-bank payment after a mixed exit

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/_proof|_proof]]: Complete author-recorded argument at the exact scope of the owning statement.

[[theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/evidence/_index|evidence/]]: Deterministic exact checks with their finite domain and limitations stated by the shared evidence owner.

***

The [proof](_proof.md) uses the carried quantity W=x(n-1) and the integer
drop in height along three falling edges. The source-clock hypothesis is
[[theory/models_computation/annular_gluing/L9302_mixed_motif_clock/_index|MC2, still open in general]].

**Dependency roles.** [[theory/models_computation/annular_gluing/L9304_mixed_motif_payment/_index|L9304]]
supplies the paid mixed prefix, its exit mass and clock. The integral
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283 lift]] realizes the stated
reserve as compatible centers and matched liabilities.

The conclusion prices one stopped continuation. An unfinished climb beyond
the final rise remains unpaid. The proposed sufficient renewal inequality
[[theory/models_computation/annular_gluing/L9311_mixed_bank_renewal/_index|L9311]]
is refuted by the actual native path 9->7->11.

## Roadmap

This conditional extension is complete. The
[[research/models_computation/annular_gluing/coupled_payment/continuation_clock|whole continuation sketch]] separates its
finite domain from the open repeated-renewal and censored clock obligations.


## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact
finite coverage. Tests of a supplier do not prove its uniform version.
