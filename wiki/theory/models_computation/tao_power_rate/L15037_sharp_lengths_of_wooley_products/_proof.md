---
name: theory/models_computation/tao_power_rate/L15037_sharp_lengths_of_wooley_products/_proof
desc: |
  Two factors, a sieve, divisible starts and dilations give
  the sharp threshold for the length.
tags: []
sources:
  - "J. C. Lagarias, Wild and Wooley Numbers, American Mathematical Monthly 113 (2006), 97–108, §§2 and 4, pp. 100–101 and 107"
  - "A. Languasco and A. Zaccagnini, Computing the Mertens and Meissel-Mertens constants for sums over arithmetic progressions, Experimental Mathematics 19 (2010), 279–284, equation (1) in arXiv:0906.2132v1"
created: 2026-12-24T19:38:20Z
updated: 2026-12-24T19:38:20Z
---

# theory/models_computation/tao_power_rate/L15037_sharp_lengths_of_wooley_products/_proof

***

For [[theory/models_computation/tao_power_rate/L15037_sharp_lengths_of_wooley_products/_index|L15037]]
## Descent

For positive integers $n,m,b,p$, suppose that $4n=9m+b$, $m$ and
$b$ are odd, $p\mid m$ and $b\mid3p+2$. Write $l=(3p+2)/b$, $v=ml/p$ and
$w=p(3v+1)/2=(2nl-1)/3$. Both $l$ and $v$ are odd since $p$ is odd.
The first expression for $w$ is integral and the second makes
it odd. Hence
$G(v)G(w)=n/m$. For $b\le B$ and $p>(D+1)B$ we have
$v\ge(3p+2)/B$ and $w\ge2p$, so both arguments exceed $D$.

For any fixed $L>3$ choose for each unit $r\bmod27$ finitely
many distinct odd $b\ge5$ congruent to $4r-9\bmod27$ with
reciprocal sum $>2L+4$. Take $B$ to be the maximum. At $n>B$
in this class the predecessor $m=(4n-b)/9$ is positive,
odd and one modulo three. A prime $p>(D+1)B$ with $b\mid3p+2$
works whenever $4n\equiv b\bmod p$. For each such prime the
$a_p$ forbidden classes for a failure of descent are distinct.

