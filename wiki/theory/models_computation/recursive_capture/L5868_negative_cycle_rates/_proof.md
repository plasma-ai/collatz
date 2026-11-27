---
name: theory/models_computation/recursive_capture/L5868_negative_cycle_rates/_proof
desc: "Complete author argument for L5868 at its stated scope."
tags: []
sources: []
created: 2026-10-28T11:20:10Z
updated: 2026-10-28T11:20:10Z
---

# theory/models_computation/recursive_capture/L5868_negative_cycle_rates/_proof

***

Use the section x=3n+2 for the literal shortcut T. On S branches o,u,p,
the corresponding T blocks have respectively (odd steps,halvings)
(1,1),(1,2),(0,2). Therefore a negative S cycle gives, by negating
physical coordinates, a positive shortcut 3x-1 cycle with F odd steps
and E halvings. F>0: a positive cycle cannot consist only of halving.

If its odd values are x_1,...,x_F, multiplying all step ratios gives
```text
product_i (3-1/x_i)=2^E.
```
Each factor is at least 2, so E>=F.

If every odd value is at least 7, each factor is at least 20/7,
and (20/7)^2>8. It follows that E>3F/2.
Consequently a cycle with E<=3F/2 must contain the odd value 1,3 or 5.
Their literal orbits decide every possibility:
```text
1 -> 1,
3 -> 4 -> 2 -> 1,
5 -> 7 -> 10 -> 5.
```
Thus 3 is not periodic; the fixed point 1 has E/F=1, and the
cycle through 5 has E/F=3/2. In the S index these are respectively
{-1} and {-3,-4}. Every other cycle has the strict inequality above.

An inverse loop with counts E,F scales a discrepancy by 2^E/3^F.
The rate comparison explains why only -1 can strictly improve the
ou packet's rate. It proves neither that every negative integer
reaches one of these cycles nor that a positive original's shadow
can enter a favorable one. The
[[research/basin_section_rigidity/stateful_descent/recursive_capture/shadow_coverage/_index|capture construction]] keeps those entry obligations open.
The native-cycle product argument is separate from the literal
plus-section control test; it does not imply convergence of 3x-1.
