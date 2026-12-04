---
name: theory/g1_tower/L10562_proportional_gap_rational_parameter_price
desc: "Rational-parameter polynomial descent has a fully paid original-source price and short nonzero inputs; useful scalar escape remains open."
tags: []
sources: []
id: L10562
statement: "For a in {3,5}, eta in {-1,1}, and h>=6, let m=floor(18h/5), D=floor(h/6), and use L3693 safe windows. Regroup the normalized source polynomials at x0=2^13/a^10 to define the five-row coefficientwise descent matrix M_h(x). Every integral kernel tuple of degree<=d and coefficient height H gives an actual integral source input v_delta=2 a^(Emax-E_delta+10d)t^(-e_delta)U_delta(x0), of weighted log norm at most ((37/120)h^2+10d)log2(a)+log2(H)+O(h+log((d+1)h)). There exists a nonzero evaluated input with d<=h and log2(H)=O(h). If, for a=3, two such tuples have independent evaluated scalar outputs and log2(H)+10d log2(3)<=(gamma-epsilon)h^2 cofinally for fixed epsilon>0, where gamma=111761/9000-(4673/600)log2(3)>0, then no fixed rational bank realizes the tape. Existence of those two useful scalar outputs is not proved. A generic adjugate section gives scalar escape at degree<=5 floor((2hm-h^2)/10), without the required useful price."
status: proved
tier: 0
depends_on:
- L3693
- L10557
created: 2026-10-29T04:00:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/g1_tower/L10562_proportional_gap_rational_parameter_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_proof|_proof]]: Rational-parameter polynomial descent has a fully paid original-source price and short nonzero inputs; useful scalar escape remains open.

***

**Standing.** Author-recorded conditional auxiliary argument, tier 0.
The fixed-tape target remains open. No independent verification or strict
keystone ruling is claimed.

[[theory/g1_tower/L10562_proportional_gap_rational_parameter_price/_proof|The proof]] states every consumed estimate, the original-bank
consumer, the controls and the unresolved conclusion.

## How to verify

Read the proof and its explicit premises. The finite instances and retained
integer witnesses are checked by:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --phase-polynomial-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]] gives the exact domains,
arithmetic, witness provenance and reduced mode. Finite checks establish no
cofinal estimate.

## Roadmap

The exact normalization, the rational polynomial parameter, the fully paid
original-source price of every integral kernel tuple and a nonzero evaluated
input with d<=h and log2(H)=O(h) are proved at author standing. The open
obligation, for a=3, is two kernel tuples with independent evaluated scalar
outputs at degree d=O(h) and log coefficient height o(h^2), or any other
tradeoff meeting the proof's bound (7) cofinally. The generic adjugate section
reaches scalar escape, but its degree estimate breaks (7); the small-coefficient
statement of the proof's section 4 and the scalar escape of its section 5
cannot be combined by dropping their qualifications.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/polynomial_descent|The research sketch]]
keeps scalar escape and its complete price as a joint open obligation.

- [ ] This page has no Dependency-roles paragraph. `depends_on` lists L3693
  and L10557, and their roles are labeled only on the proof page: L3693's
  safe-source identities, exact valuations and complete heights, and L10557's
  scalar rank and original-source consumer. A Dependency-roles paragraph here
  with one labeled edge to each would close this.
