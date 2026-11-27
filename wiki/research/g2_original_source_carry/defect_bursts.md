---
name: research/g2_original_source_carry/defect_bursts
title: A fixed negative carry with an unbounded defect cost
desc: Symbolic originally paid positive completions have arbitrarily long expanding shadow bursts at carry minus 43 over 64, with explicit finite pd and floor certificates.
tags: []
sources: []
created: 2026-10-27T21:20:00Z
updated: 2026-10-27T21:20:00Z
---

# A fixed negative carry with an unbounded defect cost

***

This author-recorded finite family complements the stronger family with
a fixed initial formula in L4678. It makes the count-defect cost explicit at a
single fixed negative carry, while allowing original depth and carry to vary.

Put $w=000(111111110)^R$, $L=3+9R$, $R\ge1$. Choose $k$ with
$3^k-1$ in the parity cylinder of $w$. Its seed is zero modulo eight,
so the power-of-three description modulo $2^L$ supplies an exponent
class modulo $2^{L-2}$. Increase $k$ in that class as necessary.
For a positive odd $v$ put

$$
u=1+43\,2^{L+6}v,\qquad n=2^k u-1,\qquad
m=43^2 2^L v-1,\qquad y_0=2^k m.
$$

The first $k$ input steps are odd and the first $k$ auxiliary output
steps even. At clock $k$,

$$
x=3^k u-1,\quad y=m,\quad
a=(43/64)3^{-k},\quad b=-43/64,\quad q=3^k-1.
$$

The original affine carry is $b_0=1-107\,2^{k-6}$. The paid source
is the fixed original $m=T^k(y_0)$, whose clock offset is fixed from
the start; it is not refreshed at the later cut. Its depth is $L$ and

$$
\frac{J_9(m)}{J_9(n)}<\frac{43^9}{2^{k+8L+54}}<1.
$$

Choose $k$ large enough that
$3^{3k}u^3\le2^{5k}$ and $3^k\ge2^{k+L}u^8$.
These are possible because $27<32$ and $3>2$. The first gives the
universal future cutoff $D(n)=3k$. The initial odd run has $J_9$
ratio $(3^9/2)^t$. The second gives
$z_x(k+s)\ge3^ku/2^L\ge J_9(n)$ through the following $L$ clocks,
so the forward floor also holds throughout that burst.

The output is odd for $L$ steps, whereas the input word is $w$ and
its multiplier is $3^{8R}/2^{3+9R}>1$. Both original ternary classes
are obtained by choosing $v$ in $\{1,3,5\}$. The
[[theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/_index|exact evidence checks both classes at $(R,L,k)=(1,12,686)$ and $(2,21,281262)$]],
using closed forms and the full cutoff rather than a long simulation.

This refutes a uniform contracting-burst bound that omits defect and
original depth costs. It does not refute a statement under the full
global minimum hypothesis. The originals change with the parameter and
the floor is not certified after the displayed finite clocks.
