---
name: theory/g2_divergence/L13001_canonical_target_product_limits/evidence
title: "Exact evidence"
desc: "Exact rational products, finite formal-tail controls, body-height inequalities and lagged-target comparisons, with their asymptotic scope stated."
tags: []
sources: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Exact evidence

[[theory/g2_divergence/L13001_canonical_target_product_limits/_index|..]]

[[theory/g2_divergence/L13001_canonical_target_product_limits/evidence/main.py|main.py]]: ...

***

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13001_canonical_target_product_limits/evidence/main.py
```

Default and `--quick` run the same complete finite domain in a few seconds,
using exact integers and fractions:1764 rational-product cases,146 zero
birth and145 plus-one birth checks on the stated ordinary prefix, the
35/891 ternary-factor control,15 complete-witness body-height checks,
4923 arbitrary local-row body-height checks, and11100 zero-birth plus
11009 plus-one lagged-target comparisons. The fixture completion appends
formal(110)^infinity after cut149; it is not the source's actual future.

The body-height checks read the exact original input in
`wiki/theory/g2_divergence/L12999_adaptive_source_exchange_blocks/evidence/assets/adaptive_witness.json`.
The actual orbit prefix and all products are recomputed. Output is ignored
and no stored pass is read. Infinite statements rest on the proof, not
the sample counts. The programs use the standard library and the
repository Checker and fail nonzero under Python-O.
