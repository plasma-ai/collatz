---
name: theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density
desc: |
  Each ternary digit of a normalized jump of the real
  offset density tests for a binary word of a given
  count. Appending q ordinary odd returns multiplies
  the dyadic displacement numerator by 3^q and adds
  their duration to the denominator exponent.
  Equality of two sums of jumps for every positive
  odd numerator is equivalent to every positive
  integer reaching one.
tags: []
sources: []
id: L13867
statement: |
  For independent gaps with Pr(g_i=a)=2^(-a), a>=1,
  let H_i=sum_(j=1)^i g_j and f be the left-continuous
  density of sum_(i>=1) 3^(i-1)2^(-H_i), zero on t<=0.
  Set C=integral_(1/2)^1 f(t) dt/t divided by ln 2.
  For positive odd x and dyadic z let J_x(z) be the
  limit as e decreases to zero of the integral from e
  to 2e of (f(x+z+t)-f(x+z)) dt/t divided by C ln 2.
  Then 0<C<infinity, the limits exist and J=sum_x J_x
  is the same normalized jump of sum_x f(x+z).
  Both sums run over all positive odd x.
  For integral z, J_x(z)=[x+z=0]. For z=A/2^d with A
  any odd integer and d>=1, J_x(z) is the sum of 3^(-k)
  over length d binary words with k ones at positions
  0<=i_1<...<i_k<d and P=sum_(j=1)^k 3^(k-j)2^i_j
  equal to 2^d x+A. At most one pair (word,x) occurs
  per k, so the contributions at k=1,...,d give
  the digits in the terminating ternary expansion.
  On rationals of odd denominator let T halve even y
  and send odd y to (3y+1)/2. At odd y with 3y+1
  nonzero put g(y)=v_2(3y+1), Sy=(3y+1)2^(-g(y)).
  Here v_2 is the exponent of two in the numerator
  when the denominator is odd.
  Let G_q(y) be the sum of the gaps g over q returns
  S, with G_0=0. For positive odd N let L_N consist
  of the integers l>=1 for which l returns
  from -N/3^l exist and end at a positive odd integer
  x_l, in b_l shortcut steps. Equivalently P=2^b x+N
  for a length b word of count l and positive odd x,
  with unique (b,x)=(b_l,x_l). For integers q>=0, d>=1
  and positive odd m, 3^q J_m(3^q N/2^d) equals
  sum_(l in L_N) 3^(-l)[S^q x_l=m][b_l+G_q(x_l)=d]
  and equals sum_(x positive odd, S^q x=m, G_q(x)<d)
  J_x(N/2^(d-G_q(x))). Thus 3^q sum_(d>=1) J(3^q N/2^d)
  equals V(N)=sum_(l in L_N) 3^(-l) in (0,1/6], while
  3^q sum_(d>=1) J_1(3^q N/2^d) is the label sum
  restricted to S^q x_l=1. It converges monotonically
  as q tends to infinity to W(N), the same label sum
  restricted to x_l ever reaching one.
  Every positive odd integer occurs as x_l for
  some positive odd N and some l in L_N.
  All positive integers reach one iff W(N)=V(N) for
  every positive odd N. [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13786]
created: 2026-12-14T12:48:44Z
updated: 2026-12-14T12:48:44Z
---

# theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_proof|_proof]]: Iterate the binary density equation to the exact
dyadic denominator. Only arguments equal to zero
contribute. The parity word at a negative rational
then determines the positive integer from which
to read the last returns.

***

**At a positive dyadic displacement, the position
of a nonzero ternary digit of the jump gives the
odd count. The reduced denominator gives the duration.**

## Statement

Take independent gaps with $\Pr(g_i=a)=2^{-a}$ for
positive integers $a$ and set $H_i=\sum_{j=1}^i g_j$.
Let $f$ be the left-continuous density of
$$
                 Y=\sum_{i\ge1}3^{i-1}2^{-H_i},
$$
extended by zero on the nonpositive line. Write
$\mathcal O$ for the positive odd integers. Put
$$
 C=\frac1{\ln 2}\int_{1/2}^1 f(t)\frac{dt}{t},
 \qquad F(z)=\sum_{x\in\mathcal O} f(x+z).
$$
Then $0<C<\infty$. For $x\in\mathcal O$ and every
dyadic $z$ the following normalized right jumps exist.
$$
 \begin{aligned}
 J_x(z)&=\lim_{\epsilon\downarrow0}\frac1{C\ln 2}
    \int_\epsilon^{2\epsilon}
       (f(x+z+t)-f(x+z))\frac{dt}{t},\\
 J(z)&=\sum_{x\in\mathcal O}J_x(z)\\
     &=\lim_{\epsilon\downarrow0}\frac1{C\ln 2}
    \int_\epsilon^{2\epsilon}(F(z+t)-F(z))\frac{dt}{t}.
 \end{aligned}                                                \tag{1}
$$
For integral $z$ we have $J_x(z)=[x+z=0]$, with
brackets denoting indicators.

**Words.** For a binary word $w$ of length $d$ with
$k=k(w)$ ones in positions $0\le i_1<\cdots<i_k<d$
in forward order, put
$$
                P(w)=\sum_{j=1}^k 3^{k-j}2^{i_j}.
$$
For any odd integer $A$ of either sign and $d\ge1$,
$$
 J_x(A/2^d)=\sum_{|w|=d}3^{-k(w)}
                        [P(w)=2^d x+A].                       \tag{2}
