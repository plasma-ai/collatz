---
name: theory/g0_cycles/L13128_native_all_clock_sum_supplier
desc: "A floor-qualified native word defeats every all-clock sum-of-increments certificate."
tags: []
sources: []
id: L13128
statement: |
  For every positive exponent word w with primitive odd length K>=1636, A=sum w,
  gcd(K,A)=1, D=2^A-3^K>0, g=gcd(D,C(w))=1 and min_i C_i/D>=330750,
  there exist phases i,j,k and sigma in {-1,1} such that
  core6(B_i+B_j+sigma C_k)<D. Here C_i is the cyclic carry, B_i=C_(i+1)-C_i,
  and core6 removes all factors of two and three from the absolute nonzero integer.
status: refuted
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:00:13Z
---

# theory/g0_cycles/L13128_native_all_clock_sum_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13128_native_all_clock_sum_supplier/_refutation|_refutation]]: A floor-qualified native word defeats every all-clock sum-of-increments certificate.

***

**Statement.** For every positive exponent word w with primitive odd length K>=1636, A=sum w,
gcd(K,A)=1, D=2^A-3^K>0, g=gcd(D,C(w))=1 and min_i C_i/D>=330750,
there exist phases i,j,k and sigma in {-1,1} such that
core6(B_i+B_j+sigma C_k)<D. Here C_i is the cyclic carry, B_i=C_(i+1)-C_i,
and core6 removes all factors of two and three from the absolute nonzero integer.

**Standing.** Author-recorded refutation, tier 0. No independent review or Lean warrant is claimed.

The [refutation](_refutation.md) gives the argument and its scope.
The [[research/g0_cycles/nonaffine_words/source_selection/continuation/_index|source-selection sketch]] keeps ordinary source coverage open.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/main.py`
from the repository root. The [[research/g0_cycles/nonaffine_words/source_selection/continuation/evidence/_index|evidence account]] states the exact finite domains and limitations. Computation does not prove L526.

## Roadmap

The stated refutation has no remaining obligation at author standing. Its use to exclude every ordinary source remains open.
