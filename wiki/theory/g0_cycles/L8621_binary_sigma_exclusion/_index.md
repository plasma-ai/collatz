---
name: theory/g0_cycles/L8621_binary_sigma_exclusion
desc: "A primitive positive rational binary cycle can cancel the whole balanced sigma factor even in the seven residual, while its delta factor remains unpaid."
tags: []
sources: []
id: L8621
statement: |
  For every pair of distinct binary words alpha,beta with common counts k<a<2k, 2^a>3^k and 7 dividing 2^(2a)-3^(2k), if alpha beta is primitive and its native positive rational 3x+1 cycle has a balanced cut into these halves, then 2^a+3^k does not divide rho(alpha)-rho(beta), where rho is the standard affine numerator.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:23:11Z
---

# theory/g0_cycles/L8621_binary_sigma_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8621_binary_sigma_exclusion/_refutation|_refutation]]: A primitive positive rational binary cycle can cancel the whole balanced sigma factor even in the seven residual, while its delta factor remains unpaid.

[[theory/g0_cycles/L8621_binary_sigma_exclusion/evidence/_index|evidence/]]: Exact author checks for L8621, with its finite scope separated from the uniform question.

***

**Standing.** Refuted at author tier 0. The primitive period is $232$,
the half-counts are $(116,184)$, and the antipodal difference is $70$.
The reduced denominator is exactly $2^{184}-3^{116}$, so this is a
positive rational counterexample to sigma-only exclusion. It supplies
no ordinary closed cycle.

The complete families are in [_refutation.md](_refutation.md). The
[[research/g0_cycles/nonone_returns/paired_return_order|balanced-source split]]
requires both conductor factors on the same source. Dropping the paired
grammar cannot be repaired merely by retaining the seven residual.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8621_binary_sigma_exclusion/evidence/main.py
```

## Roadmap

The refutation is complete at author standing. Its words fail the paired
grammar; the ordinary paired-source exclusion and paired return order
remain unresolved.
