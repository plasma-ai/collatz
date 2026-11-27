---
name: theory/spine_potential/L10839_all_band_two_window_contraction/_refutation
desc: "Rational enclosures certify expansion of the complete original band B_7 over two and four size windows."
tags: []
sources: []
created: 2026-10-28T21:08:54Z
updated: 2026-10-28T21:08:54Z
---

# theory/spine_potential/L10839_all_band_two_window_contraction/_refutation

***

**Verification.** Author-recorded exact finite certificate, not independent
review. It refutes contraction for every original band. It does not
refute an eventual band threshold or a source-paid defect budget.

The complete band B_7 consists of all 128 original sources 128,...,255.
For a source m with j=v3(m+1), cumulative ordinary time t and odd count o,
its diagonal contribution has rational twentieth power

```text
[v(m)^(7/5) lambda_t(m)^(7/20)]^20
 = 2^(28j)3^(7o)/[(m+1)^35 2^(7t)].
```

The retained checker follows each actual integer source through five
size windows. For each needed contribution it finds an integer L such
that its value lies in [L/2^80,(L+1)/2^80], using integer twentieth-power
comparisons. Summing intervals over the complete band, with Q=2^80,
gives

```text
E_(7,2) <= 53442093930209432468815/Q,
E_(7,4) >= 67668470585801111772450/Q,
E_(7,1) <= 44017762781073049583653/Q,
E_(7,5) >= 59592792376857884092254/Q.
```

Thus E_(7,4)>E_(7,2), contradicting the stated two-window inequality
for any rho<1. The second pair also refutes the analogous all-band
four-window contraction. No source is reweighted or omitted.

The [[research/spine_potential/late_source_green/diagonal_charge/evidence/_index|evidence entry point]]
recomputes all sources, horizons and enclosures; the displayed integers
are readable witnesses, not cached acceptance. The
[[theory/spine_potential/L10838_uniform_two_window_defect_budget/_index|uniform actual defect price]]
allows these exceptions and remains open. The finite tests of eventual
two-window contraction also remain unrefuted at their stated domain.
