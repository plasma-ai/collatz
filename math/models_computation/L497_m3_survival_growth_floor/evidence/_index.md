---
name: models_computation/L497_m3_survival_growth_floor/evidence
desc: |
  Machine evidence for L497: the breakpoint partition and its
  interval blocks rebuilt from exact integer power comparisons,
  the containment sweep from the word's definition, column sums by
  two independent implementations with monotonicity, saturation,
  and strictness guards, both threshold inequalities in full, the
  chaining instance against a brute-force-anchored local rebuild,
  and mutation-falsifiability legs. Exact integer arithmetic;
  quick ~0.10 s, full ~7.0 s.
tags: []
sources: []
created: 2026-07-23T16:47:33Z
updated: 2026-07-23T18:14:48Z
---

# models_computation/L497_m3_survival_growth_floor/evidence

[[models_computation/L497_m3_survival_growth_floor/_index|..]]

[[models_computation/L497_m3_survival_growth_floor/evidence/main.py|main.py]]:
Six-leg exact-integer verifier (deterministic, no floats, exit 0 =
green, ~7 s full / ~0.1 s --quick): the breakpoint partition's L+1
interval blocks with Sturmian balance, the containment sweep of every
window regenerated from nu's definition, column sums by forward DP
and an independent backward covector pass with shift-monotonicity and
saturation guards, the threshold inequalities certifying
N3(k) >= (19/10)^(k-512) and N5(k) >= (99/50)^(k-256) (quick mode:
weaker corollaries at L = 64), chaining consistency against a
brute-force-anchored rebuild, and mutation controls (a nudged-up
threshold must fail; B < 2^L).

[[models_computation/L497_m3_survival_growth_floor/evidence/verify/_index|verify/]]:
Second-route check for L497, preserved from the fresh-context adversarial
verification round: an independent rebuild of the circle-partition machinery
(own breakpoint comparator, wrap-aware arc membership, collapse-optimized colsum
DP) that recomputes both certificate constants B(3,512) and B(5,256) from
scratch -- 144- and 77-digit integers matching the page's machinery exactly --
and checks the final floors against the verifier's own DP counts. Exit 0 = all
legs pass, ~5 s.

***

One entry point, `main.py`, six legs A-F per rig (m = 3 and the
m = 5 cousin): partition structure, containment sweep, column sums
two ways with the shift-monotonicity and saturation guards, the
certified threshold inequality, chaining consistency against a
brute-force-anchored rebuild, and mutation-falsifiability controls.
Quick mode runs the same legs at L = 64 with correspondingly weaker
certified thresholds (9/5 and 97/50); full mode certifies the
claim's 19/10 at L = 512 and 99/50 at L = 256.
