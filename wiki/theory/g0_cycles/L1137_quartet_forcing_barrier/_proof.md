---
name: theory/g0_cycles/L1137_quartet_forcing_barrier/_proof
desc: >-
  Valuation bounds for four exact affine boundary terms and a necessary
  resonance condition for a more general small-norm repair.
tags: []
sources: []
created: 2026-10-24T21:38:00Z
updated: 2026-10-24T21:38:00Z
---

# theory/g0_cycles/L1137_quartet_forcing_barrier/_proof

***

Write $v_p$ for the additive valuation, so $|z|_p=p^{-v_p(z)}$.
Every nonzero element $B$ of $\mathbb Z[1/6]$ has
$H(B)=|B||B|_2|B|_3$ a positive integer: clearing its smooth
denominator and removing all factors two and three leaves an integer.

## The forcing cannot vanish

Put $s=\sum_{j=1}^v2^{-f_j}$. Then $B=u/3-s$ and
$-2\le B\le4/3$. If $B=0$, dyadicity of $s$ forces $3\mid u$.
When $u=0$, positivity of every backward contribution forces $v=0$,
contrary to the nonempty move. When $u=3$, at most one backward
term is allowed, and it is at most $1/2$, whereas $s=1$ is required.
These are all possibilities for $0\le u\le4$. Thus $B\ne0$,
and $R+B\ge R-2>0$.

This count is specific to four summands. With five summands, three
forward moves and two backward moves of exponent one give $B=0$.
Such a homogeneous move preserves the norm and supplies no descent.

## Both old valuations are destroyed

If $s$ has reduced denominator $2^h$ with $h>0$, its numerator $t$
is odd and

$$
B=\frac{u2^h-3t}{3\,2^h}
$$

has $v_2(B)=-h$. If $s$ is integral, then
$0\le s\le\lfloor(4-u)/2\rfloor$.
The possible nonzero numerators $u-3s$ have absolute values in
$\{1,2,3,4,6\}$, hence $v_2(B)\le2<a$.

For $u=1,2,4$, reduction modulo three gives $v_3(B)=-1$.
For $u=0$, the numerator of $s$ over denominator $2^E$ is a
positive integer at most $2^{E+1}<3^b$, so $v_3(B)<b$.
For $u=3$, either $B=1$, or
$B=(2^f-1)/2^f$ with $f\le E$; again $v_3(B)<b$.
The hypothesis implies $b>0$, so this also covers the $B=1$ case.

The unequal-valuation equality at both primes therefore gives

$$
H(R+B)=H(B)\frac{R+B}{|B|}
\ge \frac R2-1.                                      \tag{1}
$$

For negative $B$ this uses $|B|\le2$; for positive $B$ the ratio
is still larger than the displayed lower bound. Let $M=2^a3^b$.
Then $M>4$, and

$$
\frac R2-1\ge\frac R4>\frac RM=H(R).
$$

Also $R\ne4$, since $v_2(4)=2<a$. Thus $R>4$ and (1) is
strictly greater than one. This proves every clause of the statement.

## Necessary resonance for longer moves

Let $R>0$ and $B\ne0$ be rational numbers satisfying $H(B)\ge1$
and $|B|\le R/2$. If

$$
v_2(B)\ne v_2(R),\qquad v_3(B)\ne v_3(R),
$$

then $H(R+B)\ge1$. Indeed at each prime the valuation of $R+B$
is the smaller one, so its local absolute value is at least that of
$B$. Consequently

$$
H(R+B)\ge H(B)\frac{R-|B|}{|B|}\ge1.                  \tag{2}
$$

Thus a useful small-norm repair must match at least one original
valuation or have $|B|>R/2$. Matching alone is not sufficient.

Iterating the literal recurrence through a forward segment gives
$2^E x_{i+h}=3^h x_i+C_{i,h}$ with integer $C_{i,h}$.
The normalized term is $x_i+C_{i,h}/3^h$; a backward segment
gives $x_i-C_{i-h,h}/2^E$. Four normalized terms still sum to
$R+B$ with $B\in\mathbb Z[1/6]$, but the one-step bounds on its
size and valuations need not hold. Equation (2) applies whenever its
stated hypotheses do. It also applies to an unweighted exchange
$B=x_j-x_i$ when weighted-pair failure supplies $H(B)\ge1$.

## Integrality and controls

All transformations retain their literal forcing. On one integer orbit
their normalized terms lie in $\mathbb Z[1/6]$, so a nonzero norm
below one would contradict integrality. The theorem supplies an
obstruction to a local repair, not such a certificate. It makes no
assertion that would remove the known positive $3x-1$ cycles, negative
$3x+1$ cycles, or positive $5x+1$ cycles. For the last family the
corresponding integer-orbit norm uses primes two and five. The exact
finite controls are retained with the linked quartet examples.
