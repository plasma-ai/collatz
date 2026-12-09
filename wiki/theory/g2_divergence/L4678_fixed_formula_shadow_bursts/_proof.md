---
name: theory/g2_divergence/L4678_fixed_formula_shadow_bursts/_proof
title: The two-tail preload and its binary contact cost
desc: Exact guards, positive completions, finite floors, a bounded negative reset, and an all-parameter charge for a fixed rational center.
tags: []
sources: []
created: 2026-10-27T21:20:00Z
updated: 2026-12-09T08:21:53Z
---

# The two-tail preload and its binary contact cost

***

Use $z=x+1$, $T(x)=(3x+1)/2$ at odd $x$ and $x/2$ at even $x$.
For a binary word $w$ of length $L$ and weight $O$, write
$z\mapsto(3^Oz+E(w))/2^L$. The integer $E$ is obtained by multiplying
the current deposit by three at each odd bit and adding $2^t$ at each
even bit at clock $t$. Let $\operatorname{seed}(w)$ be the least
nonnegative integer whose first $L$ parities are $w$. It is
$(-E(w)3^{-O}-1)\bmod2^L$.

## The phase and original guard

Put $A=43/64$, $b_0=-1325/4$, and
$P=11110110111011011110$, the unit-gap depth word $(4,2,3,2,4)$.
Its seed is 108655 modulo $2^{20}$. On that guard
$m=A(n+1)+b_0-1=(43n-21221)/64$ is positive, has depth five,
and is less than $n$, which has depth four. Thus
$J_9(m)/J_9(n)=((m+1)/(n+1))^9/2^8<1$.

The rational input $-3026819/1594323$ follows $P$ to $-5$ and then
the input two-tail $110110\ldots$. At clock 27 the input/output
phases are $(-7,-34)$ and their odd-count defect is $-5$.
Every next 33 clocks restores both rational phases, uses 22 input odds
and 21 output odds, and decreases the defect by one. Direct substitution
in the affine coordinate identity therefore gives, at $u=27+33j$,

$$
a=\frac{43}{64\,3^{5+j}},\qquad b=-33+6a,\qquad
q=-b/a-1=-7+\frac{2112}{43}3^{5+j}.
$$

These states apply to each positive completion with the full binary guard;
the rational orbit is only a device for specifying that guard.

## Choosing and preserving the whole burst guard

Let $v=101101010$ and $w_R=v(111111110)^R$, of length $K=9+9R$.
Its cylinder residue $r=\operatorname{seed}(w_R)$ satisfies
$r+7\equiv0\pmod {64}$. The condition $q\equiv r\pmod {2^K}$
is equivalent to

$$
3^j\equiv\frac{43(r+7)/64}{33\,3^5}\pmod {2^{K-6}}.
$$

The first nine bits of $v$ make the right side 1 modulo eight.
The powers of three modulo $2^m$, $m\ge3$, are exactly the units
equal to 1 or 3 modulo eight, and have order $2^{m-2}$.
This follows from $v_2(3^{2^s}-1)=s+2$ for $s\ge1$ and the odd
powers' class modulo eight. There is consequently one exponent class
$j_R\pmod {2^{K-8}}$. Increase $j$ within it to ensure $j\ge4K+10$.

Set $H=5+j$. At clock $u$ prescribe the single residue

$$
x_u\equiv q+\frac{2^{K+6}}{43}3^{H-K}\pmod {2^{2K+6}}.
$$

All denominators here are odd. Since $z_y=a(x_u-q)$, this gives
$z_y\equiv2^K3^{-K}\pmod {2^{2K}}$. The output therefore has
exactly $K$ odd steps followed by at least $K$ even steps. The input's
first $K$ bits are $w_R$. Retain all $2K+6$ determined input bits.
Their first six agree with the acquired two-tail guard, so their pullback
through the fixed prefix preserves the original pair and its clocks.

## Positive completion, floor, and full initial depth

For the resulting finite input word $w$ of length $L$, weight $O$, append
$c=\lfloor\operatorname{bitlength}((5\,3^O+1)^3)/2\rfloor+2$ zeros.
Choose

