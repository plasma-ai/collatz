---
name: theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_proof
desc: |
  Linearize the upper digits by a binomial congruence.
  Expose the lower ones in order and bound the paired factors
  by a positive step function. Orthogonality gives the energy.
tags: []
sources: []
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_proof

***

For [[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_index|L15045]] use $e(x)=\exp(2\pi i x)$ and
$c(x)=|\cos(\pi x)|$. All divisions by odd numbers in a congruence
use modular inverses.

## Reduction

Write $9^{8^{h-1}}=1+8^h d_h$. The binomial expansion gives
$d_1=1$, $d_2\equiv5\bmod8$ and $d_{h+1}\equiv d_h\bmod8$
for $h\ge2$. Thus 9 has order $8^{n-1}$ modulo $8^n$
and generates all units congruent to 1 modulo 8. The first
differing binary digit distinguishes two residues by its exact
power of 8. Reduction to $8^{n-s}$ drops the last $s$ digits
and reduces the logarithm modulo $N/8^s$, with $2^s$ lifts.
This proves scaling. Henceforth use $n,t,N$ for the reduced
parameters, so $8\nmid t$.

Flipping the last bit from 0 to 1 multiplies the residue by
$1+8^{n-1}\bmod 8^n$. The logarithm increases by
$d_{n-1}^{-1}8^{n-2}$ modulo $N$. This gives the zero in class 4.
For $n=2$ the two logarithms are $-1,0$ and $|F(t)|=c(t/8)$.

## Pairing

Let $n\ge3$, $m=\lfloor n/2\rfloor+1$, $k=n-m$.
Write the numerator before division by 9 as $X+(8/9)^m Y$,
where $X$ ends just before digit $m$ and
$Y=\sum_{j=0}^{k-1}e_{m+j}(8/9)^j$.
The change in its logarithm from the prefix alone is
$$
 8^{m-1}Y/(d_m9^m X)\pmod N.
$$
Indeed raising $1+8^m d_m$ to an integer representing the
quotient modulo $8^k$ gives the required ratio, since $2m\ge n$.

For $1\le i\le k$ put
$$
 r_i=t9^{i-n}/(d_m X)\bmod 8^i,\qquad x_i=r_i/8^i\in[0,1).
$$
The normalized sum over the high digits has magnitude
$\prod_{i=1}^k c(x_i)$ by factoring out each bit in $Y$, in
reverse order. Bound $|F|$ by the average of this product over
prefixes. We have $x_1=(5t\bmod8)/8$. Each $x_i$ uses only
$e_1,\ldots,e_{i-1}$, and $r_{i+1}\equiv9r_i\bmod 8^i$.
For $i<k$, setting $e_i=0$ gives some next point
$y=(9x_i+D)/8\bmod1$, $0\le D<8$ integral. Changing to 1
adds $8^i9^{-i}$ to $X$, hence changes $r_{i+1}$ by
$-5t8^i\bmod 8^{i+1}$. The two choices have equal weight.

Put $a=3t\bmod8$. For nonnegative periodic functions define
$$
 (T_a V)(x)=\max_{0\le D<8}
 \frac{c(y)V(y)+c(y+a/8)V(y+a/8)}2,\qquad y=(9x+D)/8,
$$
with integer $D$. Backward conditioning now gives
$|F|\le c(x_1)(T_a^{k-1}1)(x_1)$.
In particular $T_a1\le\cos(\pi\min(a,8-a)/16)$ by the sum
and difference identities for cosine. This is the elementary
bound with no grid or numerical input.

## Weighted bound

If $V>0$ is a step function and $T_a V\le\rho V$, $0<\rho<1$,
monotonicity and homogeneity give
$$
 |F|\le c(x_1)\frac{V(x_1)}{\min V}\rho^{k-1}
 \le c(x_1)\frac{V(x_1)}{\min V}\rho^{-3/2}
 N^{\log_2(\rho)/6}.
$$
Here $k-1\ge(n-1)/2-3/2$. Conjugate the original sum if
necessary to use one representative per pair.

| $t\bmod8$ | $a$ | cells $M$ | $10^8\rho$ | prefactor at most | $6/\log_2(1/\rho)$ at most |
|---|---|---|---|---|---|
| 3 | 1 | 8192 | 97245995 | 0.9846 | 148.93 |
| 2 | 6 | 4096 | 91648839 | 0.8310 | 47.70 |
| 1 | 3 | 4096 | 82616036 | 0.5232 | 21.78 |

The [[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence/_index|integer weights and interval check]]
give this table. Cell $l$ is $[l/M,(l+1)/M)$. In units of
$1/(8M)$, its image for digit $D$ is the interval of length
9 starting at $9l+DM$. Cut at multiples of 8. Both weights
are then constant on each half-open piece since $8\mid M$.
The zeros of either cosine also lie on these cuts. On the
interior the weighted sum $G$ of the absolute cosines has
$G''=-\pi^2 G\le0$. Its value is at most
$G(z)+h|G'(z)|$ for midpoint $z$ and half-length $h$, including
one-sided limits. At a shared endpoint use the piece starting
there. The certificate checks this bound against $2\rho V(x)$
on every piece. For $n=2$ it checks $c(1/8)<0.9846\cdot8^{-1/148.93}$.
Finally the reduced $N$ dominates the original conductor.

## Energy with and without deletion

For $n\ge3$, summing over $t=b+8j$ kills the cross terms between
different logarithms modulo $N/8$. The remaining groups are
last-bit pairs with difference $5N/8$, each contributing
$4c(5b/8)^2$ before the factor $N/8$. A constant suffix has
at least two positions. Its last-bit partner survives the deletion.
The $2^{\lfloor n/2\rfloor}$ deleted words therefore leave that
many singletons of contribution one. This proves the formula
and the class 3 lower bound by averaging. In that class all
characters have order $N$, while $|A|\le N^{1/3}$.
