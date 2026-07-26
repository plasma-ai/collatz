---
name: g2_divergence/L545_kernel_exact_aggregate_and_pricing/evidence
desc: |
  Exact integer-power certificates for L545's own numerical display
  0.6309 < log_3 2 < 0.631. The quoted kernel, Weyl, counting, and
  quantitative-closure objects are not machine-checked.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T00:00:00Z
---

# g2_divergence/L545_kernel_exact_aggregate_and_pricing/evidence

[[g2_divergence/L545_kernel_exact_aggregate_and_pricing/_index|..]]

[[g2_divergence/L545_kernel_exact_aggregate_and_pricing/evidence/main.py|main.py]]:
the filing's exact exponent-bracket check.

***

The deterministic script uses Python integers and the shared `tools` evidence
harness.  It checks
\(3^{6309}<2^{10000}\) and \(2^{1000}<3^{631}\), exactly equivalent to the
displayed bracket, plus the coarse \(0<\log_3 2<1\) boundary control.

```sh
python evidence/main.py --quick
python evidence/main.py
```

Both modes run the same inexpensive checks; expected runtime is below one
second.  Exit 0 means only those numerical certificates pass.  THEOREM K-MOM,
the Weyl statistic, \(N_\tau(Y)\), the counting law, and the aggregate-closure
assertions are registry quotations whose definitions and warrant lie outside
this tree; a machine leg cannot add content to them.