$$
n=\operatorname{seed}(w0^c)+h_0 2^{L+c},\qquad h_0\in\{1,2,3\},
$$

to give either specified class modulo three. This is one positive original
with the complete required word. At its end the value is below $5\,3^O$:
the homogeneous term is less than $4\,3^O$ and the accumulated odd
injections are less than $(3/2)^O<3^O$. The choice of $c$ gives
$(x_{L+c}+1)^3<2^{2(L+c)}$.

The finite initial prefix to clock 27 satisfies the homogeneous floor
$P_x(t)^9 2^{8(4-d(x_t))}\ge1$ at every cut, as direct evaluation of
$P1101101$ with its next zero shows. This short exact evaluation is
included in the evidence. Thereafter the preload input depths are at
most two, its three-step multiplier is $9/8$, and its least phase
multiplier is already greater than one. In particular $P_x(27)>1$.
Each 33-clock preload buys more than one bit, since $3^{22}>2^{34}$.
Thus $z_x(u)>2^jz_x(0)$.

At each of the next $2K+6$ clocks,
$z_x(u+s)\ge2^{j-s}z_x(0)$ and $d(x_{u+s})\le2K+6$;
the appended zero bounds the depth at the ending cut too. Consequently

$$
\frac{J_9(x_{u+s})}{J_9(n)}
\ge2^{9j-34K-70}>1.
$$

This proves the claimed finite forward floor. The initial prefix has
maximum $3d(x_t)-2t=12$, the two-tail depths are at most two, and
$3(2K+6)-2u<12$. The appended zeros contribute no new maximum.
Finally $z(T^s x)\le(3/2)^sz(x)$ and $27<32$ show that the
displayed endpoint cube inequality excludes every later contribution.
Thus the **whole** $D(n)$ is 12, without assuming convergence.

## Carry return

At $u$, $c_0=-b=33-6a\in(32,33)$. During the output odd burst,
$a_s\le a3^K<1$ and
$c_{s+1}=3c_s/2+a_{s+1}(1-\epsilon_s)/2$.
It follows that

$$
32(3/2)^K<c_K<36(3/2)^K.
$$

The input multiplier is $3^{5+8R}/2^{9+9R}>1$; the base inequality
$3^{13}>2^{18}$ and $3^8>2^9$ prove this for every $R\ge1$.
During the ensuing output-even steps the slope does not increase and

$$
(c_s-1)/2\le c_{s+1}\le c_s/2.
$$

The first cut with $c\le400$ lies in $(399/2,400]$ and occurs in
at most $K$ steps, since $36(3/4)^K<400$. All preceding carries
are negative. No assertion about a terminal rational cycle was needed.

## A fixed center pays the preload

The word $v(1^80)^\infty$ has negative rational source
$\xi=-2053975/489969$. Its primitive height is
$2053975+489969=2543944<2^{22}$. Since $q>0$ and $\xi<0$,
their difference is nonzero. Matching $K$ parity bits for odd-denominator
rationals is equivalent to congruence modulo $2^K$. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Thus

$$
0<M=489969(513216\,3^j-301)+43\cdot2053975,
\qquad 2^K\mid M.
$$

Using $513517<2^{19}$, the stated primitive height, and
$3^j<2^{2j}$ gives $M<2^{2j+41}$, hence $K<2j+41$.
The first eighteen bits give exactly $j=148\pmod {1024}$ by the
same modular exponent equation. Every $R\ge1$ shares those bits, so

$$
3K-66j<123-60j<0.
$$

The burst therefore cannot cover back to the phase-27 boundary of its
preload. This is an all-parameter charge for this fixed template, not
an arbitrary-continuation theorem. A uniform contracting burst estimate
with additive cost depending only on the fixed formula, initial depths,
initial $D(n)$, and stated carry intervals is false: these data stay
fixed while the input expands on arbitrarily long bursts. A cost using
the actual defect, original height, or changing-center height is not
excluded. Each parameter has its own positive integer completion.
