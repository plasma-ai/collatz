---
name: theory/g0_cycles/L8620_binary_equal_count_return_order
desc: "Native ordinary binary paths can reverse order despite equal contracting counts; an explicit repeatable carry family supplies the counterexamples."
tags: []
sources: []
id: L8620
statement: |
  For every k<a<2k with 2^a>3^k and every pair of positive odd integers x<y whose next k native odd 3x+1 exponents all lie in {1,2} and each sum to a, the endpoints satisfy F^k(x)<F^k(y), where F is the accelerated odd map.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:23:11Z
---

# theory/g0_cycles/L8620_binary_equal_count_return_order

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8620_binary_equal_count_return_order/_refutation|_refutation]]: Native ordinary binary paths can reverse order despite equal contracting counts; an explicit repeatable carry family supplies the counterexamples.

[[theory/g0_cycles/L8620_binary_equal_count_return_order/evidence/_index|evidence/]]: Exact author checks for L8620, with its finite scope separated from the uniform question.

***

**Standing.** Refuted at author tier 0. The counterexample has ordinary
inputs, unit forcing and native binary paths. It is an open path, not an
ordinary nontrivial cycle.

At $(k,a)=(27,43)$ the input pair
$13659610284033<13659610284059$ maps to
$11841926815151>11841926815129$. The complete words and infinite
carry family are in [_refutation.md](_refutation.md).

The [[theory/g0_cycles/L8622_paired_fragment_return_order/_index|paired-fragment repair]]
keeps a substantive grammar restriction that these words fail. Its
[[research/g0_cycles/nonone_returns/paired_return_order|conditional source consumer and exact tests]]
remain open uniformly in the counts.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8620_binary_equal_count_return_order/evidence/main.py
```

## Roadmap

The refutation is complete at author standing. Equal endpoint gaps alone
also fail to repair the argument, as the sigma counterexamples show.
