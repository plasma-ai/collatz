---
name: theory/g0_cycles/L14356_weighted_parity_order_on_a_least_lap/_proof
desc: |
  The shift determinant gives divisibility. Conjugate roots give
  a short positive average of the normalized sequences. Bound the
  sum of their maxima by residue and count cycle sites on each
  geometric level using translated intervals.
tags: []
sources: []
created: 2026-12-23T00:42:40Z
updated: 2026-12-23T00:42:40Z
---

# theory/g0_cycles/L14356_weighted_parity_order_on_a_least_lap/_proof

***

For [[theory/g0_cycles/L14356_weighted_parity_order_on_a_least_lap/_index|L14356]]
use the notation on the card. The translated interval estimate
enters only in the last section. Write $S$ for forward shift
on sequences and use binary logarithms.

## 1. Shift on the weighted parities

Some departure is odd, since repeated halving cannot yield a
positive cycle. Thus $k>0$ and $f$ is nonzero. We have
$f_{i+q}=3^{-k}f_i$. In particular $1\le d\le q$.
On the span of the shifts of $f$ we have $S^q=3^{-k}I$.
The first $q$ coordinates determine every sequence in this span.
The rank of the first $q$ shifts on those coordinates equals $d$,
since the first dependence expresses $S^d f$ in the preceding
shifts and then all later shifts belong to the same span.
The matrix is rational, so the rank agrees over the rationals
and the reals. In a rational basis $S$ has rational determinant
and
$$
                    q\,v_3(\det S)=-kd.
$$
Hence $q/\gcd(q,k)=b$ divides $d$, proving (1).

Let $Z$ be the set of complex roots of the monic minimal rule
for $f$. Its coefficients are rational by the same rank argument.
It divides $X^q-3^{-k}$ by polynomial division, so $Z$ has $d$
distinct nonzero members, each of modulus $\lambda^{-1}$ for
$\lambda=3^{k/q}=3^{a/b}$. A sequence with this lap multiplier
is a sum of the exponentials $z^i$ over roots of $X^q-3^{-k}$.
Indeed their first $q$ entries form an invertible Vandermonde
matrix and the multiplier fixes the rest. For $f$ the terms
with nonzero coefficient correspond precisely to $Z$, since
a polynomial in $S$ acts on $z^i$ by its value at $z$.

Put
$$
 h_i=3^{-J_i},\quad w_i=h_i x_i,\qquad
 H_i=\lambda^i h_i,\quad W_i=\lambda^i w_i .
$$
On either shortcut branch
$$
             (1-S)h=2f,\qquad (2S-1)w=f .
$$
Both $h$ and $w$ have lap multiplier $3^{-k}$. Neither $1$ nor
$1/2$ is a root of $X^q-3^{-k}$, since $k>0$ and $2^q\ne3^k$.
Thus both sequences use exactly the roots in $Z$.
Consequently $H,W$ are positive and periodic with period $q$,
with frequencies $\lambda z$ for $z\in Z$. Extend them periodically
to all integer dates. With $\rho=\lambda/2$, the identities give
$$
 W_{i+1}=\rho W_i+\frac{\lambda H_i-H_{i+1}}4\ge\rho W_i,        \tag{3}
$$
since $h_i\ge h_{i+1}$.

## 2. A positive average of short length

The distinct $b$th powers of the frequencies form the set
$$
             E=\{3^a z^b:z\in Z\},\qquad K=|E|.
$$
We claim $K\le 2d/b$. Complex conjugation permutes $Z$ by
$z\mapsto\lambda^{-2}/z$. Work in a common splitting field
of $X^q-3^{-k}$ and $X^b-3$ over the rationals. Every automorphism
$\sigma$ of this field preserves $Z$ because the minimal rule
has rational coefficients. Conjugating the permutation by
$\sigma$ gives another permutation $z\mapsto\sigma(\lambda^{-2})/z$.
Composing with the original inversion shows that multiplication by
$\sigma(\lambda^{-2})/\lambda^{-2}$ preserves $Z$.

By Eisenstein at three, $X^b-3$ is irreducible. The images of
$3^{1/b}$ therefore run through all $3^{1/b}\zeta$ with $\zeta^b=1$.
The displayed multipliers run through all $\zeta^{-2a}$, numbering
$b/\gcd(b,2)$ since $a,b$ are coprime. Each fixes the $b$th power
and gives a different image of any nonzero $z$. This proves the claim.

The set $E$ consists of roots of unity and is invariant under the
same automorphisms. Thus by cyclotomic irreducibility it contains
all primitive roots of each order $n$ that occurs. Write $\mathcal D$
for those orders. Then $\sum_{n\in\mathcal D}\varphi(n)=K$.
Define
$$
 U_n(X)=\frac1n\sum_{j=0}^{n-1}X^j,\qquad
 P(X)=\prod_{n\in\mathcal D}U_n(X),\qquad
 A(X)=U_b(X)P(X^b).
