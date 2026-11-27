---
name: theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence
title: "Source-exchange evidence"
desc: "Exact primitive-row replays, source-support witnesses, finite gap searches, and arithmetic control families."
tags: []
sources: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:23:03Z
---

# Source-exchange evidence

[[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/_index|..]]

[[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence/main.py
```

The default rebuilds all seven complete ratio banks and checks the three-edge
activation and native-scaled gap searches. `--quick` retains every original-row
witness and the algebraic, finite-prime, full-H2-family, expiry, center, gap,
address and finite-tail checks, omitting those complete searches. Necessary
inputs are original rows and source-divisor covers under `assets/`; saved
success output is never read. Disposable results go under ignored `output/`.

There are four seven-edge original paths, six source-support records containing
38 edges, and a separate two-edge positive-gap repair. Every stored original
is normalized and evaluated at its own fixed source. The five complete
source-support schedules also pay their last outgoing rows at149. Primitivity,
both local leading coefficients, both positive upper value bounds, one large
value, the full primitive price and every stated transport are checked exactly.
Source covers certify prime support; they do not grant free prime powers.

The full run takes about one minute on the development environment; quick
mode takes a few seconds. These are measured scales, not timeouts.

The finite searches have the exact domains and limitations stated in the
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/experiments|finite experiment discussion]]. Their outputs do not
prove an infinite schedule, a uniformly successful selector, H2 forcing, or
the published Matveev, Bugeaud--Laurent, Yu or Evertse theorems. These are author
checks, not independent verification. Read the proofs of
[[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988]], [[theory/g2_divergence/L12989_fixed_prime_exchange_price/_index|L12989]], [[theory/g2_divergence/L12990_positive_h2_expanding_prefixes/_index|L12990]],
[[theory/g2_divergence/L12991_positive_gap_row_prices/_index|L12991]] and [[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/_index|L12992]] for the mathematical conclusions.
