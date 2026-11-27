---
name: theory/g0_cycles/L8673_unrestricted_anchor_return/_refutation
desc: A fully retained literal path at t=14 gives a permitted reflected return from -5 to -21.
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8673_unrestricted_anchor_return/_refutation

Take $t=14,B=16383$ and start at $-5$, a critical odd integer since
$0<15<16383$. Exact unreflected iteration takes 163 steps to 453291.
The next numerator is

$$
3\cdot453291+16383=1376256=2^{16}\cdot21.
$$

Thus the permitted reflected edge lands at $-21$, with exponent
$16\ge t+1$. Its magnitude increases from 5 to 21.

Every edge is retained in
`wiki/research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/assets/negative_anchor_counterexample.json`.
The entry point checks continuity, odd nonzero vertices, each exact row,
163 unreflected signs followed by one reflected sign, all exponents,
total exponent 302, and maximum absolute value 5298027. This small
input replaces replaying its discovery search; no success log is a premise.

Since $v_3(5)=0$ but $v_3(B)=1$, the path cannot lie on a closed walk
of the signed system. It leaves the separately stated saturated supplier
unrefuted.
