---
name: theory/g2_divergence/native_remainder/L9145_alternating_clock_budget/_proof
title: Proof of the alternating-prefix clock price
desc: Divisibility of a positive periodic norm forces original height, and complete rational zero-clock bounds make that price sufficient.
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Proof of the alternating-prefix clock price

For a binary block word $w$ of length $L$, write
$F_w(z)=(243^Lz+C_w)/128^L$. The periodic source is
$-C_w/(243^L-128^L)$. If a positive reduced odd-denominator rational
$p/q$ follows $w^m$, equality of the native parity cylinders gives

$$
128^{Lm}\mid(243^L-128^L)p+C_wq.
$$

Both summands on the right are positive. Consequently

$$
128^{Lm}\le(243^L-128^L)p+C_wq. \tag{1}
$$

This is the arithmetic norm that charges the denominator. It does not
extend to a positive-real-height estimate independent of $q$.

For periods 01 and 10, respectively,

$$
243^2-128^2=42665,\qquad C_{01}=59204,\qquad C_{10}=55064.
$$

Every ordinary alternating $N$-prefix follows its first two-block period
at least $\lfloor N/2\rfloor$ times. Also $r\ge40$. Since
$42665r+C_w<2^{16}r$, (1) gives the safe lower bound

$$
\log_2r\ge7N-23. \tag{2}
$$

Now run the rational temporal remainder of the exact periodic source.
For 01 it starts at $-63344/42665$ and enters a period after 73 steps;
for 10 it starts at $-50924/42665$ and enters after 24 steps. In both
cases the period has length 1242, with 642 ones and 600 zeros. Exact
replay of the transient and one complete period gives, for
$\delta_k=V_k-(207/100)k$:

| Phase | Minimum $\delta_k$ | Maximum $\delta_k$ |
| --- | ---: | ---: |
| 01 | $-627/25$ | $204/25$ |
| 10 | $-253/50$ | $1409/50$ |

These are all-time bounds: shifting by one full period adds 1242 to
time and 600 to the zero index, leaving $\delta_k$ unchanged. The
[[research/g2_native_remainder/height_suppliers/evidence/_index|exact certificate]]
reconstructs the cycles and these extrema with rational arithmetic.
No conjectural rational orbit behavior is used.

The ordinary remainder and this rational remainder agree modulo
$128^{N-1}$, and therefore have the same native letters through
$7(N-1)$. Every zero compared in the statement is consequently one of
the zeros in the displayed bounds. Write
$U_k=(7/2)k+e_k$, where $2\le e_k\le3$. For a compared zero,
$k\le2N-3$. Hence

$$
V_k-(4/5)U_k\le\delta_{\max}-8/5,
$$

$$
(4/5)U_k-V_k
\le(73/50)N+21/100-\delta_{\min}.
$$

Both right sides are at most $(7N-23)/2$ for all $N\ge19$ in
phase 01 and all $N\ge11$ in phase 10. Equation (2) proves the claim
in those ranges. For phase 01 at $2\le N<19$, and phase 10 at
$2\le N<11$, the same evidence entry point constructs each least
positive native source and verifies the exact integer comparison
$2^{2\max_k|5V_k-4U_k|}\le r^5$.

Finally every larger positive representative differs by $h128^N$ and
its remainder by $13h128^{N-1}$. It preserves all tested parities and
increases the price. Thus the finite boundary checks cover every ordinary
positive lift, completing the all-length argument.
