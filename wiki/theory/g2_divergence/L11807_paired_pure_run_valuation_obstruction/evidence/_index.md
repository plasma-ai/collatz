---
name: theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/evidence
title: Evidence for L11807
desc: Derived-bound pure-run banks and exact inputs to the infinite source family.
tags: []
sources: []
created: '2026-10-29T07:10:42Z'
updated: 2026-10-29T07:12:14Z
---

# Evidence for L11807

[[theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/_index|..]]

[[theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/evidence/main.py|main.py]]: ...

***

The default command runs every stated finite obligation; `--quick` has the
same coverage. A few seconds and below 1 GiB. All arithmetic is integer or rational.
Failed checks exit nonzero, including under `python -O`.

```sh
uv run --no-sync python wiki/theory/g2_divergence/L11807_paired_pure_run_valuation_obstruction/evidence/main.py
```

Run from the repository root. Dependencies: Python standard library and the repository tools package. It also imports the retained inverse implementation at `wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/evidence/util/inverse_bank.py`, resolved from the entry point location.

Exact mathematical inputs are in `assets/`; the checker reconstructs the
claimed properties rather than accepting saved success output. It writes no
products into the source tree. The owning proof supplies the infinite
reasoning and the boundary of the computational scope. These are author
checks, not independent review.
