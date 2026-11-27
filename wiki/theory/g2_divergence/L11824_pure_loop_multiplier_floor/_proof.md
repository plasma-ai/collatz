---
name: theory/g2_divergence/L11824_pure_loop_multiplier_floor/_proof
title: The source trough pays for long output runs
desc: A rational source shadow bounds each pure-loop product; a descending potential contradicts eventual large output envelope under an all-clock input floor.
tags: []
sources: []
created: 2026-10-29T20:45:00Z
updated: 2026-10-29T20:45:00Z
---

# The source trough pays for long output runs

This proves
[[theory/g2_divergence/L11824_pure_loop_multiplier_floor/_index|L11824]]
at author standing. A bit 1 denotes $x\mapsto(3x+1)/2$ and a bit 0
denotes $x\mapsto x/2$, whether or not a formal real state has that
parity. For a word $w$ of length $L$ and odd count $A$, write
$F_w(x)=(3^A x+C_w)/2^L$.

## The cost of a pure loop

Consider a permitted pair $(u,v)$ with $r$ ones and length $L$.
Substitute

$$
z_r=3+2^{r+1}/3^r
$$

into its affine identity. The formal output starts at
$-1+(2/3)^r$, reaches zero after $r$ odd steps, and remains zero
through the remaining even steps. Consequently $F_u(z_r)=5$.

The input word is the actual parity itinerary of the odd-denominator
rational $z_r$. Indeed, the first wrong parity creates an even denominator
in lowest terms; each subsequent branch increases its power of two and
cannot produce the integral endpoint 5. All its rational states are
positive.

The congruence $z_r\equiv3\pmod {2^{r+1}}$ forces the first $r$ input
bits to be those of the ordinary orbit of 3. For $r\ge5$, they have
$\lfloor r/2\rfloor$ ones and multiplier

$$
p_r=3^{\lfloor r/2\rfloor}/2^r.
$$

The remaining $\lceil r/2\rceil$ ones require at least that many more
clocks, so $L\ge3r/2$. At clock $r$ the rational input is at least
$T^r(3)\ge1$. The suffix ends at 5 and has nonnegative affine carry,
so its multiplier is at most 5. Thus

$$
P_{\rm loop}=3^r/2^L\le5p_r. \tag{1}
$$

For completeness, the small cases require no unbounded computation.
Starting at $z_r$, the rational itinerary through its $r$th odd step
has integral values $7,10,4,1$ for $r=1,2,3,4$, respectively. These
are obtained by direct substitution in the two branches. All subsequent
steps must be even because all $r$ odd steps have been used.
Only 10 can reach 5 that way: $r=2$, $u=v=110$, $L=3$.
This proves $L\ge3r/2$ for every nonempty permitted loop.
In particular every output block ends in an even bit, so odd runs
do not cross its boundaries.

Use base-two logarithms and put

$$
a=\log_2 3,\quad \rho=2a/3-1,\quad \kappa=1-a/2,\quad
\eta=a(a-1)/3,\quad K=(2a/3)\log_2 5.
$$

Every block satisfies

$$
\log_2 P_{\rm loop}\le\rho L. \tag{2}
$$

For $r\ge5$, (1) gives
$L\ge(1+a/2)r-\log_2 5$, and hence the stronger bound

$$
\log_2 P_{\rm loop}\le\rho L-\eta r+K. \tag{3}
$$

These inequalities hold for every permitted block, rather than only
the finite sample of loops in the evidence.

## A potential bounded below at every large run

Assume $P(t)\ge p_*>0$ at every input clock. At a block boundary $t_j$
whose output run is $r_j\ge17$, let

$$
Z_j=\log_2 P(t_j),\qquad
\theta=3\rho/2=a-3/2,\qquad V_j=Z_j-\theta r_j.
$$

The input prefix of $r_j$ steps has multiplier $p_{r_j}$.
The floor at the interior clock $t_j+r_j$ gives

$$
Z_j\ge\log_2 p_*+\kappa r_j.
$$

Since $\kappa-\theta=(5-3a)/2>0$, using $27<32$, all these $V_j$
are bounded below by $\log_2 p_*$. This is the point where a floor
only at block boundaries would not suffice.

Suppose for contradiction that $D_v(s)>48$ at every sufficiently
late clock. There must then be arbitrarily late runs of length at
least 17. Choose one, at $t_j$. At the even clock $t_j+r_j$,
some future run has penalized score greater than 48. Replacing
a point inside that run by its initial clock increases the score.
It therefore supplies a later boundary $t_l$, with $r_l\ge17$ and

$$
\delta=t_l-t_j<r_j+(3/2)r_l-24. \tag{4}
$$

This uses only a finite witness to the strict inequality; it also works
when an initially defined formal envelope is infinite.

Apply (3) to the first block and (2) to all subsequent complete
blocks between the two boundaries. Then

$$
Z_l-Z_j\le\rho\delta-\eta r_j+K,
$$

and (4) gives

$$
V_l-V_j<-(\eta-(5/2)\rho)r_j+K-24\rho. \tag{5}
$$

There is a uniform negative upper bound. The elementary integer
inequalities $9>8$, $243<256$, and $125<128$ give
$3/2<a<8/5$ and $\log_2 5<7/3$. The function
$(a^2-6a+15/2)/3$ is decreasing on this interval, so

$$
\eta-(5/2)\rho\ge23/150,\qquad K<112/45.
$$

As $\rho>0$ and $r_j\ge17$, (5) drops the potential by more than

$$
(23/150)17-112/45=53/450>0.
$$

Repeating the selection produces infinitely many such drops, contradicting
the lower bound. Thus $D_v(s)\le48$ cofinally. A finite initial segment
and a later finite envelope show that every earlier envelope is finite
as well.

## Conversion to present-dominated clocks

For a binary tape with finite envelopes, call $t$ present-dominated
when $D_v(t)=3d_v(t)$. At every other clock,
$D_v(t+1)=D_v(t)+2$. If $D_v(s)\le W$, sufficiently late $s$ has a
present-dominated clock among itself and its preceding
$\lfloor W/2\rfloor+1$ clocks; otherwise backward iteration makes
the nonnegative envelope negative. For the last such clock $p<s$,
$D_v(p+1)\le W$. At a present-dominated odd clock the immediate
depth drops by one, giving $D_v(p)\le D_v(p+1)+3$; at an even one
$D_v(p)=0$. Therefore $D_v(p)\le W+3$.
Taking $W=48$ proves cofinal present-dominated depths at most 17.

## Consequence and controls

If a complete permitted tape has output envelope tending to infinity
at all clocks, it must have $\inf_tP(t)=0$. For any positive formal
input trajectory, its increasing coordinate
$(x_t+1)/P(t)$ is at least $1/P(t)$ and is therefore unbounded.
This implication does not assert that such a tape exists, that
successful pure-loop parameters are unbounded, or that any infinite
tape has an ordinary positive realization.

The exact native block 110 has commuting half-offset $5$ for
$3x+1$, $-5$ for $3x-1$, and $7/17$ for $5x+1$.
At the signed-three cycle minimum 5 the native half-output is 5,
without strict price. The positive-five half map
$(17x-7)/34$ is integral at no integer $x$, by reduction modulo 17.
The strict coefficient $\kappa-\theta>0$ also fails with 5 in
place of 3. These are positive-three restrictions, not a generic
integrality argument excluding the native controls.
