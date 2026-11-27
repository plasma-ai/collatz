---
name: theory/g0_cycles/L2541_all_cut_divisor_filter_limits
desc: "All-cut dyadic filters cancel complementary determinant factors, while a six-phase source proves that this arithmetic need not give a literal divisor return."
tags: []
sources: []
id: L2541
statement: |
  Let w be a positive exponent word of length K and sum A for
  2^a_i x_(i+1)=3x_i+1, with its closed rational phases x_i.
  Let n>1 divide K and A, k=K/n, alpha=A/n. At any cut c,
  let E_t and C_t be the exponent sum and affine numerator of the
  actual length-k block starting at c+tk. Set u_0=1 and
  u_(t+1)=u_t 2^(E_t-alpha). Then u_n=u_0 and
  (2^alpha-3^k) sum_t u_t x_(c+tk)=sum_t u_t C_t.
  After clearing dyadic coefficient denominators, the filter has
  reduced denominator dividing 2^alpha-3^k. This cancellation does
  not imply a literal return in the divisor cell: for w=121213,
  (K,A)=(6,10), n=2, all integer-scaled cut filters are integers,
  but no Z[1/6] combination of these filters and the unit forcing
  is a closed point of any positive word with counts (3,5).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:22:09Z
---

# theory/g0_cycles/L2541_all_cut_divisor_filter_limits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2541_all_cut_divisor_filter_limits/_proof|_proof]]: Telescoping actual window equations proves all-cut cancellation; the complete divisor cell of 121213 excludes every localized filter seed.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) proves the filter identity at every cut and the
all-depth closure counterexample. No ordinary-source coverage is asserted.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py`.
The `--only filters` group checks every retained cut, the two further
closed returns and the complete six-word obstruction. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/_index|evidence specification]]
separates witness replay from finite search completeness.

## Roadmap

The arithmetic statement and its closure limit are proved at author standing.
The [[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/divisor_filters|divisor-filter analysis]]
retains successful odd-gcd and even-gcd repairs. A lower literal return
from every least ordinary source remains open, including coprime totals.
