---
name: theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_proof
desc: |
  Before a repeat a clocked price bounds every state by a power
  of the length. The occupation bound turns this into a bound on
  the length by the source. Whole laps of a cycle are removed.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_proof

***

This proves
[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002]]
in its notation. The proof of (a) and (b) uses the explicit
occupation bound of L14150. The remaining clauses use L14393 and the
rank inequality of L9003 where stated.

## 1. The carry before a repeat

Let $x_0,\ldots,x_j$ be pairwise distinct. An odd step multiplies
$x$ by $\frac32(1+\frac1{3x})$ and an even step by $\frac12$, so
$$
 x_j=m\lambda_j\prod_{\substack{i<j\\ x_i\text{ odd}}}
        \Big(1+\frac1{3x_i}\Big).                          \tag{1}
$$
By [[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150, the explicit bound for distinct segments]],
every finite segment of pairwise distinct states has at most
$10X^{1-\eta}$ terms at most $X$, for every real $X\ge1$. Here
$\eta>0$ is the constant defined there, and the claim records
$10/\eta<200$. Write $N(X)$ for the number of $i\le j$ with
$x_i\le X$. Since $1/x=\int_x^\infty X^{-2}\,dX$,
$$
 \sum_{i\le j}\frac1{x_i}=\int_1^\infty\frac{N(X)}{X^2}\,dX
   \le10\int_1^\infty X^{-1-\eta}\,dX=\frac{10}{\eta}<200 .
$$
With $\ln(1+z)\le z$, (1) gives
$$
 x_j\le Qm\lambda_j,\qquad Q=e^{200/3}.                    \tag{2}
$$

## 2. Whole laps

Suppose $\rho=\rho(m)$ is finite. Then $x_\rho=x_s$ for some
$s<\rho$. Put $p=\rho-s$. The states from time $s$ on have period
$p$. Let $h$ be the number of odd states among
$x_s,\ldots,x_{\rho-1}$ and $\ell=3^h/2^p$. The product formula (1),
applied from $x_s$ to $x_\rho$, uses only multiplication along the
steps and gives
$$
 1=\ell\prod_{\substack{s\le i<\rho\\ x_i\text{ odd}}}
        \Big(1+\frac1{3x_i}\Big).
$$
If $h=0$ the right side is $2^{-p}<1$, which is impossible. So
$h\ge1$, the product exceeds one, and $\ell<1$.

Let $u\ge\rho$. Then $u-p\ge s$, and the $p$ states from time $u-p$
to time $u-1$ are a cyclic rearrangement of
$x_s,\ldots,x_{\rho-1}$. Hence
$\lambda_u=\ell\lambda_{u-p}$. This has two consequences.

* If $u\ge\rho$ is live, then $u-p$ is live, since
  $0\le u-p<u<\sigma(m)$, and $\lambda_{u-p}>\lambda_u$. Repeating
  this gives a live time $u'<\rho$ with $\lambda_{u'}>\lambda_u$.
* If $\rho$ is finite then $\lambda_{s+kp}=\ell^k\lambda_s$ tends to
  zero as $k\to\infty$, so $\sigma(m)$ is finite.

## 3. One source

This section proves (a). Put $G=27P/8$. Let $u$ be an integer with
$0\le u<\min(\sigma(m),\rho(m))$. Then $x_0,\ldots,x_u$ are pairwise
distinct.

Let $0\le j\le u$ and $v=4\lfloor j/4\rfloor$. Then $v\le j<\sigma(m)$
and $4\mid v$, so the hypothesis applies at $v$. At most three steps
separate $v$ from $j$, and each multiplies the coefficient by at most
$3/2$. Hence
$$
 \lambda_j\le\Big(\frac32\Big)^3\lambda_v
          \le G(v+1)^\theta\le G(u+1)^\theta .             \tag{3}
$$
By (2) every state $x_j$ with $j\le u$ is at most
$X=QmG(u+1)^\theta$. In particular $X\ge x_0\ge1$. So
$x_0,\ldots,x_u$ is a segment of pairwise distinct states contained
in $[1,X]$. The occupation pair gives
$$
 u+1\le cX^\beta=c(QmG)^\beta(u+1)^{\beta\theta},\qquad
 (u+1)^{e}\le c(QmG)^\beta ,
