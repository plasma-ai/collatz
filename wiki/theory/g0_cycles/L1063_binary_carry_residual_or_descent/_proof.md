---
name: theory/g0_cycles/L1063_binary_carry_residual_or_descent/_proof
desc: "Local second differences, binary-pattern classification, exact integer descent, and the mechanical-word unit argument."
tags: []
sources: []
created: 2026-10-24T18:00:00Z
updated: 2026-10-24T18:00:00Z
---

# theory/g0_cycles/L1063_binary_carry_residual_or_descent/_proof

***

Use the statement's notation. Each changed last letter is positive, and
the changes telescope, so $w$ has length $td$, total exponent $ad$,
and positive conductor $\Delta=X^d-Y^d$.

## A local residual with its full numerator

The base recurrence is $Xx'=Yx+r$. The decorated copy recurrence gives

$$
X2^{b_{j+1}}x_{j+1}=Y2^{b_j}x_j+r2^{b_j}.
$$

Set $y_j=2^{b_j}x_j$. Then

$$
y_{j+1}=uy_j+c(1+b_j),\qquad 0<u<1.
$$

For nonconstant $b$, the unique cyclic solution is a positive weighted
average of both forcing values $c$ and $2c$. Hence, strictly,

$$
\frac{c}{1-u}<y_j<\frac{2c}{1-u},\qquad
|y_{j+1}-y_j|<c.
$$

Indeed $y_j=c\sum_{h\ge0}u^h(1+b_{j-1-h})$; both binary values occur
in that periodic sum. The increment is negative if $b_j=0$ and positive
if $b_j=1$.

If $b_j=b_{j+1}=s$, subtracting two consecutive recurrence equations
eliminates the forcing:

$$
y_{j+2}-2y_{j+1}+y_j
  =(u-1)(y_{j+1}-y_j).
$$

If also $b_{j+2}=1-s$, the left side is exactly the stated $R$.
It has sign $(-1)^s$ and
$0<|R|<c(1-u)\le1$.

For every original odd-step rotation write $x_j=\rho_j/\Delta$.
Each $\rho_j$ is odd: the numerator's first summand is odd and all
later summands are even. The coefficients of $R$ sum to
$2^{1-s}-2^s$, which is odd. Therefore $N=\Delta R$ is odd and
$0<|N|<\Delta$. If the one orbit were integral, all $x_j$ would be
odd integers, and $R$ would instead be an odd integer. This consumes
integrality without passing to a smaller denominator or a family average.

## The only remaining patterns and the integer descent

A nonconstant cyclic binary sequence which has two adjacent equal
symbols has a maximal run of length at least two. The last two symbols
of that run and the next symbol give `001` or `110`. Thus absence of
the local test means that $b$ is constant or strictly alternating.

If $b$ is constant, $w=v^d$, and its cycle is the repeated base cycle.
If $b$ alternates, its least period is two. Orient it as $b_0=0,b_1=1$.
Uniqueness of the cyclic affine solution implies $y_{j+2}=y_j$, and

$$
y_1=uy_0+c,\qquad y_0=uy_1+2c.
$$

Adding gives

$$
x_0+2x_1=y_0+y_1=\frac{3c}{1-u}
 =\frac{3r}{X-Y}.
$$

Put $z=r/(X-Y)>0$. Its reduced denominator is coprime to 3, because
$X-Y$ is coprime to 6. If $x_0$ and $x_1$ are integers, the displayed
identity makes $3z$ integral, so $z$ itself is an integer. It is odd,
since its numerator and denominator before reduction are odd.

This produces an actual admissible integer cycle on $v$. To check the
point explicitly, rotation numerators obey

$$
2^{e_i}\rho_{i+1}=3\rho_i+(X-Y).
$$

Divisibility by $X-Y$ propagates through every rotation, since that
conductor is odd. Each quotient is an odd positive integer. Thus each
step has exactly the prescribed valuation $e_i$, and the cycle closes.
When $d>1$, its word length $t$ is strictly less than $td$.
The alternating descent uses divisibility by 3 as justified above; it
does not assume that an arbitrary rational sum of integers is integral.

