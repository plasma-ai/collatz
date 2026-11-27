---
name: theory/g2_divergence/L11806_paired_ternary_zero_boundary/evidence
title: Evidence for L11806
desc: Exhaustive finite boundary certificates for all 30 paired source prefixes.
tags: []
sources: []
created: '2026-10-29T07:10:42Z'
updated: 2026-10-29T07:12:14Z
---

# Evidence for L11806

[[theory/g2_divergence/L11806_paired_ternary_zero_boundary/_index|..]]

[[theory/g2_divergence/L11806_paired_ternary_zero_boundary/evidence/main.py|main.py]]: ...

***

The default command runs every stated finite obligation; `--quick` has the
same coverage. A few seconds and below 1 GiB. All arithmetic is integer or rational.
Failed checks exit nonzero, including under `python -O`.

```sh
uv run --no-sync python wiki/theory/g2_divergence/L11806_paired_ternary_zero_boundary/evidence/main.py
```

Run from the repository root. Dependencies: Python standard library and the repository tools package.

Exact mathematical inputs are in `assets/`; the checker reconstructs the
claimed properties rather than accepting saved success output. It writes no
products into the source tree. The owning proof supplies the infinite
reasoning and the boundary of the computational scope. These are author
checks, not independent review.
