---
name: theory/g0_cycles/L2304_five_label_rounding/_proof
desc: "A proper rational source with 11 and an exponent two or three has an unbounded-coefficient strict certificate on at most five labels."
tags: []
sources: []
created: 2026-10-27T07:40:00Z
updated: 2026-10-27T08:08:53Z
---

# theory/g0_cycles/L2304_five_label_rounding/_proof

## Roadmap

Round one actual adjacent increment modulo a formal translation of value
two or six. The reduced denominator proves nonvanishing. Correct the
annular moment with the consecutive-one zero identity, then clear units
and take only the actual primitive coefficient vector.

## A four-label ordinary value

Put $r_k=2^{a_k}e_{k+1}-3e_k$. Let $a_i=a_{i+1}=1$, $a_j=b\in\{2,3\}$,
and define

$$
P=e_{i+1}-e_i,\qquad \Delta=P\cdot x=\frac{x_i+1}{2},\qquad
U=2^{b-1}-1\in\{1,3\},\qquad \Phi=(2^b-3)r_i+r_j.
$$

Both $P$ and $\Phi$ have coefficient sum zero, and $\Phi\cdot x=2U$.
Write $x_i=n_i/d$ in lowest terms. Literal valuation one gives
$3n_i+d\equiv2\pmod4$, since the next numerator is odd. Thus
$n_i+d\equiv0\pmod4$. In lowest terms, $\Delta$ has even numerator
and the same odd denominator $d$.

For $m=\lfloor(\Delta+1)/2\rfloor$, the remainder
$\Delta-2m$ lies strictly between $-1$ and one: an odd-integer tie is
excluded by that parity. It is nonzero because $d>1$. Hence

$$
B=UP-m\Phi,\qquad B\cdot x=U(\Delta-2m)
$$

has integer coefficients, sum zero and support in
$\{i,i+1,j,j+1\}$. The denominator is prime to six, so
$N(\Delta-2m)\le|\Delta-2m|<1$. Since $U$ is a $2,3$-unit,
$N(B\cdot x)<1$.

## Correcting the second annular equation

Let $l_k=2^{H-\lfloor\log_2x_k\rfloor}$, $u_k=l_kx_k$, and
$\mu(v)=\sum_k v_k/l_k$. An ordinary coefficient vector $v$ gives
annular coefficients $v_k/l_k$. Its ordinary zero-sum equation yields
the annular moment equation, but its annular coefficient sum is $\mu(v)$.

The consecutive-one identity

$$
Z=3e_i-5e_{i+1}+2e_{i+2}
$$

has both zero coefficient sum and zero value on the literal source.
Each of the two growth ratios lies strictly between $3/2$ and two, and
their product exceeds two. The height increments are therefore $01$,
$10$ or $11$. Direct substitution gives respectively

$$
\mu(Z)=2/l_i,\quad -3/l_i,\quad 1/l_i.
$$

These are units of $R=\mathbb Z[1/6]$. Set
$B'=B-\mu(B)Z/\mu(Z)$. Then $B'\cdot x=B\cdot x$, while
$\sum B'_k=\mu(B')=0$. Divide its entries by $l_k$, clear their
denominators using a positive $2,3$-unit integer $L$, and divide by the
actual integer coefficient gcd $g$. The resulting primitive vector $c$
satisfies both annular equations, and

$$
\sum_k c_ku_k=\frac{L}{g}B\cdot x\ne0,
\qquad
N\left(\sum_k c_ku_k\right)=\frac{N(B\cdot x)}{N(g)}<1.
$$

Here $N(g)\ge1$, and no invented divisibility or independent edge is
used. The support is contained in $\{i,i+1,i+2,j,j+1\}$, at most five
actual labels. This proves the assertion.

## Limits and first tests

The coefficients depend on $m$ and on the literal annular weights; they
are not bounded uniformly. The theorem does not yield the original
bounded four-label supplier. It assumes both $d>1$ and the stated exponent
patterns. For $d=1$ the same rounding step gives an exact zero, because
$\Delta$ is an even integer. Thus it cannot exclude an integer cycle.

The exact replay constructs the vector on W1 through W4 and P, and on
all 637 qualifying labelled primitive words of lengths three through seven
over $\{1,2,3,4\}$ with positive literal source above one. The negative
$3x-1$ cycle through seventeen returns zero under its signed version.
The $5x+1$ controls keep their own literal rows; the $3x+1$ vector $Z$
is not asserted to be their identity. Any nonzero integer-control value
has norm at least one.

On three fixed equal-height labels, complete primitive coefficient boxes
give first strict suprema 11, 19 and 15 for the stated W1, W3 and W4
supports in
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/real_and_norm_windows|the coefficient analysis]].
This prevents a same-support bounded compression, not a global change
of support.
