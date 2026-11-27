---
name: theory/g2_divergence/L4894_one_signed_lag_run_prices/evidence
title: "Exact one-sign and original-source evidence"
desc: "Recompute complete finite searches, all original lifts, complete ordinary futures, run prices and excursion controls."
tags: []
sources: []
created: 2026-10-28T14:20:00Z
updated: 2026-10-28T14:34:30Z
---

# Exact one-sign and original-source evidence

[[theory/g2_divergence/L4894_one_signed_lag_run_prices/_index|..]]

[[theory/g2_divergence/L4894_one_signed_lag_run_prices/evidence/main.py|main.py]]: ...

***

Run the evidence entry point from the repository root:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4894_one_signed_lag_run_prices/evidence/main.py

The four check groups recompute complete finite preparation searches, the
one ordinary realization and all its source lifts, its fixed continuation,
and the run ledger, product and native controls. All arithmetic is exact
integer or rational arithmetic. Explicit failures remain active under -O.
No files are written and no private artifact is read.

The helpers resolve their inputs from their own paths. They reuse L4887's
integer-carry helper, complete-pair/envelope helper, entry word and feedback
certificate, and L4893's retained 847-bit ordinary source. The five local
assets retain exact words and expected finite outputs:

- one_sign_search.json: the complete chain ell=8 through 24 and the failed
  ell=25 search under p<=31, with all unpadded least-original prices.
- one_sign_repair.json: the complete p<=34 repair at the same fixed start.
- one_sign_ordinary.json: the exact 702-bit n,h, padding, ternary lift,
  all bare and padded extension prices, complete cut depths and normalization.
- one_sign_actual_continuation.json: the fixed source's next boundary,
  failure of the next burst prescription, lag exit and first descent.
- attack_checks.json: complete finite excursion tables, run check counts,
  terminal-retaining feedback checks and signed/quinary controls.

The search checks ell=6,7 as well as every retained search. It uses at
most 600000 visited states per original search and 1600000 for the repair;
hitting either ceiling fails the evidence rather than certifying absence.
The proof of finite state dominance is in controls.md. The checker compares
fresh outputs with every retained asset, so cached successful output is
not used as a verdict. Imported earlier evidence has its own entry points.

The prose supplies the universal run bounds and conditional infinite
criterion. No finite enumeration proves infinite extension, a zero defect,
an ordinary stabilized source, an H1/H2 exclusion or L528.
