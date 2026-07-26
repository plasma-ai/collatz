---
name: g2_divergence/L544_deep_funnel_single_inequality/evidence
desc: |
  Exact-integer checks for L544's own arithmetic: the certified
  1.7095/1.7096 bracket, density-versus-mass comparison, its a=1
  boundary control, and the 123=3*41 arrival-premium identity.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T00:00:00Z
---

# g2_divergence/L544_deep_funnel_single_inequality/evidence

[[g2_divergence/L544_deep_funnel_single_inequality/_index|..]]

[[g2_divergence/L544_deep_funnel_single_inequality/evidence/main.py|main.py]]:
deterministic exact arithmetic for every own-voice display.

***

The script uses Python integers, `Fraction`, and the shared `tools` evidence
harness.  It proves the decimal bracket by exact power comparisons, checks
the displayed density inequality at every integer \(2\le a\le100000\) behind
the card's elementary all-\(a\) proof, preserves the \(a=1\) reversal as a
boundary control, and checks \(123=3\cdot41\).

```sh
python evidence/main.py --quick
python evidence/main.py
```

Both modes run the same inexpensive checks; expected runtime is below one
second.  Exit 0 means only those arithmetic displays pass.  The registry-only
objects \(p_w,y^*,\lambda\), the unlisted constraints (R1)--(R5), their exact
margins, and the quoted closure statements are named hypotheses and are not
machine-checked.