Put $z=\exp(\sqrt{\ln Y})$. By [Mertens' formula for a fixed
progression](https://arxiv.org/pdf/0906.2132v1#page=1), equation
(1), the sum of $a_p/p$ up to $z$ is

$$
\mu=\sum_b\frac{\ln\ln z}{\varphi(b)}+O(1)
\ge (L+2)\ln\ln Y-O(1).
$$

Use the even inclusion-exclusion truncation at
$J=2\lfloor(\ln\ln Y)^2\rfloor$. On intersecting with the
class modulo 27 the Chinese remainder theorem gives the
truncated product times $Y/27$, with total rounding error
$O((1+Bz)^{J+1})=Y^{o(1)}$. The full product is at most
$e^{-\mu}$ and the discarded tail is at most
$\sum_{j>J}\mu^j/j!\ll(\ln Y)^{-L-1}$. The exception count
up to $Y$ over the unit classes is $O(Y/(\ln Y)^L)$.

Conversely, for any fixed finite list of $b\ge5$ prime to six,
all but $o(Y)$ integers $m\le Y$ have, for each $b$, a prime
divisor above any fixed bound satisfying $b\mid3p+2$. These
primes have divergent reciprocal sum. The density avoiding
a finite set of them is the product of $1-1/p$.

## Products near the minimum

Let $\lambda=a^2$. Fix $L=4$. Choose $H>B$ large and let $M$
be the least common multiple of the positive integers up to
$H$ prime to six. Of the $X/(6M)+O(1)$ multiples of $M$ prime
to six in $[X/2,X]$, descend until a value at most $H$ or an
exception above $H$. If the value after $j$ steps is $y$, the
starting value lies in

$$
[\lambda^j y,\lambda^j y+(B/5)(\lambda^j-1)] .
$$

Summing the bound $1+B\lambda^j/(5M)$ over $j$ and exceptions
$y>H$ yields $o(X)+O_B((X/M)\sum_y 1/y)$. Indeed the sum of
$1+\log_\lambda(X/y)$ for $y\le X$ divided by $X$ tends to zero
by domination by $C/y$. The exception series converges by
partial summation. Choose $H$ first to make the tail small,
then $X$ large at fixed $M$. A positive proportion succeeds.
The last value $t$ is greater than $(4H-B)/9$, so it lies in $(H/3,H]$ and divides $M$. The
quotient of the start by $t$ is an odd member of $W_{2j}$
between $a^{2j}$ and $(1+3B/(5H))a^{2j}$. Only boundedly
many $j$ occur for each $X$ since $\lambda^j\asymp X/H$.
Fixing $t,j$ by pigeonhole gives $\gg_H a^k$ distinct such
members for unbounded even $k=2j$.

## Intervals

On each compact subinterval of $(0,\infty)$ let $F_{k,R}(x)$
indicate that all targets prime to three within $R$ of $a^kx$
lie in $W_k$. For $R\ge\max(B,10)$ a one gives a one at
$k+2$ with radius $3R/2$, unless an exception is present there.
This follows from $(3R/2)/\lambda+B/9\le R$. For a target
radius $R'=o(a^k)$ the excluded measure is $O(R'k^{-L})$.
Summability gives binary limits along each parity. Comparison
of the radii gives the same limits for all sufficiently large
fixed radii, hence for all $L>3$.

If an odd $w\in W_k$ lies between $R$ and $U$ below $a^kx$,
$U>R$ fixed, all targets at time $k+2$ have
$b=4n-9w\in[5R,4R+9U]$ prime to six. The converse assertion
above gives $F_{k+2,R}(x)=1$ except for $o(a^k)$ possible $w$.

Fix $d>D$ congruent to seven modulo twelve and put
$\theta=G(d)/a$. Choose $m$ of the form $du$ with $u$ prime
to six between $R/G(d)$ and $R/G(d)+4d$ below $a^kx$.
If the source interval is full at a large fixed radius then
$w=G(d)m$ is odd and belongs to $W_{k+1}$. It is between $R$
and $R+4dG(d)$ below $a^{k+1}\theta x$. Each excluded $w$
affects measure at most $4d/a^k$. Passing to the parity limits
gives $F_{1-i}(\theta x)\ge F_i(x)$ almost everywhere.

Letting $d$ grow identifies both limits by local $L^1$
continuity of dilation. Powers of the resulting $\theta$ values
approximate every factor $s>1$. Hence $F(sx)\ge F(x)$ almost
everywhere for each $s$, and $F(y)\ge F(x)$ for almost every
pair $y>x$ by Fubini. The odd products near the minimum give
disjoint intervals $a^{-k}[w+R,w+R+1/2]$ on which $F_{k+2,R}=1$
apart from $o(a^k)$ excluded intervals. Thus $F$ has positive
integral in every interval $(1,1+\epsilon)$ and equals one
almost everywhere above one.

## Counts

Missing integers give disjoint intervals of centers
$a^{-k}[n,n+1/2]$ on which $F_{k,R}=0$. Their total measure
on $[1,A+1]$ tends to zero. For radii $k^s$ take $L>s+2$.
Almost surely there are no late exceptions in these intervals.
Starting with fixed radius on either parity and increasing
it by the factor $3/2$ every two steps up to the prescribed
radius eventually fills every such interval. Intersect over
integer $s\ge1$.

On each band $(a^l,a^{l+1})$ use $k=l-j$, $0\le j\le r$,
$A=a^{r+1}$. No larger length than $l$ is possible. Summation
over the bands gives both ordinary density conclusions.
