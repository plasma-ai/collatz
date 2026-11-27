---
name: theory/models_computation/annular_gluing/L9285_uniform_original_solvency
title: "Uniform original-anchor solvency"
desc: "The open all-prefix inequality that would keep one explicit original-dependent net bank positive through every exchange."
tags: []
sources: []
id: L9285
statement: "For every positive odd integer m and every t up to first reaching 1 under the odd 3n+1 map (every finite t if no hit occurs), with n_t the actual orbit, A_t its cumulative valuation and j(n)=floor(log2 n), one has t+8(j(n_t)-j(m))+2^A_t*(n_t+1)/3^t<=10m."
status: open
depends_on: []
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T05:27:32Z
---

# Uniform original-anchor solvency

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9285_uniform_original_solvency/evidence/_index|evidence/]]: Reconstruct the finite solvency and its controls from exact retained inputs.

***

## Exact question

Writing G_t=t+8(j(n_t)-j(m)), x_t=2^A_t/3^t and S_t=x_t*n_t, the
question is G_t+S_t+x_t<=10m on the **one actual integer orbit** of m.
Its integer comparison is

\[
[10m-t-8(j(n_t)-j(m))]3^t\ge2^{A_t}(n_t+1).
\]

The claimed bank is fixed before the horizon grows. It is not replaced by
10n_t at a later state. No independent selection of centers, source
residues, or rational shadows supplies these consecutive prefixes.

## Significance and standing

Open; no tier. [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]] proves the conditional
consumer: this inequality would force t+8j(n_t)<10m+8j(m) and termination,
with the finite escrow and all censored and terminal liabilities retained.
Allowing an arbitrary finite initial bank instead of 10m is equivalent to
termination. The particular coefficient 10 is stronger quantitative content
and has not been proved to follow from termination. This is not asserted
to be a weaker keystone.

[[theory/models_computation/annular_gluing/L9284_paid_prefix_families/_index|L9284]] proves specified initial-prefix
families, without extending them to later arbitrary exchanges. The
[[research/models_computation/annular_gluing/coupled_payment/_index|whole-conjecture sketch]] supplies the current exact
continuation test and marks its remaining gap.

## Finite verification

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9285_uniform_original_solvency/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence page]] specifies the finite
originals, source-word enumeration, and controls. Passing these checks
does not prove the displayed universal quantifiers.

## Roadmap

- [ ] Prove the all-prefix inequality, or supply a justified alternative
  finite original-dependent bank and retain its exact consumer.
- [ ] Supply renewed positive horizons or funded exact branches on long
  censored intervals. [[theory/models_computation/annular_gluing/L9291_stopped_core_payment/_index|L9291]]
  pays smaller endpoints and complete core tails once its certificate is
  affordable; repeated affordability from the same original bank remains open.
- [ ] Resolve the arbitrary 12/21 carry-survival instance; its linear source
  bound is sufficient for consecutive blocks but does not pay interruptions.
