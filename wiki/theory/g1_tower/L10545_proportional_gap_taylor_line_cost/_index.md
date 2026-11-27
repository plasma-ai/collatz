---
name: theory/g1_tower/L10545_proportional_gap_taylor_line_cost
desc: "Individual finite-theta source lines miss the quadratic input budget."
tags: []
sources: []
id: L10545
statement: "In the actual integral macroscopic source quotient Q_h of L3695, a=3 or5, every nonzero source (A,A Theta_0,[n0],A Theta_1,[n1]) with A in K5 and arbitrary nonnegative cutoffs n0,n1 has log2 norm at least [19357/1800-(31/5)log2(a)]h^2-o(h^2), uniformly over cutoff sequences, where Theta_s,[n] is the n-term theta sum of L3693 and norm is the original input-induced quotient norm. At a=3 this coefficient is about0.927121, greater than8/15; legitimate primitive source division and unequal cutoffs do not remove the barrier. Twenty-one consecutive equal-cutoff shears jointly span rank55. No bound for combinations leaving the exact Taylor-line condition, or refutation of Q55, is asserted."
status: proved
tier: 0
depends_on:
- L3693
- L3695
- L10543
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:15:48Z
---

# theory/g1_tower/L10545_proportional_gap_taylor_line_cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10545_proportional_gap_taylor_line_cost/_proof|_proof]]: Finite shears have full span, but multiplier and dyadic divisibility impose a larger quadratic cost.

***

**Standing.** Author-recorded proof, tier0. No independent examination,
Lean verification, whole-tape proof or strict keystone ruling is claimed.

The [proof](_proof.md) gives the complete argument and its scope.

## Dependency roles

[[theory/g1_tower/L3693_proportional_gap_asymmetric_windows/_index|L3693 supplies the exact safe source scales, local values and ordinary heights]].
[[theory/g1_tower/L3695_proportional_gap_integral_source_quotient/_index|L3695 defines the actual quotient, descent equations and original weighted metric]].
[[theory/g1_tower/L10543_proportional_gap_first_source_null_cost/_index|L10543 supplies the uniform two-completion remainder bound]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --gluing-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence page states the finite domains, exact arithmetic, subdomain selectors and limitations]].
The all-order conclusions follow from the proof, not from finite tables.

## Roadmap

The stated auxiliary result is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/quotient_gluing|The end-to-end sketch retains the uniform arithmetic gluing estimate and Q55 as open links]].
The same original positive integer must realize every prefix of the fixed
tape before the conditional integer consumer applies. No other X_c word,
K_c or L527 obligation is discharged here.
