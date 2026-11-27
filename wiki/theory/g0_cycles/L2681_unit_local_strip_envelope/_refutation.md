---
name: theory/g0_cycles/L2681_unit_local_strip_envelope/_refutation
desc: "Two positive ordinary unit counterexamples defeat both sides of local source-envelope preservation."
tags: []
sources: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T09:28:50Z
---

# theory/g0_cycles/L2681_unit_local_strip_envelope/_refutation

***

First take alpha=2, H=5, Hnext=4, P=105, Q=96 and R=98. Then

```text
F(P)=79, F(Q)=80, F(R)=74<79.
```

The underlying literal odd transitions are 105->79, 3->5 and 49->37,
with exponents 2,1,2 respectively. Their normalized input valuations are
0,5,1 and their output valuations are 0,4,1. Thus every premise holds, but
the interior point exits below the next source interval.

Second take alpha=2, H=3, Hnext=3, P=89, Q=72 and R=88. Then

```text
F(P)=67, F(Q)=56, F(R)=68>67.
```

The underlying literal odd transitions are 89->67, 9->7 and 11->17,
with exponents 2,2,1 respectively. The normalized input valuations are
0,3,3 and output valuations 0,3,2. This also defeats the attempted repair
which keeps only the upper bound 0<R<=max(P,Q).

For an actual closed source the sorted paths L=min(P,Q), B=max(P,Q) still
satisfy F_i(L_i)>=L_(i+1) and F_i(B_i)<=B_(i+1), because F_i sends each
source endpoint to its own next endpoint. These inequalities do not assert
that F_i preserves an interval of ordinary integers. The counterexamples
pinpoint that failed deduction without asserting global closure.
