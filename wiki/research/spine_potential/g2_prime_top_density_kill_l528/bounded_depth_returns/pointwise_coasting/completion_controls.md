---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/completion_controls
title: "Controls on completion matching and finite slope range"
desc: "Exact ordinary families and fixed cousin cycles distinguish bounded offsets, compact real slopes, finite rational palettes, and full-future source payment."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:09:50Z
---

# Controls on completion matching and finite slope range

***

Use the completion clock of
[[theory/g2_divergence/L9334_completion_quantized_clock/_index|L9334]].
These controls test proposed implications, not an ordinary divergent example.
All finite observations are reproduced by the [evidence](evidence/_index.md).

## A carry trap at the actual original bit boundary

Let $N\ge5$ be odd, $n=8^N-5$, $m=(n-1)/2$, and $\alpha=1/2$.
For $0\le r\le N$ the input has

$$
x_{3r}=9^r8^{N-r}-5,\quad P_x(3r)=(9/8)^r,\quad
H_x(3r)=n+5-4(8/9)^r.
$$

The first output values are
$y_1=3\,2^{3N-2}-4$, $y_2=3\,2^{3N-3}-2$, and
$y_3=3\,2^{3N-4}-1$, giving

$$
H_y(1)=(n+1)/2,\quad H_y(2)=(n+1)/2+2/3,\quad
H_y(3)=(n+5)/2.
$$

For every $4\le r\le N$, direct comparison with $H_x(3r)/2$ therefore
selects exactly output time 2. The coefficients are

$$
a_{3r}=\frac38(8/9)^r,\qquad
\beta_{3r}=-1+\frac32(8/9)^r. \tag{1}
$$

Here $B=3N$ is the true bitlength of $n$. At that cut all subsequent
original source bits vanish, yet the displayed slope tends to zero across
the family and its reduced denominator is $3^{2N-1}$. This refutes a
source-independent lower bound at that boundary. It does not refute an
eventual bound depending on a fixed divergent source or under completion
matching.

For $N=5,7,11,21,51,101$, the full input envelopes at $B$ are respectively
10, 0, 0, 1, 0, 4. Each finite orbit is computed to the 1,2 cycle, so these
are full-future values. At $N=101$ there are 37 post-boundary cuts with
$D_x\le6$ before the first input order loss, at time 357. None is a
divergent counterexample. The later completion clocks can make very long
advances, but every such edge remains exact and uses new slopes.

## Paid B sources and real compactness

For the B candidates in the [sketch](_index.md), put
$\alpha=17\,3^{22}/2^{38}$. On the six lifts $j=0,1,2,5,11,37$, the
completion quantizer passes the original restricted-palette exits while
using respectively 31, 18, 100, 30, 42, 28 distinct slopes before input
order loss. The same-clock shifted carry with $s=t-33$ becomes positive
first at times 42, 45, 50, 45, 47, 45. Thus its negative sign is not
preserved by unrestricted literal continuation on these finite histories.

A different elementary family separates compact real bounds from rational
finiteness. Set $n=2^B$, $m=1$, $\alpha=1$. At the true source boundary
$t=B+1$ the input equals 2. The quantizer stops at output 2 and has
$1\le a<4/3$, $-1<\beta\le0$. Writing its output clock as $2j+1$,

$$
a=3^j2^{B-2j}.
$$

For $B=10,30,100,300$, the output clocks are 49, 145, 481, 1445, and
the reduced slope denominators have 39, 115, 381, 1145 binary digits.
These examples have compact real coefficients and growing denominators
across ordinary sources. They are convergent and not stable forward minima.

## Fixed-pair infinite cousin controls

For positive quinary use $h=1/3$, input cycle
$13,33,83,208,104,52,26$, output cycle $1,3,8,4,2$, and $\alpha=1$.
Both completions tend to infinity, so the positive-increment quantizer is
cofinal. Its coefficients stay in a compact positive real interval because
both state sequences are finite and $-1/3<\beta\le0$. At input time
$7r$, write output time $5j+\ell$ with $\ell\in\{2,3,4\}$. Its slope is

$$
a=5^{2j+2-3r}2^{7r-5j-\ell}.
$$

The exponent matrix in $(r,j)$ has determinant one. Finitely many rational
slopes and finitely many phases would bound $r$, which is impossible. Thus
one fixed ordinary pair has infinitely many canonical slopes despite real
compactness and vanishing original source bits. The exponent relations also
give an asymptotically linear clock.

For signed ternary use $h=-1$, input cycle
$17,25,37,55,82,41,61,91,136,68,34$, output cycle $5,7,10$, and
$\alpha=1/8$. Both positive shifted completions decrease to zero.
Reverse the completion comparison; its offset satisfies $0\le\beta<1$.
At input time $11r$, output time is $3j+2$ and

$$
a=3^{2j+2-7r}2^{11r-3j-5}.
$$

The exponent matrix has determinant $-1$, again proving infinitely many
slopes, real compactness, and an asymptotically linear clock. These are
obstructions to finiteness of the specified canonical coefficients, not to
every possible palette on those cycles. They do not meet the divergent,
finite-positive-completion hypotheses of the desired ternary exclusion.

## Formal control and scope

The quantizer algebra works for prescribed real parity branches with finite
completion too. For two real starts on the same branch, choose
$\alpha=K_y/K_x$; this ratio need not be rational for an infinite arbitrary
word. The evidence uses three forced-bit prefixes of the L4541 construction,
then explicitly continues by $110$ forever, so
$K=(x_L+5)/P_L$ is exactly rational. It checks 5937 selected input cuts
from real starts 27 and 13. The endpoints at the forced cuts are not ordinary
integers. This is a formal prefix-and-tail control, not the entire infinite
L4541 tape and not a succession of ordinary sources asserted as one orbit.

The positive-three H2 consumer uses $3\log_2(3/2)-2<0$; the quinary
analogue is positive. Neither that consumer nor the identities above supply
completion matching, finite slope range, or a fixed paid nonexact reset.