$$
where $e=1-\beta\theta>0$. Therefore
$$
 u+1\le\big[c(QmG)^\beta\big]^{1/e}.                       \tag{4}
$$
This holds for every integer $u\ge0$ below $\min(\sigma(m),\rho(m))$.
So that minimum is finite and satisfies the same bound, which is the
first bound of (a). If $\sigma(m)$ were infinite, $\rho(m)$ would be
finite, and section 2 would make $\sigma(m)$ finite. Hence
$\sigma(m)$ is finite.

Substitute (4) in (3) with $j=u$. Since $1+\beta\theta/e=1/e$,
$$
 \lambda_u\le G\big[c(QmG)^\beta\big]^{\theta/e}
   =\big[c^\theta(Qm)^{\beta\theta}G\big]^{1/e}.           \tag{5}
$$
This is the second bound of (a) for live $u<\rho(m)$. For a live
$u\ge\rho(m)$ section 2 gives a live $u'<\rho(m)$ with
$\lambda_u<\lambda_{u'}$, and (5) holds at $u'$. This proves (a).

## 4. All sources

This section proves (b), with $(c,\beta)$, $C$, $B$, $\theta$ and
$e$ as given there. The hypothesis at $v=0$ gives
$C(m+1)^B\ge\lambda_0=1$, so $P=C(m+1)^B$ is allowed in (a). With
$m\le m+1$ the second bound of (a) becomes
$$
 \lambda_u\le\Big[c^\theta Q^{\beta\theta}\tfrac{27}8C\,
      (m+1)^{\beta\theta+B}\Big]^{1/e}=C'(m+1)^A .
$$
The constants $C'$ and $A$ do not depend on $m$ or $u$. L9002 asks for
a constant and an exponent that are both at least one. Take
$\max(1,C')$ and $\max(1,A)$, which is allowed since $m+1>1$.

## 5. The two pairs and three prices

**The explicit pair.** A segment of pairwise distinct states
contained in $[1,X]$ has all its terms at most $X$, so L14150 bounds
its length by $10X^{1-\eta}$. From $10/\eta<200$ it follows that
$1-\eta<19/20$. Since $X\ge1$ the length is at most $10X^{19/20}$.
So $(10,19/20)$ is an occupation pair, and $1/\beta=20/19$.

**The ineffective pair.** By
[[theory/g2_divergence/L14393_dense_visits_with_capped_corrections/_index|L14393]],
"Every segment of distinct shortcut states contained in [1,V]
has length o(V^0.89926) uniformly as V tends to infinity." So there
is a real $V_0\ge2$ such that the length is at most $V^{0.89926}$ for
every $V\ge V_0$ and every such segment. For $1\le X<V_0$ a segment
of distinct positive integers in $[1,X]$ has at most
$X<V_0\le V_0X^{0.89926}$ terms. So $(V_0,0.89926)$ is an occupation
pair. The threshold $V_0$ is ineffective. L14393 derives its estimate
from the finite-place rational Subspace Theorem and the order-six
four-point bound of L14098, the two inputs named in (d). This pair
allows $\theta=10/9$, since $10\cdot0.89926<9$, and so every smaller
$\theta\ge0$.

**L8989** is the inequality $\lambda_u\le(m+1)(u+1)$ at every live
$u$. This is the hypothesis of (b) with $C=B=\theta=1$.

**L8996** is the hypothesis of (b) with $B=1$ and $\theta=41/40$.

**L8995** states $\lambda_u\le C(\frac32)^a[(b+1)(d+1)(u+1)]^{\kappa}$
at every live $u$ divisible by four, with $\kappa=41/40$ and
$m+1=2^a3^bd$, $\gcd(d,6)=1$. Since $d\ge1$,
$d+1\le2d=2(m+1)/(2^a3^b)$. Hence
$$
 \Big(\frac32\Big)^a[(b+1)(d+1)]^\kappa
   \le\big(2(m+1)\big)^\kappa
      \Big(\frac{3}{2^{1+\kappa}}\Big)^a
      \Big(\frac{b+1}{3^b}\Big)^\kappa
   \le\big(2(m+1)\big)^\kappa ,
$$
because $2^{1+\kappa}>4$ and $b+1\le3^b$. So L8995 gives the
hypothesis of (b) with $2^\kappa C$ in place of $C$ and
$B=\theta=41/40$.

**Exponents.** At $\beta=19/20$ and $\theta=41/40$ the values are
$\beta\theta=779/800$ and $e=21/800$. The formula for $A$ gives
$$
 \frac{1+19/20}{1/20}=39,\qquad
 \frac{1+779/800}{21/800}=\frac{1579}{21},\qquad
 \frac{41/40+779/800}{21/800}=\frac{533}{7}
$$
for L8989, L8996 and L8995 in turn. Since
$\theta\le41/40<20/19$ in all three, this proves (c).

At $\beta=0.89926$ and $\theta=41/40$ the values are
$\beta\theta=0.9217415$ exactly and $e=0.0782585$. The three values
of $A$ are below
$19$, $25$ and $25$, because
$$
 1.89926<19\cdot0.10074,\qquad
 1.9217415<25\cdot0.0782585,\qquad
 1.9467415<25\cdot0.0782585 .
$$
Since $m+1>1$ the exponent can be raised to these integers. This
proves (d).

**The length under L8996.** The first bound of (a) with
$P=C(m+1)$ and the pair $(10,19/20)$ has exponent
$2\beta/e=1520/21$ in $m+1$, as stated on the card.

**The size of the constant.** At $m=1$, $u=0$ the price L8996 gives
$2C\ge1$. So $10^{\theta}\cdot27C/8\ge1$ and, with $\beta=19/20$,
$C'\ge Q^{\beta\theta/e}=e^{(200/3)(779/21)}>e^{2473}>10^{1000}$.

## 6. The rank price

This section proves (e). By
[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003, the coefficient bound by the primitive rank]],
$D(z)$ is finite for every positive integer $z$ and
$\lambda_u\le(3/2)^{D(x_u)}$ at every live $u$. Let first
$u<\min(\sigma(m),\rho(m))$ and write $D=D(x_u)$. Section 1 applies to
$x_0,\ldots,x_u$. Since $Q\lambda_u\ge1$, (2) gives
$$
 x_u+1\le Qm\lambda_u+1\le Q(m+1)\lambda_u .
$$
The assumed price and the bound on $\lambda_u$ give
$$
 \Big(\frac{2q}3\Big)^{D}=\frac{q^{D}}{(3/2)^{D}}
   \le\frac{C(x_u+1)}{\lambda_u}\le CQ(m+1).
$$
Here $2q/3>1$. Take logarithms and multiply by
$\ln(3/2)/\ln(2q/3)=r$ to get
$$
 \lambda_u\le\Big(\frac32\Big)^{D}\le\big[CQ(m+1)\big]^r .   \tag{6}
$$
For a live $u\ge\rho(m)$ section 2 gives a live $u'<\rho(m)$ with a
larger coefficient, and (6) holds at $u'$. This proves the bound.

L9005 asserts the hypothesis for $q=8/5$ and some $C\ge1$. Then
$2q/3=16/15$, and
$$
 \Big(\frac{16}{15}\Big)^{628}<\Big(\frac32\Big)^{100}
   <\Big(\frac{16}{15}\Big)^{629}
$$
gives $6.28<r<6.29$. So $r\ge1$ and $(CQ)^r\ge1$, and L9002 holds with
these constants. $\square$

## 7. Where the signs and the multiplier enter

Section 2 needs a positive carry. On the cycle $5,7,10$ of the map
with $3x-1$ a lap has coefficient $9/8$, every prefix of the orbit of
$5$ is live, and the coefficient is unbounded. So laps cannot be
removed there. The occupation bounds of L14150 and L14393 are stated
for the multiplier three only.
