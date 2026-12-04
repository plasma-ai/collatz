---
name: theory/models_computation/annular_gluing/L9323_uniform_future_window_height_four
title: "Uniform height four for a future comparison window"
desc: "A 256-digit native word has no nonzero height-four annihilator on its specified future window."
tags: []
sources: []
id: L9323
statement: "For every N>=3 and every N-step integer path 128y_(i+1)=243y_i+115epsilon_i with binary digits epsilon_i and one positive source y0=106 modulo 115, put K=N-1 and d=floor(3K/4). There is a nonzero integer vector b=(b0,...,bd) of l1 norm at most 4 such that sum_j b_j epsilon_(k-j)=0 for every d<k<K."
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:34:49Z
---

# Uniform height four for a future comparison window

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9323_uniform_future_window_height_four/_refutation|_refutation]]: Exact author-recorded argument with its hypotheses and limitations.

***

**Refuted as stated.** The exact native witness and argument follow below.

For every N>=3 and every N-step integer path 128y_(i+1)=243y_i+115epsilon_i with binary digits epsilon_i and one positive source y0=106 modulo 115, put K=N-1 and d=floor(3K/4). There is a nonzero integer vector b=(b0,...,bd) of l1 norm at most 4 such that sum_j b_j epsilon_(k-j)=0 for every d<k<K.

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
