---
name: theory/models_computation/tao_power_rate/L1176_entropy_rate_ceiling
title: "L1176: an entropy ceiling on exact-size decay"
desc: "Geometric tilts preserve composition fibers and force an entropy decay exponent at most I(s*), approximately 0.03939."
tags: []
sources: []
id: L1176
statement: "Let D_n^A be the exact-size digit KL of L1174, h(s)=s log s-(s-1)log(s-1), and s* the unique number in (1,2) with h(s*)=log 3. If D_n^A<=C exp(-r n) for all n>=1 with C,r>0, then r<=I*=s* log 2-log 3. More precisely, for every 1<s<s*, epsilon>0 sufficiently small, and all sufficiently large n, D_n^A >= (log 3-h(s))/2 times exp(-n[I(s)+epsilon |log(2(1-1/s))|]), where I(s)=s log 2-h(s). Any eventual fixed-m contraction D_(k+m)^A<=(1-c)D_k^A therefore requires c<=1-exp(-m I*)."
status: proved
tier: 0
depends_on: [L1174]
created: '2026-10-24T22:56:41Z'
updated: 2026-10-24T23:11:46Z
---

# L1176: an entropy ceiling on exact-size decay

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1176_entropy_rate_ceiling/_proof|_proof]]: A low-entropy geometric tilt has nonvanishing digit entropy; likelihood comparison transfers its obstruction to a variational ceiling for the original entropy rate.

***

## Statement and scope

Define $\mathfrak h(s)=s\log s-(s-1)\log(s-1)$ and the unique
$s_*\in(1,2)$ with $\mathfrak h(s_*)=\log3$. Then

$$I_*=s_*\log2-\log3=0.0393926772052\ldots.$$

Any exponential upper rate for the actual exact-size digit entropy obeys
$r\leq I_*$. This is a necessary ceiling, not a positive upper-decay
estimate or a subexponential lower bound. The defining formulas, not the
decimal evaluations, are used in the proof.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|L1174 defines the exact-size entropy and its first-letter information identity]].
The [proof](_proof.md) rederives that identity for geometric tilts and
uses only bounded digit entropy and an elementary change of measure.
The ceiling does not directly strengthen
[[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|the individual joint Fourier-coefficient ceiling]],
because the transfers lose exponents.

## Standing and verification

**Proved, author-recorded (tier 0).** The proof has no finite numerical
premise, no independent review, and no Lean proof. Numerical values are
illustrations. For base five the same entropy comparison at mean two
gives a positive constant lower bound, while offset negation preserves
the base-three conclusion.

## Roadmap

The necessary inequality has no remaining author-level gap. Whether any
positive entropy rate exists, or whether this ceiling is attained, remains
open. [[theory/models_computation/tao_power_rate/L1177_composition_window_balance/_index|The proposed composition window]]
respects the entropy threshold and would supply a positive rate if proved.
