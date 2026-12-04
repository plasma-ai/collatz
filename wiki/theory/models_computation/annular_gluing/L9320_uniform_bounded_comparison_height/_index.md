---
name: theory/models_computation/annular_gluing/L9320_uniform_bounded_comparison_height
title: "Uniform height 128 for binary comparisons"
desc: "A 4096-digit native word forces comparison height at least 129 at degree 3072."
tags: []
sources: []
id: L9320
statement: "For every finite binary word of length N realized by one positive integer y=106 modulo 115 under 128y_next=243y+115epsilon, there exist integer polynomials A,B with B nonzero, degrees at most floor(3N/4), ||B||_1<=128, and BF_N-A divisible by X^N."
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:34:49Z
---

# Uniform height 128 for binary comparisons

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9320_uniform_bounded_comparison_height/_refutation|_refutation]]: Exact author-recorded argument with its hypotheses and limitations.

***

**Refuted as stated.** The exact native witness and argument follow below.

For every finite binary word of length N realized by one positive integer y=106 modulo 115 under 128y_next=243y+115epsilon, there exist integer polynomials A,B with B nonzero, degrees at most floor(3N/4), ||B||_1<=128, and BF_N-A divisible by X^N.

## Scope and verification

The [refutation](_refutation.md) is author-recorded, tier 0. No independent review or Lean warrant is claimed.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|whole original-bank sketch]] distinguishes this result
from the unresolved global payment and source-selection requirements.
The [[research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/_index|exact evidence suite]] states its finite domain,
inputs and limitations. It runs with:

```sh
uv run --no-sync python -O wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/main.py
```

## Roadmap

The stated proposition is closed at author-recorded scope. The whole original-bank bound remains open.
