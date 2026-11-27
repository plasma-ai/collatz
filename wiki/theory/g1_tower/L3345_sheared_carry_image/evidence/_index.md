---
name: theory/g1_tower/L3345_sheared_carry_image/evidence
desc: |
  Exact finite band kernels, nonzero common-factor tests, Newton valuations and actual signed cycle roots for the sheared carry construction.
tags: []
sources: []
created: 2026-10-26T23:21:48Z
updated: 2026-10-27T00:12:25Z
---

# theory/g1_tower/L3345_sheared_carry_image/evidence

[[theory/g1_tower/L3345_sheared_carry_image/_index|..]]

[[theory/g1_tower/L3345_sheared_carry_image/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3345_sheared_carry_image/evidence/main.py
```

The deterministic checker uses integer matrices and exact rational
arithmetic. It checks the constraint count, integral deflations,
the leading-coefficient multiplicity bound, derivative height bound,
the signed bank congruence and unique Newton valuation. Constructed
common factors exercise multiplicities 1 through 12 at multipliers
3 and 5; these are necessary because the sampled kernel rows have
zero common multiplicity. Separate dividends at slopes 2/5, 7/25
and 7/12 test every backwards weighted division through those
multiplicities. All finite bank kernels also check the enhanced
full-prefix precision after q-factor deflation. Actual cyclic controls retain their
positive roots. The proof, rather than finite kernels, carries the
asymptotic conclusion. Runtime is measured in seconds to minutes,
depending on matrix arithmetic; --quick uses smaller kernels.
