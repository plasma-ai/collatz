---
name: g2_divergence/div/L547_logarithmic_corset/evidence
desc: |
  Machine evidence for L547: the delta' closed forms and envelope in
  squared rational form (L = 2..600); certified convergence of the
  logarithmic corset at c = 1 and c = 7/10 by exact partial sums
  plus an analytic tail (closed-form contraction ratio, exact
  Q-tail); the harmonic-log divergence scan at c = 2/3 and c = 1/2;
  the dyadic p-series closing-cap comparison at eps = 1, 2 with its
  j/log2 j gain; the corset partition on four reference orbits; and
  the L343(a) run cap on each. Exit 0 = green.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-27T15:17:28Z
---

# g2_divergence/div/L547_logarithmic_corset/evidence

[[g2_divergence/div/L547_logarithmic_corset/_index|..]]

[[g2_divergence/div/L547_logarithmic_corset/evidence/main.py|main.py]]: exact
integer/`Fraction` checks of every finite assertion the claim makes.

[[g2_divergence/div/L547_logarithmic_corset/evidence/verify/_index|verify/]]: Independent second-route attack on the complete L547 logarithmic-corset row.

***

`main.py` is deterministic and uses Python exact integer and `Fraction`
arithmetic through the shared `tools` evidence harness (single mode -- every
leg is cheap, so no `--quick` flag is exposed):

```sh
python evidence/main.py
```

Expected runtime is a few seconds. Every verdict path is exact rational
arithmetic; the floats in the printed diagnostics are displays, never
comparisons. The statement's `2^{-3L/2}` is irrational at odd `L`, so the
envelope leg is checked on the equivalent squared inequality.

The convergence certificate's tail is analytic, not sampled: the delta'
closed forms by parity (checked exactly, leg 1) make the grouped tail's
step ratio the exact rational `2^{2 den - 3 num} (1 + step/(n + q))`,
strictly decreasing in `n`, so one evaluation dominates the whole tail; the
Q-part tail is the exact closed form of `sum (3/2)(j+3)^2 2^{-j}`. The
certificate is deliberately crude in one place and says so: the count of
blocks sharing a corset value is over-estimated by `2^{ceil(n/c)}`, which is
why the certified `C_log(7/10)` bound is four orders above the partial sum it
brackets. The convergence verdict does not depend on that slack; the displayed
constant `C_log(1) < 21` does, and is stated only at `c = 1` where the slack is
a factor of 1.1.

Two mutations were checked and convicted with exit 1: asserting the divergence
leg at `c = 4/5` (refuted at `j = 33`, since `4/5 > 2/3` converges) and
weakening the envelope coefficient from `4L` to `2L` (refuted within
`L = 2..600`).
