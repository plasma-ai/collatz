---
name: theory/g2_divergence/L806_primitive_factor_first_failure/evidence
title: Finite factor and first-failure checks
desc: |
  Exact checks of primitive factor extraction, relation indexing, rational
  peels, the parity endpoint, a cancellation control and the retained
  long-prefix source. No infinite source occurrence is certified.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T06:22:32Z
---

# Finite factor and first-failure checks

[[theory/g2_divergence/L806_primitive_factor_first_failure/_index|..]]

[[theory/g2_divergence/L806_primitive_factor_first_failure/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L806_primitive_factor_first_failure/evidence/main.py
```

The exact driver uses standard Python, python-flint with one thread,
and `tools.Checker` and `evidence_parser`. It takes a few seconds;
`--quick` has the same coverage. Every guard remains active under
Python `-O`. It writes no files.

The sole external input is the literal JSON at
`wiki/theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence/assets/window.json`.
The driver reconstructs its signs from the sixteen retained channels,
checks every equation in the long prefix and the first discrepancy,
and verifies the new relation indexing. It does not rerun the original
window's modular ranks, signed scan, inverse or quotient certificate.

Small controls distinguish a factor's height from its multiple's,
check exact rational peel integers, and exercise the t=7 parity
endpoint. A t=8 example has an actual zero evaluated relation, so
dropping the noncancellation guard would invalidate that proof step.
A primitive weight-2^17 control fails the first T16 inequality but
passes the first-discrepancy test. Those controls make no low-collision
or actual-jump claim. They do not prove an infinite irrationality
statement; the universal implication is the written proof.
