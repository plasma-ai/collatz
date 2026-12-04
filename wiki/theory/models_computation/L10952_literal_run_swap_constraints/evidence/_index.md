---
name: theory/models_computation/L10952_literal_run_swap_constraints/evidence
title: "Exact evidence"
desc: "Finite domains, exact arithmetic and replay limits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:33:44Z
---

# Exact evidence

[[theory/models_computation/L10952_literal_run_swap_constraints/_index|..]]

[[theory/models_computation/L10952_literal_run_swap_constraints/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10952_literal_run_swap_constraints/evidence/main.py
```

Using Python integers, the checker replays 10800 run swaps for j,R=1
through 60 and t=0,1,2; all 480 bounded-tail unit paths for j=1 through 160
and R in {1,j,2j}; 12 progression counterexamples for K=4 through 15; 60
signed-clock resets and the binary valuation subfamily h=1 modulo 4; all
binary words through length 13 for the rare exponential example; and every
edge of the four complete native control cycles. Runtime is a few seconds.
The block helpers also replay 1014 finite block words, all j,R=0 through
12 in both orders of each of the three alphabets, and 625 guarded GE
instances with j,R=0 through 24. Each checks all literal parity digits and
the halt guard. All witness formulas are in the local helpers. The common asymptotic
form is an explicit hypothesis, not a computationally checked conclusion.
Printed decimal growth factors are diagnostics; every checked identity uses
integers or exact fractions.

Default and `--quick` run the same full finite subject. The shared Checker
records failures with a nonzero exit, including under `python -O`. All
theorem checks use explicit exceptions, not Python assertions. Inputs resolve
relative to the scripts; no scratch file, optimizer, network source or cached
success is used. Disposable results go only to ignored `output/`.

These are author checks. Infinite statements rest on the owning proof, not
on a finite sample; no independent verification tier is supplied.
