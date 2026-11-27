---
name: theory/g2_divergence/L13002_polynomial_h2_clock_control/evidence
title: "Exact evidence"
desc: "Exact feedback decisions and affine-prefix checks on four finite lengths, supplementing the infinite envelope proof."
tags: []
sources: []
created: 2026-10-30T09:59:31Z
updated: 2026-10-30T09:59:31Z
---

# Exact evidence

[[theory/g2_divergence/L13002_polynomial_h2_clock_control/_index|..]]

[[theory/g2_divergence/L13002_polynomial_h2_clock_control/evidence/main.py|main.py]]: ...

***

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L13002_polynomial_h2_clock_control/evidence/main.py
```

Default and `--quick` run the same four lengths16,64,256,1024 in a few
seconds. The decisions compare fourth powers exactly. The checker tests
the two-sided envelope at each block, every affine prefix identity,
strict expansion from the chosen formal start and the maximum run depth.
The1024-block case has2796 clocks, with739 A and285 B blocks after
the initial A^3. All generated fractions and diagnostics go to ignored
`output/`. No ordinary realization is asserted or checked. The infinite
growth and carry bounds are proved separately in the proof page.
