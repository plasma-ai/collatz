---
name: theory/spine_potential/L1551_synchronous_ratio_rigidity/_proof
desc: The discrete ratio of successive homogeneous branches forces eventual parity agreement.
tags: []
sources: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:17:00Z
---

# theory/spine_potential/L1551_synchronous_ratio_rigidity/_proof

***

## A local ratio identity

Let R_t=y_t/x_t, with b_x and b_y the respective parities at time t.
The exact one-step identity is

```text
R_(t+1)/R_t = (3^b_y+b_y/y_t)/(3^b_x+b_x/x_t).
```

Both x_t and y_t tend to infinity. Uniformly over the four parity
pairs, the displayed quotient is therefore
3^(b_y-b_x)+o(1). Its three possible limiting values are 1/3,1,3.
This uses no reciprocal summability or completion theorem.

If R_t tends to a positive finite limit, then R_(t+1)/R_t tends to
one. Consequently b_x=b_y for every sufficiently large t.

More generally put l=liminf R_t and u=limsup R_t, with 0<l<=u<infinity.
Suppose u/l<3. Choose epsilon>0 sufficiently small that
(u+epsilon)/(l-epsilon)<3. For all sufficiently large t, both R_t
and R_(t+1) lie in [l-epsilon,u+epsilon]. Their quotient thus remains
in a fixed closed subinterval of (1/3,3). The local identity again
forces b_x=b_y for every sufficiently large t.

## Infinite parity agreement uses ordinary integrality

At a time t after that agreement starts, the two sources have the same
parity word of every finite length k. Subtract their affine formulas:

```text
2^k*(y_(t+k)-x_(t+k))=3^P*(y_t-x_t).
```

Since 3^P is odd, the fixed integer y_t-x_t is divisible by 2^k
for every k. It must be zero. The two orbits synchronously coalesce.
Their eventual ratio is one. Contraposition proves u/l>=3 for two
noncoalescing orbits under the stated bounded-ratio hypotheses.

This is the decisive positive-integer input: two separately selected
finite realizers do not give one fixed difference divisible by every
power of two. Merely comparing real-valued affine paths does not imply
coalescence.

## Controls and construction scope

The same local argument works for multiplier five with 5 in place of 3,
and for fixed signed additive constants when both integer orbits tend to
infinity. It is therefore a restriction on proportional constructions,
not a mechanism distinguishing convergence of 3x+1. The 3x-1 positive
cycles are bounded and do not meet the divergence hypothesis.

In particular y_t=c*x_t+O(1), for fixed c>0 with c!=1, cannot give a
second positive divergent shortcut orbit. The
[[theory/spine_potential/L1550_integer_filter_completion_descent/_index|paired integer filter]]
lies outside the obstruction: it has a limiting ratio at every seventh
step, while the intermediate parity differences may change. No statement
here rules out those changing substep profiles or macro-time ratios.
