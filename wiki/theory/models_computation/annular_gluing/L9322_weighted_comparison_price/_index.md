---
name: theory/models_computation/annular_gluing/L9322_weighted_comparison_price
title: "Weighted source price and exact reuse of a comparison"
desc: "Exact coefficient weights price nonzero dividends; shifting a reused comparison preserves its source bound."
tags: []
sources: []
id: L9322
statement: "Put P=243, Q=128, R=115. On an N-step positive integer path Qy_next=Py+R epsilon with binary digits, let integer A,B, B nonzero, have row degree r<N and BF_N-A divisible by X^N. Define U=P^r B(Q/P), V=P^r A(Q/P), D=Py_0 U+RV and T=P sum_j |b_j| Q^j P^(r-j). Then Q^N divides D and |D|<=T(y_0+1), so D nonzero implies y_0+1>=Q^N/T. If a comparison at length L is shifted to (X^ell A,X^ell B) on an extension of the same original to N=L+ell, then D_new=Q^ell D_old and T_new=Q^ell T_old; its normalized dividend and source bound are unchanged."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:34:49Z
---

# Weighted source price and exact reuse of a comparison

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9322_weighted_comparison_price/_proof|_proof]]: Exact author-recorded argument with its hypotheses and limitations.

***

Put P=243, Q=128, R=115. On an N-step positive integer path Qy_next=Py+R epsilon with binary digits, let integer A,B, B nonzero, have row degree r<N and BF_N-A divisible by X^N. Define U=P^r B(Q/P), V=P^r A(Q/P), D=Py_0 U+RV and T=P sum_j |b_j| Q^j P^(r-j). Then Q^N divides D and |D|<=T(y_0+1), so D nonzero implies y_0+1>=Q^N/T. If a comparison at length L is shifted to (X^ell A,X^ell B) on an extension of the same original to N=L+ell, then D_new=Q^ell D_old and T_new=Q^ell T_old; its normalized dividend and source bound are unchanged.

## Scope and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review or Lean warrant is claimed.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|whole original-bank sketch]] distinguishes this result
from the unresolved global payment and source-selection requirements.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/_index|exact evidence suite]] states its finite domain,
inputs and limitations. It runs with:

```sh
uv run --no-sync python -O wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/main.py
```

## Roadmap

The stated proposition is closed at author-recorded scope. The whole original-bank bound remains open.
