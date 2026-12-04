---
name: research/models_computation/nonlinear_divisibility_reserves/finite_windows/guarded_repairs
title: "An unfinished-window guard and its entering critical prefix"
desc: "An upper-envelope guard fails at 41 to 31; one and two actual Bellman propagations move the same deficit to 109 and 145."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# An unfinished-window guard and its entering critical prefix

***

Use F_2 and N from [[theory/models_computation/L9927_quadratic_window_core_reserve/_index|the finite-window construction]].

A concrete attempt to make the uncertain branch safe was to assign the
proved upper envelope to every unfinished source window:

```text
G(m)=F_2(m), if its N(m)-step window reaches 1;
G(m)=(h(m)+N(m))^2+N(m), otherwise;
G(1)=0.
```

This keeps totality and nonnegativity but is false as a paying formula.
The compatible zero-margin F_2 chain is

```text
145 -(2)-> 109 -(3)-> 41 -(2)-> 31 -(6)-> 121,
F_2 values: 218,216,213,211,205.
```

Only 31 has an unfinished window. G raises it to 3075 and leaves 41 at
213. Payment on 41->31 fails by 2864. This is the actual switching
cost of the guard, not a failure of the floor.

The natural immediate repair is actual finite Bellman propagation:
G_0=G and G_(r+1)(m)=max(G(m),w(m)+G_r(U(m))), with the halt override.
It is total for each fixed r. Its first two repairs fail natively:

| Propagation depth | Failed core | Values | Deficit |
| --- | --- | --- | --- |
| 0 | 41->31, weight 2 | 213,3075 | -2864 |
| 1 | 109->41, weight 3 | 216,3077 | -2864 |
| 2 | 145->109, weight 2 | 218,3080 | -2864 |

These are three formulas, not an exclusion of every finite depth or
of adaptive propagation. No unbounded closure is asserted total.
More generally any nonzero correction confined to unfinished windows
and nonzero at 31 breaks one of 41->31 or 31->121: a positive correction
breaks the incoming edge; a negative one breaks the outgoing edge.

The consequence is precise: the window itself is a useful compatible readout, but a
credit attached only to its unfinished/finished guard does not pay a
switch. The same original source must carry the entering critical prefix.
The failed guard and two failed repairs do not refute F_2 or general
adjacent/Q2 recovery. The remaining boundary comparison concerns one actual quotient tail;
rank existence being equivalent to termination does not refute its construction.
