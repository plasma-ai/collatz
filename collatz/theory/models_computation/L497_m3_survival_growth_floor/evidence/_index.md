---
name: theory/models_computation/L497_m3_survival_growth_floor/evidence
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
updated: 2026-09-18T07:48:21Z
---

# theory/models_computation/L497_m3_survival_growth_floor/evidence

[[theory/models_computation/L497_m3_survival_growth_floor/_index|..]]

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/main.py|main.py]]: ...

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/_index|verify/]]: Independent verification records for L497: refutation_review_c031baa02/
holds the graded fresh-context refutation-charge review of the whole
claim at c031baa02 (verdict refutation-failed; grade PASS, tier 1 in
force in the order L47, L48, L498, L497), the record L497's tier 1
cites; beside it, the earlier second-route checker iv_l437.py with
iv_survival.py and N_counts.json, a leg without a report or grade
(run.py; exit 0 = all legs pass, ~5 s).

***

One entry point, `main.py`, six legs A-F per rig (m = 3 and the
m = 5 cousin): partition structure, containment sweep, column sums
two ways with the shift-monotonicity and saturation guards, the
certified threshold inequality, chaining consistency against a
brute-force-anchored rebuild, and mutation-falsifiability controls.
Quick mode runs the same legs at L = 64 with correspondingly weaker
certified thresholds (9/5 and 97/50); full mode certifies the
claim's 19/10 at L = 512 and 99/50 at L = 256.
