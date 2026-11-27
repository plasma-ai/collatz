---
name: theory/g0_cycles/L1061_bounded_forcing_carry_residual/_proof
desc: "Contraction bounds with changing affine forcing, literal one-carry realizations, and the unexcluded alternating period-two case."
tags: []
sources: []
created: 2026-10-24T18:42:40Z
updated: 2026-10-24T18:42:40Z
---

# theory/g0_cycles/L1061_bounded_forcing_carry_residual/_proof

***

## Cyclic forcing estimate

If a cyclic sequence satisfies $z_{j+1}=uz_j+f_j$, with
$0<u<1$ and $L\le f_j\le H$, its unique cyclic solution
is a positive weighted average of the forcing values, with total weight
$1/(1-u)$. Thus

$$
\frac L{1-u}\le z_j\le\frac H{1-u},\qquad
|z_{j+1}-z_j|\le H-L. \tag{1}
$$

The second inequality also follows directly from
$z_{j+1}-z_j=f_j-(1-u)z_j$ and the first.

For $f_j=c(1+b_j)+\epsilon_j$, the forcing range is contained
in $[c,2c+\eta]$. Hence $|y_{j+1}-y_j|\le c+\eta$.
At $b_j=b_{j+1}=s$, subtract two recurrences:

$$
R=y_{j+2}-2y_{j+1}+y_j
 =(u-1)(y_{j+1}-y_j)+\epsilon_{j+1}-\epsilon_j.
$$

It follows that $|R|\le(1-u)(c+\eta)+\eta$.
If also $b_{j+2}=1-s$ and $y_i=2^{b_i}x_i$, the raw-coordinate
coefficients of $R$ are $(1,-2,2)$ for 001 and $(2,-4,1)$
for 110. Their sums are odd. For an actual admissible word the rotation
numerators $\rho_i$ over its full conductor $\Delta$ are odd,
so $\Delta R$ is an odd integer. In particular $R\ne0$.
If its bound is below one, integer closure is impossible: on one integer
orbit the same expression would be an odd integer.

## Literal mechanical copies with an interior carry

Let $v_i=\lfloor(i+1)a/t\rfloor-\lfloor ia/t\rfloor$,
$X=2^a$, $Y=3^t$, $u=Y/X=e^{-\lambda}<1$, and
$c=\rho(v)/X$. All base exponents are positive because
$a/t>\log_2 3>1$. The prefix values $E_p=\lfloor pa/t\rfloor$
give

$$
c=\frac13\sum_{p=0}^{t-1}
 3^{t-p}2^{E_p-a}<\frac t3.
$$

Indeed each summand after the factor $1/3$ is at most
$e^{-(1-p/t)\lambda}<1$.

A positive interior prefix carry at $1\le p<t$ raises $v_{p-1}$
by one and lowers $v_p$ by one. Only $E_p$ changes, so the
increment of the normalized numerator is

$$
d_p=\frac{3^{t-1-p}2^{E_p}}{X}
 \le\frac13e^{-(1-p/t)\lambda}<\frac13. \tag{2}
$$

Let copy $j$ use either the unmodified base or one such carry, with
increment $d_j\in[0,1/3)$. Apply the additional change
$b_{j+1}-b_j$ to its final exponent. Assume every resulting letter
is positive; this is a literal admissibility condition, including when
the interior carry already lowered that final exponent. Each copy
still has $t$ letters, and the cyclic changes telescope, so the full
totals are $K=td$, $A=ad$, where $d$ is the number of copies.

Writing $x_j$ for its starting value and $y_j=2^{b_j}x_j$,
the exact affine map of copy $j$ gives

$$
y_{j+1}=uy_j+2^{b_j}(c+d_j)
 =uy_j+c(1+b_j)+\epsilon_j,\qquad
\epsilon_j=2^{b_j}d_j\in[0,2/3).
$$

Use the safe bound $\eta=2/3$. If $t\ge5$ and
$\lambda\le7/(10t)$, then $1-u<\lambda$ and

$$
(1-u)(c+2/3)+2/3
 <\frac7{10t}\left(\frac t3+\frac23\right)+\frac23
 =\frac9{10}+\frac7{15t}\le\frac{149}{150}<1.
$$

Every available 001/110 pattern therefore gives the claimed odd
full-conductor residual, regardless of the carry positions or copy count.
No approximation to the integer word or factor of its conductor is used.

## Constant and alternating decorations

A cyclic binary sequence with no 001 or 110 is constant or alternating:
if a run of repeated bits ends, its final two equal bits and the next bit
give one of those patterns; otherwise all runs have length one.

For constant $b$, the final-exponent changes vanish and the raw boundary
values satisfy $x_{j+1}=ux_j+c+d_j$. The actual forcing width is
less than $1/3$. Equation (1) gives
$|x_{j+1}-x_j|<1/3$. Under integer closure, every $x_j$ is an
integer, so these differences vanish and all $d_j$ are equal.

For alternation, take two steps on each parity. The even subsequence has
forcing $u(c+d_j)+2(c+d_{j+1})$, whose width is less than
$(u+2)/3<1$; the odd subsequence has forcing
$2u(c+d_j)+(c+d_{j+1})$, with width less than $(2u+1)/3<1$.
The contraction factor is $u^2$. Under integer closure each scaled
boundary value $y_j$ is an integer, so (1) forces $y_{j+2}=y_j$.
The one-step recurrence then forces $d_j$ to be constant on each parity.

Distinct positive carry positions have distinct numerator increments:
the numerators $3^{t-1-p}2^{E_p}$ in (2) have different 3-adic
valuations. The zero increment is distinct as well. Thus constant
decoration forces a single repeated copy type, and alternation forces
a repeated pair of types. The resulting shorter word, when there are
more than one or two copies respectively, is still admissible and has
the actual integer boundary values and all intervening steps. No strict
decrease is asserted when only one or two copies were present.

This proves period reduction, not exclusion of the two-type word.
Its two types may have different interior carry positions or one may be
unmodified. That remaining case must not be treated as L1063's common-base
alternation.

## Controls and exact instances

The examples use mechanical bases $(t,a)=(5,8)$ and $(41,65)$,
40 copies and the two-period decoration with periods 4 and 5, with
$b_0$ changed from 1 to 0. In every copy whose index is nonzero
modulo 3, raise one admissible interior prefix, cycling through the
available positions. All eight 001/110 selections obey the exact bound;
the loose bounds with $\eta=2/3$ are below $764/1000$ and
$787/1000$, respectively. The driver checks the literal word, its full
conductor, and every recurrence, without using floating point.

The abstract contraction estimate is valid for other affine maps too;
it is not by itself a Collatz exclusion. Its integer application requires
odd coefficients, the literal word, and a strict size bound. The sign
controls for $3x-1$ through 5 and 17 and $3x+1$ through
$-1,-5,-17$ have negative conductor, whereas this construction has
$\Delta=X^d-Y^d>0$. The $5x+1$ controls through 13 and 17
do not have the multiplier-three numerator or the estimate (2).
On all those actual odd integer cycles the displayed raw-coordinate
linear forms are odd integers of absolute value at least one.