## The mechanical base case

We prove directly that a positive integral mechanical base cycle is
the point 1. First suppose $\gcd(a,t)=1$ and $t\ge2$. Its rotation
beginning at index $i$ has numerator

$$
R(k_i)=\sum_{j=0}^{t-1}3^{t-1-j}2^{\lfloor(ja+k_i)/t\rfloor},
\qquad k_i=ia\bmod t.
$$

All intercepts $0,\ldots,t-1$ occur. For each $0\le k<t-1$,
exactly one $j\in\{1,\ldots,t-1\}$ has $ja+k\equiv t-1\pmod t$.
Consequently

$$
R(k+1)-R(k)=3^{t-1-j}2^{\lfloor(ja+k)/t\rfloor}.
$$

If the base were an integer cycle, $X-Y$ would divide both rotation
numerators and hence this $\{2,3\}$-unit. Since $X-Y$ is coprime to
6, it would equal 1. But $2^a-3^t=1$ forces $a=2,t=1$:
for $a\ge3$, reduction modulo 8 is impossible because $3^t$ is
1 or 3 modulo 8; the smaller $a$ give only $a=2,t=1$. This
contradicts $t\ge2$.

For $t=1$, the cycle value is $1/(2^a-3)$, which is a positive
integer only for $a=2$. If $g=\gcd(a,t)>1$, the mechanical word is
$g$ repetitions of the word with parameters $(a/g,t/g)$. Their affine
fixed point is the same. Integrality therefore reduces to the coprime
case. We have proved that the only integral mechanical base is
$a=2t$, with every letter 2 and odd cycle point 1.

Return to the decorated word. The local residual excludes every
nonconstant, nonalternating $b$. In the alternating case the preceding
descent forces $a=2t$ and $r=X-Y$. The exact two-period solution then
has

$$
x_1=\frac{X+2Y}{2(X+Y)}<1,
$$

so it cannot be a positive integer cycle. Constant $b$ gives exactly
the repeated base cycle, which is integral precisely when $a=2t$.
This proves both directions and explicitly excludes a nontrivial lift
from the descended point 1.

For the stated sufficient bound, set
$\lambda=a\log2-t\log3>0$. Mechanical prefixes satisfy
$E_i=\lfloor ia/t\rfloor$, so

$$
c=\frac13e^{-\lambda}
\sum_{i=0}^{t-1}\frac{2^{\lfloor ia/t\rfloor}}{3^i}<\frac t3.
$$

Each summand after multiplication by $e^{-\lambda}$ is strictly below
one. Since $u=e^{-\lambda}$, we obtain
$c(1-u)<t\lambda/3\le1$ when $\lambda\le3/t$.
In particular all upper convergents with
$0<\lambda<\log2/t$ satisfy the required bound. This uses no
effective lower bound for a linear form in logarithms.

## Exact scope and controls

The local formula is uniform in the number and positions of binary
decorations. Its premise is an explicit repetition of one base, with
changes only to copy-end letters and with $c(1-u)\le1$. An arbitrary
word is not known to admit this representation or this estimate.
For the base $(10,1,1,1,1,1,1,1,1,2)$ and decoration $(0,0,1)$,
the local residual exceeds 16; the size hypothesis cannot be discarded
from the particular residual bound. This does not produce an integer
cycle or refute a different certificate on that word.

The positive $3x-1$ cycles through 5 and 17 and the negative $3x+1$
cycles through $-1,-5,-17$ have negative conductor; they fail the
positive-contraction premise. The $5x+1$ cycles through 13 and 17
fail the multiplier-three premise. Their length-three words have total
exponent seven, so a copy-end decomposition has only one copy; neither
word is a mechanical base of that length and exponent. All these
integer controls retain the elementary obstruction that an integer
linear combination with odd coefficient sum is a nonzero odd integer.
