---
name: theory/g0_cycles/L2626_exact_row_zones/_proof
desc: An integer row defect inside one modulus must vanish; the resulting exact zones classify flat and steep assignments.
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T06:45:00Z
---

# theory/g0_cycles/L2626_exact_row_zones/_proof

***

Let a positive exponent word have length $K\ge2$, sum $E$, and distinct
rational unit-cycle values $y_i>1$ satisfying
$2^{e_i}y_{i+1}=3y_i+1$ cyclically. Put $\rho=3^K/2^E<1$ and choose a
homogeneous record phase. If $S_i=\sum_{j<i}e_j$, then

$$
u_i=3^i2^{-S_i},\qquad
y_i=u_i y_0+\beta_i,\qquad
u_i>\rho\quad(0\le i<K),\qquad
1<y_0<H={K\over3(1-\rho)}.
$$

The intervals are $I_i=[u_i+\beta_i,u_iH+\beta_i)$. At depths $t,t$,
where $t=B-1$ and $B=\lceil\log_2H\rceil+2$, the same selected integer
$p_i$ belongs to the dyadic outgoing and ternary incoming class modulo
$M_i=2^{F_i+1}3^t$, with $F_i=\sum_{j=0}^{t-1}e_{i+j}$.

By [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|the shared-row overlap lemma]],
the integer defect

$$
R_i=2^{e_i}p_{i+1}-3p_i-1
$$

is divisible by $M_i$. Writing $z_i=(p_i-\beta_i)/u_i\in[1,H)$ gives,
for $i<K-1$,

$$
R_i=3u_i(z_{i+1}-z_i),\qquad |R_i|<3u_i(H-1).
$$

At closure the separate identity is

$$
R_{K-1}=2^{e_{K-1}}
 \{z_0-\rho z_{K-1}-(1-\rho)y_0\},\qquad
|R_{K-1}|<2^{e_{K-1}}(H-1).
$$

Indeed $\rho z_{K-1}+(1-\rho)y_0$ lies strictly between 1 and $H$.
No equality between neighboring moduli is assumed.

If $3u_i(H-1)\le M_i$, the nonclosing defect is an integer multiple of
$M_i$ with smaller absolute value, hence is zero. All exponents are positive,
so

$$
M_i\ge2^B3^{B-1}\ge12H^{1+\log_2 3}.
$$

Consequently $u_i\le4H^{\log_2 3}$ suffices. For the closing row,
$F_{K-1}\ge e_{K-1}+B-2$ gives

$$
M_{K-1}\ge2^{e_{K-1}}2^{B-1}3^{B-1}
 >2^{e_{K-1}}(H-1),
$$

which forces that row without a gain hypothesis.

If every row is forced, the selected list is a fixed point of the return map
$x\mapsto\rho x+\beta_K$. Its unique fixed point is $y_0$, and propagation
gives $p_i=y_i$ throughout. Conversely, integrality of $y_0$ implies
integrality at every phase: all reduced phase denominators are the same and
prime to six, or equivalently this follows by propagating the rational rows
and using their odd denominators. These values are distinct odd integers,
have gaps at least two, belong to their classes, and lie in their intervals
because $1<y_0<H$. They form the unique feasible assignment.

Otherwise let $a$ be the first unforced row. Rows $0,\ldots,a-1$ are literal,
so $p_0\in[1,H)$ is an ordinary positive odd integer with the prescribed
trajectory through $p_a$. Its outgoing class at phase $a$ specifies another
$t$ exact shortcut exponents. These are literal steps of the same integer,
even if the prescribed cyclic window wraps. Also

$$
u_a>{M_a\over3(H-1)}
 \ge {4H^{1+\log_2 3}\over H-1}
 >4H^{\log_2 3}>4p_0^{\log_2 3}.
$$

For a maximal forced suffix $c,\ldots,K-1$, invert those literal rows from
$p_0$ to $p_c$. Its incoming congruence supplies $t$ further inverse rows.
An integral inverse $(2^e p-1)/3$ from a positive odd integer is positive
and odd. This proves the backward assertion.

The lattice step is indispensable: an integer multiple of a modulus inside
its strict bound vanishes. A rational or 2-adic representative supplies no
such implication. Global order is necessary for the original test, but is
not needed for these size-forcing deductions.

## Scope of the reduction

For a fixed flat word, ordered feasibility is exactly integrality, not an
integrality exclusion. For steep words the ordinary bound

$$
{3^a\over2^{S_a(n)}}\le4n^{\log_2 3}
\quad\hbox{for all positive odd }n\hbox{ and }a\ge0
$$

would suffice to reject the assignment. This bound is not proved here.
Together with the absence of flat nontrivial integer cycles it implies
L2625 and the ordinary cycle target. No converse from L2625 to the excursion
bound is established. In particular, the result does not classify all
orbit-conditioned nonlinear threshold constructions.

The integer multiplier-five and positive-offset controls remain feasible.
Their analogous row bounds do not exclude their literal cycles. Negative
forcing has $\rho>1$ and does not satisfy the contracting record hypothesis.
The trivial unit source lies outside $K\ge2$, $y_i>1$.