$$
The coefficients of each polynomial are nonnegative of sum one.
If $(\lambda z)^b\ne1$, its order supplies a vanishing factor in
$P((\lambda z)^b)$. If $(\lambda z)^b=1$ but $\lambda z\ne1$,
$U_b(\lambda z)=0$. Thus $A(S)H$ and $A(S)W$ are the constants
$\mu$ and $\nu$ equal to their respective positive lap means.

Write $\ell=\deg P$ and $M=b(\ell+1)$, so $\deg A=M-1$. We have
$$
              M\le b\left(1+\sum_{n\in\mathcal D}n\right)
                    \ll d\log(2d).                            \tag{4}
$$
Indeed for primes $p$ dividing $n$,
$$
 \frac n{\varphi(n)}
 =\prod_{p\mid n}(1+1/p)\prod_{p\mid n}(1-1/p^2)^{-1}
 \le 2\sum_{j=1}^n\frac1j .
$$
The first product sums reciprocal squarefree divisors and the
second is at most the telescoping product over all integers
from two onward. This gives $n\ll\varphi(n)\sqrt n$, hence
$n\ll K^2$ for each order. Substitution gives
$n\ll\varphi(n)\log(2K)$. Sum and use $bK\le2d$ to obtain (4).

## 3. Bounds on all dates of the lap

Taking means in (3) gives
$$
                  (1-\rho)\nu=(\lambda-1)\mu/4 .
$$
In particular $1<\lambda<2$. Every interval of at most $M$
successive dates has $W$-sum at most $2M\nu$. Indeed sum
$A(S)W$ at all starts from $M-1$ dates before the first date
through the last. Each date of the interval occurs with weight
one and all other terms are positive. This counts dates on the
periodic extension, so even an average longer than a lap is valid.

If $0\le j-i\le M$, (3) now gives
$$
 W_i-W_j\le(1-\rho)\sum_{t=i}^{j-1}W_t
             \le2M(1-\rho)\nu\le M\mu .
$$
Averaging over $j$ with $A$ starting at $i$ gives $W_i\le\nu+M\mu$.
Averaging over the preceding dates with $A$ ending at $i$ gives
$W_i\ge\nu-M\mu$. Thus
$$
                         |W_i-\nu|\le M\mu .                  \tag{5}
$$

The intermediate average $P(S^b)H$ is constant on each residue
$r\bmod b$, since all surviving frequencies have $b$th power one.
Call this value $\mu_r$. The final average $U_b$ gives
$\sum_r\mu_r=b\mu$. Put $u_i=H_i/\mu$ and
$c_r=\max_{i\equiv r\bmod b}u_i$. For a date $i$ of this residue
sum the $\ell+1$ intermediate averages starting at $i-jb$,
$0\le j\le\ell$. They include $H_i$ with total weight one.
Hence
$$
             c_r\le(\ell+1)\mu_r/\mu,\qquad \sum_r c_r\le M .  \tag{6}
$$

## 4. Count the integer sites at each level

Now count dates only in $0\le i<q$, where the sites are distinct.
Set $\sigma=0.907$. By
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043, Occupation]]
the number of cycle sites in any interval of $V\ge2$ consecutive
integers is $O(V^\sigma)$. Indeed take the zero schedule and
$\epsilon=\sigma-0.90679804>0$ in its image bound. All iterates
are injective on the cycle, so distinct sites give distinct images
at the common date. This is the only use of that estimate and
its arithmetic inputs.

Fix one residue $r\bmod b$ and one value $u$ of $u_i$ there.
By (5) and $W_i=\mu u x_i$ the corresponding sites satisfy
$$
                   \left|x_i-\frac{\nu}{\mu u}\right|\le M/u .
$$
By (6), $u\le M$, so this interval fits in
$\lceil2M/u\rceil+1\ll M/u$ consecutive integers. The dates
at this level contribute $O(M^\sigma u^{1-\sigma})$ to
$\sum_{i<q}u_i$. In a fixed residue the ratios of any two levels
are integer powers of three, by $H_i=3^{ia/b-J_i}$. Thus summing
over the levels costs at most a geometric sum starting at $c_r$.
Since $\mu$ is the lap mean of $H$, concavity and (6) give
$$
 q=\sum_{i<q}u_i
 \ll M^\sigma\sum_{r=0}^{b-1}c_r^{1-\sigma}
 \le M^\sigma b^\sigma\left(\sum_r c_r\right)^{1-\sigma}
 \le M b^\sigma .
$$
Use (4) for the first bound in (2). Since $b\le d\le q$ by (1),
$q\ll d^{1+\sigma}\log(2q)$, which gives the other bound.
