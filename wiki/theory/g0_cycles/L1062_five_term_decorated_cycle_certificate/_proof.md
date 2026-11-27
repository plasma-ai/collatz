---
name: theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/_proof
desc: "Derivation of the separated grid, the five-term cancellation, and the near-critical size estimate."
tags: []
sources: []
created: 2026-10-24T17:50:00Z
updated: 2026-10-24T17:50:00Z
---

# theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/_proof

***

Use the notation of the statement. The last letter of each decorated copy
is positive because its change is at least $-1$. The changes telescope,
so the full word has length $td$, exponent sum $ad$, and conductor
$\Delta=X^d-Y^d>0$.

## The separated grid

The base affine recurrence is $Xx'=Yx+r$. If $x_j$ denotes the
start of decorated copy $j$, its modified recurrence is

$$
X2^{b_{j+1}}x_{j+1}=Y2^{b_j}x_j+r2^{b_j}.
$$

Set $y_j=2^{b_j}x_j$, $u=Y/X$, and $c=r/X$. As $b_j$ is binary,

$$
y_{j+1}=uy_j+c(1+b_j).
$$

There is a unique periodic solution since $0<u<1$. Separating the constant
forcing and the two periodic pulse trains gives, at the even positions,

$$
y_{2s}=C+F_i+G_h,\qquad i=s\bmod p,\quad h=s\bmod q,
\qquad C=\frac{c}{1-u},
$$

where

$$
F_i=\frac{c}{1-u^{2p}}
\begin{cases}u^{2p-1},&i=0,\\u^{2i-1},&1\le i<p,
\end{cases}
\qquad
G_h=\frac{c}{1-u^{2q}}
\begin{cases}u^{2q-2},&h=0,\\u^{2h-2},&1\le h<q.
\end{cases}
$$

For example the last even pulse before position $2s$ contributes
$cu^{2i-1}$ for $i>0$, and $cu^{2p-1}$ for $i=0$; its preceding
pulses form a geometric series of ratio $u^{2p}$. The odd pulses give
the second formula in the same way. This proves the displayed grid by
convergent geometric series, or equivalently by substitution into the
unique cyclic recurrence.

As $p$ and $q=p+1$ are coprime, every pair $(i,h)$ occurs exactly once
among the $pq$ even positions. At those positions $b_{2s}=1$ precisely
when $i=0$. Therefore the original, unscaled cycle values are

$$
z_{0,h}=\frac{C+F_0+G_h}{2},\qquad
z_{i,h}=C+F_i+G_h\quad(1\le i<p).
$$

## Five distinct original coordinates

The pairs $(0,1),(0,3),(p-1,2),(p-2,2),(p-3,2)$ are distinct and valid
for $p\ge4$. In their signed sum $R$, the constant $C$ cancels. The
$F$ and $G$ parts are respectively

$$
F_0-F_{p-1}-F_{p-2}+F_{p-3}
 =\frac{cu^{2p-7}(1-u^2)(1-u^4)}{1-u^{2p}},
$$

and

$$
\frac{G_1+G_3}{2}-G_2
 =\frac{c(1-u^2)^2}{2(1-u^{2q})}.
$$

Both are strictly positive. Write
$S_p=1+u^2+\cdots+u^{2p-2}$. Since $p\ge4$,
$u^{2p-7}<1$ and $S_p>1+u^2$. The first term is

$$
\frac{cu^{2p-7}(1-u^4)}{S_p}<c(1-u^2).
$$

The second is $c(1-u^2)/(2S_q)<c(1-u^2)/2$. Consequently

$$
0<R<\frac32c(1-u^2).
$$

Every original rotation value is $\rho_j/\Delta$, with $\rho_j$ odd:
the first term of its numerator is odd and all others are even. The
five-term numerator $\Delta R$ is therefore odd. If the size hypothesis
holds, $0<\Delta R<\Delta$. On a positive integer cycle all rotations
are odd integers, so $R$ would instead be an odd integer. This is the
contradiction, using the full conductor of the one word.

## Mechanical bases

For $e_i=\lfloor(i+1)a/t\rfloor-\lfloor ia/t\rfloor$ and
$3/2<a/t<2$, the letters are 1 or 2 and the last is 2. Put
$\lambda=a\log2-t\log3>0$. The prefix sums are
$\lfloor ia/t\rfloor\le ia/t$, whence

$$
c=\frac rX
 =\frac13e^{-\lambda}
   \sum_{i=0}^{t-1}\frac{2^{\lfloor ia/t\rfloor}}{3^i}
 <\frac t3.
$$

Indeed every summand after multiplication by $e^{-\lambda}$ is at
most $e^{-\lambda(1-i/t)}<1$. As $u=e^{-\lambda}$,

$$
\frac32c(1-u^2)<3c\lambda<t\lambda<1
$$

when $\lambda<1/t$. Every sufficiently large upper continued-fraction
convergent $a/t$ to $\log_2 3$ has
$0<a/t-\log_2 3<1/t^2$, so
$0<\lambda<\log2/t<1/t$. Thus the estimate covers the near-critical
decoration for every $p\ge4$, including $p=\lfloor t^{1/3}\rfloor$
once that integer is at least four. No effective irrationality measure
is used in this argument.

## Scope and controls

The proof uses the exact two-period decoration. It does not establish
that arbitrary words contain such a grid. The size bound is also a
hypothesis: a large value of $c$ can make this particular residual
exceed one, as the evidence's explicit base demonstrates.

The positive $3x-1$ cycles through 5 and 17 and the negative $3x+1$
cycles have negative conductor in the multiplier-three convention;
they violate $X>Y$ when used as base cycle words. The $5x+1$ cycles
through 13 and 17 violate the multiplier-three premise. Every odd-support
sum of their integer odd coordinates remains an odd integer, as required.
