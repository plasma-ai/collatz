---
name: theory/g0_cycles/L10323_literal_window_cost/_refutation
desc: A compressed rational cycle passes every depth-38 literal window and has a uniform strict exposure bound at every homogeneous record.
tags: []
sources: []
created: 2026-10-29T13:50:00Z
updated: 2026-10-29T13:50:00Z
---

# theory/g0_cycles/L10323_literal_window_cost/_refutation

***

This is an author-recorded computational refutation of the statement,
not an integer counterexample to Collatz. All arithmetic decisions in
the certificate use integers or exact rational bounds. The large word
is specified by two short blocks and an integer mechanical sequence;
no statistical or asymptotic premise enters the verification.

## Compressed word

The asset `evidence/assets/blocks.json` specifies an ordinary prefix
$P$ of length 143 from $n=1410123943$ to $2375295040931484053$,
and a literal inverse suffix $Q$ of length 38 ending at $n$.
The checker verifies every intermediate positive odd integer and
every exact exponent. Define

$$
B_0=P\,1^{120}\,44\,Q,\qquad
B_1=P\,1^{120}\,45\,Q.
$$

Both blocks have length $L=302$; their exponent sums are 478 and 479.
Put $J=202675$, $h=133497$, and

$$
b_j=\left\lfloor\frac{(j+1)h}{J}\right\rfloor
     -\left\lfloor\frac{jh}{J}\right\rfloor,
\qquad W=B_{b_0}\cdots B_{b_{J-1}}.
$$

Thus $(K,E)=(61207850,97012147)$ and $\gcd(K,E)=1$.
For a block $B_b$, write its affine map as

$$
f_b(x)=a_bx+c_b,\qquad
a_b=\frac{3^{302}}{2^{478+b}},\qquad
c_b=\frac{N(B_b)}{2^{478+b}}.
$$

Let $F=f_{b_{J-1}}\circ\cdots\circ f_{b_0}$ and let $x_*$ be
its positive fixed point. The following are certified strict bounds:

$$
1678545164<x_*<1678545165,\qquad
125488401833<H<125488401834.
$$

Here $\rho=3^K/2^E$ lies between $99/100$ and one and
$H=K/[3(1-\rho)]$. In particular $2^{36}<H<2^{37}$, so the
statement's prescribed depth is exactly $t=38$.

The bounds on the block-boundary values $x_j$ include
$x_j\ge n$ and $x_j<3357078850$ for every $j$.

## Every window is paid

For a window $V$, its ordinary least source is

$$
r(V)=[(2^{F(V)}-N(V))3^{-t}]_{2^{F(V)+1}}.
$$

At position $i$ inside $B_b$, write the partial affine map as
$y_i=\alpha_i x+\beta_i$. The two blocks share their first 143
letters, more than $t$, and each block is longer than $t$.
Consequently a window starting anywhere inside a block is determined
by that block alone, including windows crossing into the next block.
Set

$$
R_b=\max_{0\le i<L}
       \frac{r(V_{b,i})-\beta_i}{\alpha_i}.
$$

This is an exact reduction: all windows starting in this block pass
if and only if its actual starting value satisfies $x\ge R_b$.
The 604 source comparisons are computed directly from their words.
They give the particularly simple identities

$$
R_b=\max\left(n,\frac{n-c_b}{a_b}\right).
$$

The maxima occur at phase 0 in $B_0$ and phase 264 in $B_1$.
Thus the two actual dip endpoints being at least $n$ pays every
window in a block. The checker also propagates the fixed source
through every one of the $J$ blocks and checks $x_j\ge R_{b_j}$
directly. The least certified margin exceeds 268421221.

All cycle values are strictly above one. The prefix is the image of
an input at least $n$, so it lies above its checked ordinary integer
path. The next 120 steps increase the value. In the suffix, backward
monotonicity from the next dip, again at least $n$, bounds every
value below by the checked integer suffix path. This also handles
the value immediately after the large drop.

## Every record is steep

At any homogeneous record $r$, the partial gains satisfy
$u_i>\rho$ for every proper prefix, including $u_0=1$.
The fixed-point formula gives

$$
y_r=\frac{\rho}{3(1-\rho)}\sum_{i=0}^{K-1}\frac1{u_i}<H.
$$

For any forward path of fewer than $K$ steps from $r$ to a vertex
$v$, the unit equations give

$$
u_{r\to v}
=\frac{y_v}{y_r}\left(\prod_{i\in[r,v)}
             \left(1+\frac1{3y_i}\right)\right)^{-1}
\ge\rho\frac{y_v}{y_r}>\rho\frac{y_v}{H}.
$$

The product over a complete period is $1/\rho$, and every factor
is positive and greater than one, justifying the inequality.
In each block choose the point 82 steps into the artificial ascent.
It starts a 38-letter all-one window and has

$$
y_v\ge Y=(2375295040931484053+1)(3/2)^{82}-1.
$$

Its window modulus is $2^{39}$. Since there are at least two blocks,
for any record at least one of these selected points is outside the
excluded closing row. Its L2626 exposure is strictly greater than

$$
\frac{3\rho Y(H-1)}{H\,2^{39}3^{38}}>2639>1.
$$

The last comparison is certified using the lower bounds for $\rho$
and $H$. Therefore every homogeneous record is steep.

## Simplicity, integrality and certificate arithmetic

Any positive exponent word with $2^E>3^K$ has the rational fixed
point $N(W)/(2^E-3^K)$. Its denominator is odd, and each rotated
numerator is odd, so every row has the prescribed exact 2-adic
valuation. Equal values at two phases would therefore force a shorter
period of the exponent word. That period divides $K$, and its
repetition count divides both $K$ and $E$. Since $\gcd(K,E)=1$,
the cycle is simple. The interval for $x_*$ proves nonintegrality.

The checker uses a grid of size $2^{-160}$. Positive multiplication
and division are rounded outwards using integer floors and ceilings.
Normalized binary exponentiation encloses $\rho$ without expanding
$3^K$. Starting at the integer test value $x=1600000000$, the block
recurrence gives an interval for $F(x)$. Since

$$
x_*=x+\frac{F(x)-x}{1-\rho},
$$

the four endpoint quotients enclose the fixed point. A second pass
propagates this interval through all $J$ blocks and checks each
threshold. No rounding decision uses a floating-point number.
The source thresholds and exposure inequality use exact fractions.
The displayed decimals in terminal output are diagnostic only.

The construction uses literal multiplier three and offset one, but
does not give an exclusion on any native integer control. The checker
retains the seven native controls with their own source formulas.
The 3x-1 controls have negative forcing and $\rho>1$; multiplier five
changes both the affine numerator and gain. Clearing this witness's
odd denominator gives an integer offset-$q$ cycle with $q>1$, not an
ordinary unit cycle. Thus simultaneous window inequalities distinguish
neither this rational source from its clearing nor integer periodicity
from the rational case in the direction L10323 asserted.

The stronger
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/compatibility|injective source assignment condition]] rejects this witness:
all $J$ distinct dip vertices have the same sole admissible outgoing
integer representative $n$ below their respective actual values.
This leaves a concrete repair to test, not a whole-method obstruction
or a proof of either integer gap F or S.
