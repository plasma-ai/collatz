---
name: theory/g1_tower/L3530_logarithmic_record_price_failure/evidence
desc: |
  Exact modular exponent lifts through precision 256, small subgroup
  enumeration, and score checks for the logarithmic-price obstruction.
tags: []
sources: []
created: 2026-10-26T16:38:16Z
updated: 2026-10-26T16:38:16Z
---

# theory/g1_tower/L3530_logarithmic_record_price_failure/evidence

[[theory/g1_tower/L3530_logarithmic_record_price_failure/_index|..]]

[[theory/g1_tower/L3530_logarithmic_record_price_failure/evidence/main.py|main.py]]: ...

***

`main.py` enumerates the subgroup for 3<=N<=12 and lifts the exponent
for M=5 through 3<=N<=256. It determines each exact valuation using
modular powers, checks the least offset and quality by integer
comparisons, and compares the small lifted records with direct integer
powers. It does not expand the enormous powers at the larger exponents.
The first seven distinct records are pinned explicitly. The proof,+rather than this finite check, supplies infinitude. Runtime is a few
seconds or less.
