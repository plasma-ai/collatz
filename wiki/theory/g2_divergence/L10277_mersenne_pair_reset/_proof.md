---
name: theory/g2_divergence/L10277_mersenne_pair_reset/_proof
title: Proof of exact all-weight quality collapse after a mersenne pair reset
desc: Complete author argument with original-height costs and the precise scope of the obstruction.
tags: []
sources: []
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T05:14:25Z
---

# Proof of exact all-weight quality collapse after a mersenne pair reset

This is the complete author-recorded argument for [[theory/g2_divergence/L10277_mersenne_pair_reset/_index|L10277]].

We use [[theory/g2_divergence/L4913_original_pair_content/_index|L4913's full content and primitive quality]], retaining the original $n$.

## Actual rows and the original floor

After $m$ consecutive odd steps the value is $3^m-1$.
Since $m\equiv6\pmod{16}$, $3^m\equiv25\pmod{64}$. Thus
$$
c=(3^m-1)/8\quad\text{is odd and }c\equiv3\pmod8.
$$
The cuts $m-1,m+3$ have rows
$$
F_i=3^{m-1}(z+1)-2^{m-1},\qquad
F_j=3^m(z+1)-2^m.
$$
Their weighted difference $2F_i-F_j=-3^{m-1}(z+1)$
has primitive row $(-1,-1)$, precision $m$, and quality $2^{m-1}$.
Both endpoint states are odd, of depths one and two.

After advancing each odd endpoint once, the rows at $m,m+4$ are
$$
G_i=3^m(z+1)-2^m,\qquad
G_j=3^{m+1}(z+1)+5\cdot2^m.                  \tag{1}
$$
The intervening deposit is eight. The initial odd run increases; its following three halvings end at $c>2^m-1$ for $m\ge6$, since the inequality holds at six and strengthens with $m$. The next odd step increases again. This proves the complete prefix floor.

## Every integer weight

Put
$$
\Delta=2^{d_+}-3\cdot2^{d_-},\qquad
\eta=2^{d_+}+5\cdot2^{d_-}.
$$
The raw pair from (1) is
$$
A=3^m\Delta,\qquad B=A-2^m\eta.
$$
Here $\Delta$ is nonzero and prime to three; the segment deposit eight gives $\gamma=1$, including at $d=0$ where $\Delta=-2$. Moreover
$\rho=\min(m,v_3(\eta))$.
Evaluation at $n=2^m-1$ gives
$$
v_2(An+B)=
\begin{cases}
m+3,& d\le0,\\
m+5,& d=1,\\
m+4,& d\ge2.
\end{cases}                                                \tag{2}
$$
To see this for $d\ge0$, divide the evaluation by $2^{m+3}$:
the result is $c(2^d-3)-1$. At $d=0$ it is odd, at $d=1$ it is $-c-1$ of valuation two, and at $d\ge2$ it has valuation one, using $c\equiv3\pmod8$. For $d<0$, writing $t=2^{-d}$, the same normalized evaluation is $c(1-3t)-t$, which is odd. In particular every evaluated pair here is nonzero.

Since the raw height is at least $3^m|\Delta|$, (2) and $3^\rho\le\eta$ give the following upper bounds, each multiplied by $(2/3)^m$:
$$
\begin{array}{c|cccc}
d&d<0&d=0&d=1&d\ge3\\ \hline
\text{upper factor}&88/5&12&32&208/5 .
\end{array}                                                \tag{3}
$$
For $d<0$, $(1+5t)/(3t-1)\le11/5$ for $t\ge2$.
At $d=0$, $\rho=1$, and at $d=1$, $\rho=0$.
For $d\ge3$, $(2^d+5)/(2^d-3)\le13/5$.
These observations prove each entry of (3).

At $d=2$, $\Delta=1,\eta=9$, so the full gcd is nine. The primitive row is exactly
$$
(3^{m-2},\,3^{m-2}-2^m).
$$
Its second coefficient is positive for $m\ge6$; (2) gives precision $m+4$. Its quality is
$$
Q_{\max}=\frac{2^{m+4}}{2\cdot3^{m-2}-2^m}
 >72(2/3)^m.
$$
Since every factor in (3) is less than $72$, this is the unique maximum over all integer weights, including both infinite tails. Also
$$
Q_{\max}<144(2/3)^m,
$$
because $3^{m-2}>2^m$ for $m\ge6$.
The exact expression
$16/((2/9)(3/2)^m-1)$ is decreasing. At $m=22$ it is
$33554432/3484687249<1$; this proves the stated threshold and limit.

## Exact full-future certificate at the finite witness

For every positive integer $x$, set $h=\lceil\log_2(x+1)\rceil$.
The universal inequality
$T^u(x)+1\le(3/2)^u(x+1)$ implies
$$
2^{3d(T^ux)-2u}\le (x+1)^3(27/32)^u.
$$
As $2\cdot27^5<32^5$, the right side is less than one for $u\ge15h$.
Consequently $D(x)$ is exactly the maximum over $0\le u<15h$.
This finite certificate needs no eventual-cycle assumption.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/_index|retained exact-arithmetic entry point]] applies that bound separately at the four actual states for $m=22$. It obtains $(d,D)=(1,3),(2,6),(0,0),(1,3)$, with each maximum attained at the current time. Thus all four cuts are full pd, and their full original prefixes satisfy the floor already proved.

The old quality is $2097152$, whereas the new all-weight maximum is below one. This refutes the pointwise local preservation rule with precisely the original floor and these full-pd hypotheses. It does not refute a statement additionally conditioned on divergence. Uniform pd over this family is false: the same finite-horizon check at $m=230$ gives $D=(4,12,6,14)$ at current depths $(1,2,0,1)$.
