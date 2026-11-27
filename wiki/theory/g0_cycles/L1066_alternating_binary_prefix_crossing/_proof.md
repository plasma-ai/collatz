---
name: theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_proof
desc: "An exact antiperiodic comparison, exclusion of zero differences, and a constructive small odd residual at a sign crossing."
tags: []
sources: []
created: 2026-10-24T19:35:42Z
updated: 2026-10-24T19:35:42Z
---

# theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_proof

***

Write $X=2^a$, $Y=3^t$, and $V_i=\sum_{j<i}v_j$.
Let $r$ be the base numerator, and let $r_b$ be the numerator
after the interior prefix changes but before the final decoration:

$$
r=\sum_{i<t}3^{t-1-i}2^{V_i},\qquad
r_b=\sum_{i<t}3^{t-1-i}2^{V_i+d_b(i)}.
$$

Since $d_b(0)=0$, their first summands are unchanged. Thus

$$
r\le r_b\le2r-3^{t-1}<2r.
$$

The two final-exponent decorations give exact boundary equations

$$
2Xx_t=Yx_0+r_0,\qquad
Xx_0=2Yx_t+2r_1.
$$

Subtracting them in the appropriate order yields

$$
z_0:=x_0-2x_t=\frac{2r_1-r_0}{X+Y}>0. \tag{1}
$$

This uses the numerators of the actual two copies; their interior
carry patterns need not agree.

## The comparison recurrence

For $0\le i<t$, define

$$
y_{0,i}=2^{d_0(i)}x_i,\qquad
y_{1,i}=2^{1+d_1(i)}x_{t+i},\qquad
z_i=y_{0,i}-y_{1,i}.
$$

At the endpoints put $y_{0,t}=2x_t$, $y_{1,t}=x_0$,
so $z_t=-z_0<0$. Substituting the literal exponent formula
in $2^{e_j}x_{j+1}=3x_j+1$, including its final letter,
gives

$$
2^{v_i}y_{0,i+1}=3y_{0,i}+2^{d_0(i)},\qquad
2^{v_i}y_{1,i+1}=3y_{1,i}+2^{1+d_1(i)}.
$$

Consequently

$$
2^{v_i}z_{i+1}
 =3z_i+2^{d_0(i)}-2^{1+d_1(i)}. \tag{2}
$$

The forcing difference belongs to $\{-3,-2,-1,0\}$, independently
of the number of changed prefixes.

## Why a comparison value cannot be zero

The rational cycle values have the form $x_j=\rho_j/\Delta$,
where $\Delta>0$ and every $\rho_j$ are odd. Their 2-adic
valuations are therefore zero. If $z_i=0$, equality of the two
scaled values first forces

$$
d_0(i)=1+d_1(i),\qquad x_i=x_{t+i}.
$$

The possible bits are then $d_0(i)=1$, $d_1(i)=0$.
The equality of unscaled rational values forces equality of all their
future exponents and values. Indeed, their next exponents are exactly
$v_2(3x+1)$, because the next rational values also have 2-adic valuation
zero. Iterating this deterministic rule shows $e_j=e_{j+t}$ for
every cyclic index $j$.

But the first half has exponent sum $a+1$ and the second has sum
$a-1$. They cannot be identical. Thus no $z_i$ vanishes. This
argument is already valid on the rational word; it does not assume
the integrality being contradicted.

## The selected residual and integrality

By (1), $z_0>0>z_t$. Since no comparison value vanishes, there
is an index $i<t$ with $z_i>0>z_{i+1}$. Equation (2) then implies

$$
0<3z_i<2^{1+d_1(i)}-2^{d_0(i)}.
$$

Put $h=1+d_1(i)-d_0(i)$. The strict positivity of the right
side forces $h\in\{1,2\}$. Dividing by $2^{d_0(i)}$ gives

$$
0<3R<2^h-1,\qquad R=x_i-2^h x_{t+i}.
$$

Thus $0<R<1$. Its numerator over the original full conductor is
$\rho_i-2^h\rho_{t+i}$, which is odd. On one integer cycle
$R$ would instead be an odd integer. This is the required
contradiction, with no passage to a proper factor of $\Delta$.

## Application, scope and controls

The two types left by L1061 each have either no interior carry or one
raised prefix of their common mechanical base. Their alternating
copy-end changes are precisely $+1,-1$. They satisfy this theorem,
so no integral two-type remainder survives. The proof here allows any
positive base and arbitrary binary prefix carries; it needs neither
the near-critical condition nor a bound on the normalized forcing width.

This is not arbitrary-word coverage. The displayed representation
requires totals $(K,A)=(2t,2a)$ and the stated binary prefix
comparison. In particular it cannot represent a word with coprime
totals. Allowing larger prefix heights changes the crossing bound:
if the relative scale is $2^h$ with $h\ge3$, the same argument
only gives $R<(2^h-1)/3$, which need not be below one.

The $3x-1$ cycles through 5 and 17 and the negative $3x+1$
cycles through $-1,-5,-17$ have negative conductor and fail the
positive-conductor premise. The $5x+1$ cycles through 13 and 17
fail the multiplier-three premise. Their primitive lengths are three,
so they also lack this two-copy representation. Repeating any of these
control words to make both totals even gives equal half exponent totals,
whereas the construction requires $a+1$ and $a-1$.
