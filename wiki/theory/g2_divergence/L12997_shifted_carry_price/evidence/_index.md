---
name: theory/g2_divergence/L12997_shifted_carry_price/evidence
title: "Shifted-carry exact evidence"
desc: "Exact recurrence and price checks on six birth-row families, full-H2 arithmetic controls, and the retained affine schedules."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:15:36Z
---

# Shifted-carry exact evidence

[[theory/g2_divergence/L12997_shifted_carry_price/_index|..]]

[[theory/g2_divergence/L12997_shifted_carry_price/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12997_shifted_carry_price/evidence/main.py
```

Default and `--quick` both run the whole stated domain in about a minute.
The entry point uses `tools.Checker`, explicit exception guards and the
standard library. A failed obligation returns nonzero under ordinary
Python or `python -O`.

`util/price_audit.py` reconstructs the fixed source
59718906902231428199135911 through150. For shifts0,1,5,23/11,7/5,19/5,
it compares every t<u<=149 with u-t<=120 at payment cut u, checking
the signed recurrence independently of its closed form. All64098
nonzero comparisons test primitive cores, the factorization when its
native-defect hypothesis holds, and the complete body and exponent15/16
price. The outgoing body is also checked at u+1. Each family has zero
paid comparisons in this domain. These are birth comparisons, not
acquisitions from the fixed initial payment or all affine combinations.

The same script checks the odd-part versus non6 counterexample and the
ordinary convergent family2*3^k-1 for the ten listed k values, including
the fully replayed k=16 full-pd control. Every theorem check uses exact
integer or `Fraction` arithmetic. Floating logarithms only rank optional
diagnostic examples; they decide no check or retained absence count.

`util/affine_coupling.py` reads L12993's corpus asset
`evidence/assets/affine_blocks.json`, rebuilds the same source, and checks
Jstar=|y'-y| non6(R)non6(S) on all six retained edge occurrences.
These checks preserve the distinction between small residual and full
primitive price. L12993's own entry point remains responsible for the
complete source-supported schedules and terminal payment.

Output and logs go only to ignored `output/`. The finite computations are
author evidence, not independent review or an infinite forcing theorem.
