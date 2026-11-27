---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/source_connection
desc: The moving full-source recurrence resolves local saturation arithmetic; ordinary
  basis shape remains the missing bound.
tags: []
sources: []
created: '2026-10-27T16:00:00Z'
updated: '2026-10-27T16:00:00Z'
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/source_connection

***

[[theory/g1_tower/L3669_proportional_gap_source_connection/_index|The exact three-source connection]]
transports the matrices of five descent equations and two raw output
coordinates along the actual sequence $m=4h+4$. Its rational
$60$-coordinate lift satisfies $G_{h+1}=\mathcal L(T_h)G_h$ and
$O_{h+1}=\mathcal L(T_h)O_h$. Taking saturated integer kernels and
clearing complete output denominators reconstructs the next modules
without compatible-bank digits. The raw matrix equalities are verified
at $h=2,4,6$, with offset and multiplier controls at $h=2$.

[[theory/g1_tower/L3670_proportional_gap_source_local_divisors/_index|The local-divisor theorem]]
then supplies explicit factors away from $2,3,5$, all-order elementary
exponents at two and three, and the exceptional five-adic collision formula.
Its symbolic Laurent certificate compares every term of every minor for
all $h\ge1$. Sampled integer Smith forms are supplementary checks.
There is no unresolved local-factor input in this construction.

## Why transport of one good form does not suffice

If an old input is transported as $UT_h^{-1}$ and its rational denominators
are cleared, all three source values acquire one common rational factor.
Its primitive affine polynomial is unchanged up to sign. The saved
integer inputs give exact examples:

| old $h$ to new $h$ | input bits before to after | primitive norm bits | lower value before to after |
|:---|:---|---:|:---|
| 4 to 5 | 36 to 308 | 599 | 612 to 554 |
| 6 to 7 | 66 to 681 | 1003 | 1082 to 1011 |

The inverse operator has dyadic denominator exponents $131,157$ in
these examples, agreeing with $13h+79$. Equality of the complete
primitive coefficient pairs is checked. This rules out automatic
improvement by transporting one form. It does not rule out producing
new inputs after saturation of the whole lattice.

## Ordinary reduction is still open

The raw connection has singular-value log growth
$18\beta h+O(1),O(1),-10\beta h+O(1)$,
$\beta=\log_2 3-13/10$. Its product of worst-case condition bounds
costs $14\beta h^2+O(h)$, exceeding the allowed sufficient deficit
coefficient $1/20$. That estimate is inadequate; it is not a lower
bound on the best basis of the saturated module.

The exact next statement is the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/weighted_escape|cofinal Gram--Schmidt deficit bound for the actual conservative bad lattice]].
A proof must use the off-diagonal source structure during ordinary
reduction after local saturation. Generic index and connection-height
information fails by the explicit diagonal countermodel in L3668.
No cofinal basis theorem or tape exclusion is asserted.
