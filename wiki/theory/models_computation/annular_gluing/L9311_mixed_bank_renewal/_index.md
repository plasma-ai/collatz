---
name: theory/models_computation/annular_gluing/L9311_mixed_bank_renewal
title: "Automatic reuse of the mixed continuation certificate"
desc: "The proposed sufficient renewal inequality fails at the actual native path 9 to 7 to 11."
tags: []
sources: []
id: L9311
statement: "For every positive odd p>1 satisfying the source-clock premise of L9306, let K=3(p+5)+12bitlength(p+5)+36 and let (s,n,lambda) be the elapsed time, final odd state and original scale 2^A_s/3^s at the end of its L9306 stopped continuation. If n>1, then K>=s+3lambda(n+5)+12bitlength(n+5)+36."
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T14:00:00Z
updated: 2026-10-28T14:27:56Z
---

# Automatic reuse of the mixed continuation certificate

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9311_mixed_bank_renewal/_refutation|_refutation]]: Complete author-recorded argument at the exact scope of the owning statement.

[[theory/models_computation/annular_gluing/L9311_mixed_bank_renewal/evidence/_index|evidence/]]: Deterministic exact checks with their finite domain and limitations stated by the shared evidence owner.

***

The [refutation](_refutation.md) keeps the actual original scale. It
defeats reuse of this sufficient certificate, not solvency of K on an
arbitrary later native path and not the conditional
[[theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/_index|stopped continuation theorem]].

## Roadmap

The statement is refuted. A different resource must pay renewal without
repurchasing its clock or mass allowance. The
[[research/models_computation/annular_gluing/coupled_payment/continuation_clock|continuation sketch]] keeps that gap open.


## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9311_mixed_bank_renewal/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact
finite coverage. Tests of a supplier do not prove its uniform version.
