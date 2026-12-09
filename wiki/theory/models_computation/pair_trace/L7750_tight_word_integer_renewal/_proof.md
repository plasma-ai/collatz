---
name: theory/models_computation/pair_trace/L7750_tight_word_integer_renewal/_proof
desc: "Future prefix minima factor positive words and preserve every ordinary-integer congruence in the renewal."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L7750_tight_word_integer_renewal/_proof

***

This is an author-recorded proof. An odd letter means the affine map
$(3x+1)/2$, and an even letter means $x/2$. For a word $w$ of length $L$,
write $F_w(x)=(P_wx+B_w)/Q_w$, where $Q_w=2^L$ and
$P_w=3^{o(w)}$. Coefficients multiply under concatenation. Distinct prefix
coefficients of the same word are unequal, since a nontrivial power of two
cannot equal a power of three.

## Factorization

Let every nonempty prefix coefficient of $w$ exceed one. Its unique smallest
nonempty prefix coefficient occurs at some length $L_1$. The first letter
must be odd, so this minimum is at most $3/2$. The prefix ending at $L_1$ is
tight. Every nonempty prefix coefficient of the remaining suffix is greater
than one. Repeating gives a factorization.

Conversely, in a concatenation of tight words the end of the first block is
the smallest nonempty prefix coefficient of the entire word: the interiors
of that block exceed its endpoint, and every coefficient in the remaining
suffix is that endpoint multiplied by a number greater than one. This
determines the first block uniquely; recursion determines all blocks.

Let $A_H$ count positive words of length $H$, including $A_0=1$, and let
$T_L$ count tight words. Coefficientwise,

$$
A(z)=1+T(z)A(z),\qquad A(z)=\frac1{1-T(z)}.
$$

For a fair word, survival through $H$ implies $\lambda_H^{1/2}\ge1$.
Independence of the fair letters, used only for this reference calculation,
gives

$$
2^{-H}A_H\le \rho^H,\qquad
\rho=\frac{1+\sqrt3}{2\sqrt2}<1.
$$

Thus $Z=A(1/2)<\infty$ and $T(1/2)=1-Z^{-1}<1$. This fair contraction
does not evaluate the selector at a fixed integer.

## Actual source

A tight prefix of an actual orbit is precisely a time in $J(m)$. Once a
coefficient dip has occurred, no later coefficient greater than one can
be smaller than every preceding nonempty coefficient, so killing is
already included in $J(m)$.

For $H>0$, a surviving actual prefix has exactly one factorization. Its
first tight block ends at $u\in J(m)$; the rest is the actual surviving
prefix of $T^u(m)$ of length $H-u$. Conversely, any summand equal to one in
the claimed renewal concatenates two positive words and therefore gives
the surviving prefix of $m$. Uniqueness makes exactly one such summand
nonzero. If the prefix has died there is no such summand. The empty word
supplies $1_{H=0}$.

Summing over all $H\ge0$ is legitimate for nonnegative series. Since
$\sum_Ha_m(H)=\sigma(m)$, it gives the claimed lifetime identity, including
infinite values.

## Congruence and character form

The ordinary integer $m$ realizes the word $w$ if and only if
$P_wm+B_w\equiv0\pmod {Q_w}$. For completeness, this follows inductively
from the parity bijection. For a prefix of length $u$, its realized inputs
form one residue $r$ modulo $2^u$. Replacing $r$ by $r+2^u$ changes its
integer endpoint by the odd number $P$, so exactly one of these two lifts
has either desired next parity. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The affine numerator congruence identifies
that unique lift because $P_w$ is odd.

For $r_w=-P_w^{-1}B_w\bmod Q_w$, define

$$
(K_zf)(m)=\sum_{w\ {\rm tight}}z^{|w|}
  1_{m\equiv r_w\ ({\rm mod}\ Q_w)}f(F_w(m)).
$$

Only matching words evaluate $f$, and then their endpoints are ordinary
positive integers. With $F_m(z)=\sum_{H\ge0}a_m(H)z^H$, the recurrence is
$F=1+K_zF$, coefficientwise or as an identity of nonnegative series.
Its exact selector is

$$
1_{m\equiv r_w\ ({\rm mod}\ Q_w)}
=\frac1{Q_w}\sum_{j=0}^{Q_w-1}
  \exp\!\left(\frac{2\pi i j(m-r_w)}{Q_w}\right).
$$

No character may be removed on the ground that the source is fixed.

## Scope and controls

At $m=27$ the first tight factor of the surviving word has length one for
horizons one and two, but length three for horizon three. Its future
dependence prevents treating the factorization as an actual-source
stopping trial.

The same word factorization holds for the $3x-1$ map, since its coefficients
are unchanged. The orbit $5,7,10,5$ gives a matching tight block of length
three and coefficient $9/8$, hence a self-loop in $K_1$. A finite
nonnegative function satisfying $V\ge1+K_1V$ cannot exist on that loop.
This identifies the missing arithmetic finiteness, despite the same fair
reference contraction.
