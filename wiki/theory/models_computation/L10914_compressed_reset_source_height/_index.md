---
name: theory/models_computation/L10914_compressed_reset_source_height
title: "Uniform compressed height on the Thue reset tape"
desc: "A fully priced reset height bound with explicit original-source credit would exclude the stipulated tape, while leaving arbitrary H1 tapes open."
tags: []
sources: []
id: L10914
statement: |
  There is an explicitly computable finite function C(M)>=1 such that
  for every positive integer M and every length-i segment of the Thue
  reset tape with all positive integral endpoints and the exact terminal
  valuation convention of L10912, its bins satisfy
  Mmax_i<=C(M)16^n H_i^2((M)_*M_i)^(3/2), where
  Mmax_i=3^S_i M+E_i and n=1+number of bins.
  The same C(M) must work at every such i for that unchanged M.
status: open
depends_on: ["L10912"]
created: 2026-10-29T05:20:00Z
updated: 2026-10-29T05:20:33Z
---

# Uniform compressed height on the Thue reset tape

[[theory/models_computation/_index|..]]

***

This is RCSU-log. All i expanded terms, the original M, the full
odd 3-free M_i and the coefficient height of
[[theory/models_computation/L10912_grouped_reset_prices/_index|L10912]]
are retained. It is a separate variable-exponent assertion, not a
consequence of a collinear GE estimate.

## Roadmap

The quadratic conditional contradiction is proved in L10912. The
uniform estimate is missing. The exact 40-row input passes C(M)=1,
but supplies one finite history only. Arbitrary H1 source tapes,
cofinal selection, mixed phase and fixed-original stabilization, and
the existing paid L527 consumer remain separate gaps.

## Verification

Open. The finite tests do not establish a uniform constant, and no verification tier is claimed. The [[research/models_computation/source_sensitive_nonvanishing/evidence/_index|shared evidence]] retains the finite inputs and checks. From the repository root run `uv run --no-sync python wiki/research/models_computation/source_sensitive_nonvanishing/evidence/main.py`. Finite sources at different lengths are not one infinite ordinary source.