$$
Only $1\le k\le d$ can contribute. For each such
$k$ at most one pair $(w,x)$ contributes to
$J(A/2^d)$. In the terminating ternary expansion
its $k$th digit after the point is one exactly
when this pair exists, and zero otherwise.

**Labels.** On rationals with odd denominator use
parity modulo two. The shortcut $T$ sends even $y$
to $y/2$ and odd $y$ to $(3y+1)/2$. At odd $y$ with
$3y+1\ne0$ write
$$
 g(y)=v_2(3y+1),\qquad Sy=(3y+1)2^{-g(y)},\qquad
 G_q(y)=\sum_{i=0}^{q-1}g(S^iy).
$$
Here $v_2$ counts factors of two in the numerator.
One odd return $S$ takes $g(y)$ shortcuts. A return
is undefined if $3y+1=0$. Use $G_q$ when all $q$
returns exist, with $G_0=0$ and $S^0y=y$.

Fix $N\in\mathcal O$. Include the label $\ell\ge1$
in $\mathcal L_N$ if $\ell$ odd returns from
$-N/3^\ell$ exist and end in $\mathcal O$. Write
$x_\ell$ for that endpoint and $b_\ell$ for their
total duration. Equivalently there is a word $u$
with
$$
 |u|=b,\quad k(u)=\ell,\quad P(u)=2^b x+N,
                      \qquad x\in\mathcal O.                   \tag{3}
$$
The word is unique and $(b,x)=(b_\ell,x_\ell)$.

**Durations.** For integers $q\ge0$, $d\ge1$ and
$m\in\mathcal O$,
$$
 \begin{aligned}
 3^q J_m(3^q N/2^d)
  &=\sum_{\ell\in\mathcal L_N}3^{-\ell}
    [S^q x_\ell=m][b_\ell+G_q(x_\ell)=d]\\
  &=\sum_{\substack{x\in\mathcal O,\ S^q x=m\\G_q(x)<d}}
                       J_x(N/2^{d-G_q(x)}).
 \end{aligned}                                                \tag{4}
$$
The words in (2) at $A=3^qN$ are exactly those
obtained by appending the $q$ returns from $x_\ell$
to (3) with the indicated endpoint and duration.
In particular the first $q$ ternary digits of
$J(3^qN/2^d)$ vanish.

**Comparison at one.** For every $q\ge0$,
$$
 \begin{aligned}
 V(N)&:=\sum_{d\ge1}J(N/2^d)
       =3^q\sum_{d\ge1}J(3^qN/2^d)
       =\sum_{\ell\in\mathcal L_N}3^{-\ell}\in(0,1/6],\\
 W_q(N)&:=3^q\sum_{d\ge1}J_1(3^qN/2^d)
       =\sum_{\ell\in\mathcal L_N}3^{-\ell}[S^q x_\ell=1].
 \end{aligned}                                                \tag{5}
$$
The sequence $W_q(N)$ is nondecreasing with limit
$$
 W(N):=\sup_{q\ge0}W_q(N)
      =\sum_{\ell\in\mathcal L_N}3^{-\ell}
                       [x_\ell\text{ reaches one}].
$$
Every $x\in\mathcal O$ occurs as $x_\ell$ for some
$N,\ell$. Thus every positive integer reaches one
if and only if $W(N)=V(N)$ for all $N\in\mathcal O$.

## What it says

Given $x\in\mathcal O$, choose an integer $b\ge1$ so that
$N=3^b-2^b(x+1)>0$. The word of $b$ ones gives
$x_b=x$, $b_b=b$. For every $q\ge0$ the digit at
position $q+b$ of $J(3^qN/2^d)$ is one at exactly
one $d$, namely $b+G_q(x)$. At the same position
and $d$ the digit of $J_1$ records whether $S^qx=1$.

## What it does not give

The proof gives $W(N)\le V(N)$. It does not show
equality for every $N$. A zero digit at one for a
given $q$ can occur before a later visit.

## Comparison

[[theory/models_computation/tao_power_rate/L13865_a_floor_test_on_two_values_of_one_series/_index|L13865]]
uses the density on intervals to the right of odd
integers and a congruence on the same random series.
Here the jumps of the real density alone give the
exact duration at each label.

## Standing

Proved, tier 0, recorded by Plasma AI. A working
text on the real density gave the jump formula and
the comparison at one. A separate reader (Astra),
distinct from its writer and the author of this
card, derived the formula with the endpoint retained.
The proof here derives (1)–(5) and the equivalence.
A separate reader (Sol) checked the draft proof,
including the duration and both cuts in (4),
and supplied the upper bound in (5).
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
gives the density, its transfer equation, uniform
approximation by iterates, positivity and the
quadratic tail. The approximation gives continuity
at the nonzero arguments used in (2).

## How to verify

Check the logarithmic average at zero under every
positive rescaling. Decode the word with its count
fixed. Check parity through the last halving and
the sign of the integer after removing $q$ returns.
Sum over all durations before taking the limit at one.

## Roadmap

- [x] Recover the words, labels, endpoints and durations.
- [x] Give a convergence criterion using jumps at one.
- [ ] Independent adversarial verification for tier 1.
- [ ] Determine whether $W(N)=V(N)$ for every positive odd $N$.
