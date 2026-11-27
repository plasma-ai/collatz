---
name: theory/spine_potential/L10863_flat_energy_fraction/_refutation
desc: "Complete B_12 rational radical intervals refute the zero-allowance flat-energy fraction."
tags: []
sources: []
created: 2026-10-29T01:24:48Z
updated: 2026-10-29T01:24:48Z
---

# theory/spine_potential/L10863_flat_energy_fraction/_refutation

***

**Verification.** Author-recorded finite counterexample with exact rational
enclosures. The full statement has no independent examination.

Use H=12 and N=200. Every original z in B_12 reaches its first half-reset
before age 200, as the evidence checks by exact integer iteration.
Consequently F_12(200) and E_12(202) contain the complete heads, and

```text
2288380/10000000 < F_12(200)/E_12(202) < 2288381/10000000.
```

The lower endpoint exceeds 764/5445, refuting the displayed claim.
This also refutes the corresponding complete-head, zero-allowance
fraction on this band. It does not refute a high-band estimate with an
additive C W_H 2^(beta H) allowance or a later finite cutoff.

For each contributing original z and sampled state x, the exact input
to the radical enclosure is

```text
[w(z)(x/z)^(49/80)]^80
 = 2^(112 v_3(z+1))*x^49/[z^49*(z+1)^140].
```

The checker multiplies by 2^(64*80), takes an integer eightieth root,
and checks both bounding powers. This gives intervals of width 2^-64.
Multiplying their endpoints by the exact theta_g and summing gives lower
and upper intervals for F and E. Dividing the positive lower numerator
by the upper denominator certifies the lower ratio; the opposite pairing
certifies the upper ratio. Flat membership is checked without logarithms:
y^49*5^80>x^49*4^80, where y=R^2(x). Every original, surviving age and
first-exit guard is retained.

The [[research/spine_potential/late_source_green/finite_horizon/evidence/_index|replayable checker and its finite scope]]
include the integer interval endpoints; no cached output is a premise.
