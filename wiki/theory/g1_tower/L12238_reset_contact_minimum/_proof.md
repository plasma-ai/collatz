---
name: theory/g1_tower/L12238_reset_contact_minimum/_proof
desc: "Complete author proof and exact scope of L12238."
created: 2026-10-29T20:50:00Z
updated: 2026-10-29T20:50:00Z
---

# theory/g1_tower/L12238_reset_contact_minimum/_proof

***

## One literal prefix, varying ordinary starts

Let $a=2^{20}$, let $d\ge8$ be even, and put
$x_d=a(2^{d+5}-101)/3$, $C_d=x_d+1$.
The quotient is an odd positive integer. After the initial twenty even
steps, three successive odd-run exits are

$$
2(2^{d+3}-25),\quad
2(27\cdot2^{d-1}-41),\quad
8(729\cdot2^{d-7}-17).
$$

They have respectively one, one and three even steps. The initial
literal word is $E^{20}OEO^3EO^3E^3$, and hence

$$
F=(a-1)+az+2az^4+28az^7+O(z^8).
$$

With $P=F_{<5}$, direct evaluation gives

$$
\varepsilon_d=\frac{28a(2/3)^7}{C_d+P(2/3)}
              =\frac{112}{729\cdot2^d-2160}\longrightarrow0.
$$

The starts vary with $d$. This is a local control against a uniform
reset-mass argument, not a sequence of cuts of one fixed H1 orbit.

## Global coefficient minimum

Use $p=3$, degree four, equal caps three and contact order eight.
The complete coefficient weight in position $(j,h)$ is
$2^h3^{3-h}C^j$.
After eliminating $Q_0$ by its first four unit contact rows, the
remaining system for a degree-one contact is, on $Q_1$'s coefficients,

$$
\begin{pmatrix}
2a&0&0&a\\0&2a&0&0\\0&0&2a&0\\28a&0&0&2a
\end{pmatrix},\qquad \det=-96a^4\ne0.
$$

Thus every nonzero contact has some $Y$-degree at least two.
The explicit contact

$$
S=z^3(Y-(a-1))^2-\frac a2z(Y-(a-1))+\frac{a^2}{2}z^2
$$

has image

$$
J(X)=8X^2+(25a-16)X+23a^2-25a+8.
$$

Expansion verifies the contact rows below eight. Its coefficient signs
make its complete weighted $\ell^1$ price equal to $J(C)$.
For $C\ge8a$,

$$
J(C)<12C^2,\qquad J(C)<8C^3.
$$

Any contact with price at most this value has no $Y$-degree at least
three, since even its cheapest such coordinate costs $8C^3$.
A coordinate of $Q_2$ outside $z^3$ costs at least $12C^2$; a
coefficient of magnitude two at $z^3$ costs at least $16C^2$.
The no-linear-contact result therefore forces $Q_2=\pm z^3$.
The invertible lower subsystem then uniquely determines $Q_1,Q_0$,
giving exactly $\pm S$. This proves the global minimum over every
nonzero contact, including every changed head or value class.
All $C_d$ satisfy $C_d\ge8a$.

## The uniform value ideal

The source prefix and contact lattice do not vary with $d$.
At $C_8$ exact integer HNF gives value gcd $2^{49}$, and every basis
image $B$ satisfies $2^{16}\mid B'(C_8)$. The evidence recomputes
these two finite obligations from the eight contact rows.
For every even $d\ge8$,

$$
C_d-C_8=2^{33}(2^{d-8}-1)/3\in2^{33}\mathbb Z.
$$

In the integral Taylor expansion of $B(C_d)$, the linear term has
valuation at least $49$ and all higher terms at least $66$. Thus every
value remains divisible by $2^{49}$. The explicit minimizer has

$$
J(C_d)=2^{49}m_d,\qquad
m_d=\frac{2^{2d+4}-1541\cdot2^{d-4}+145}{9}\in2\mathbb Z+1.
$$

The integer quotient follows by substituting $C_d$; its numerator is
odd. The same finite HNF also gives an integral contact lift of the
constant polynomial $2^{49}$. Since this contact lattice does not depend
on $d$, that constant excludes an odd factor in every value gcd. This
proves the full value ideal is exactly $2^{49}\mathbb Z$.
Odd saturation does not change its binary valuation. The polynomial
$J$ has content eight, so its primitive margin at this conductor is
$-\log_2m_d<0$. In particular vanishing relative reset mass does not
make the complete coefficient price affordable uniformly in the incoming
source data.

## Price the original image directly

The complete odd-saturated image is independent of $C_d$. Its affine
intersection, retained in
[[theory/g1_tower/L12228_third_reset_price/_index|L12228, affine original-image congruence]],
is

$$
J_{t,u}(X)=2^{18}t(X-b)+2^{49}u,\qquad
b=649a+1=680525825,\quad t,u\in\mathbb Z.
$$

The checker reconstructs that intersection and an integral coefficient
lift of $2^{18}(X-b)$ from the same prefix. Set
$B_d=2^{18}(C_d+b)$. For all $d$ in the stated family,
$B_d<C_d^2$, $C_d+b<2C_d$, and $2b<2^{31}$.
Every original polynomial of norm at most $B_d$ is affine.
Its slope norm forces $|t|\le1$. If $t=0$, every nonzero coefficient
has valuation at least $49$, so the positive primitive-conductor layer
excludes it. If $t=\pm1$, the remaining constant allowance and
$2b<2^{31}$ force $u=0$. This proves the two claimed minimizers and
the exact minimum on $v_2(\operatorname{content})<49$.

Their primitive polynomial is $X-b$, with

$$
V=31,\quad C_d-b=2^{31}(2^{d-6}-1)/3,\quad
\|X-b\|_{C_d}=C_d+b>2^{31}.
$$

The original-image repair removes a large unnecessary coefficient-lift
price. Its margin remains negative. A primitive odd factor may be
removed inside the odd-saturated image; its removal is not a source of
extra precision. This calculation excludes no control orbit and says
nothing uniform in $d$ for a single fixed $C$.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/blocked_phases/evidence/_index|exact evidence entry point]] reconstructs every finite
input used above and checks the retained witness coordinates.
