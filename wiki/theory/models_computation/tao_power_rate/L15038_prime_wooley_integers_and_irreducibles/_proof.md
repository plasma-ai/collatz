---
name: theory/models_computation/tao_power_rate/L15038_prime_wooley_integers_and_irreducibles/_proof
desc: |
  Count primes in the early intervals and use the binomial
  coefficient bound for the later exceptions.
tags: []
sources:
  - "J. C. Lagarias, Wild and Wooley Numbers, American Mathematical Monthly 113 (2006), 97–108, §§2 and 4, pp. 100–101 and 107"
  - "P. Dusart, Estimates of Some Functions Over Primes without R.H., arXiv:1002.0442, Theorem 5.2"
created: 2026-12-24T19:38:20Z
updated: 2026-12-24T19:38:20Z
---

# theory/models_computation/tao_power_rate/L15038_prime_wooley_integers_and_irreducibles/_proof

***

For [[theory/models_computation/tao_power_rate/L15038_prime_wooley_integers_and_irreducibles/_index|L15038]]
## The prime count

Use $F_{k,R}$ of L15037 on $I=[1,A]$ with fixed $L>3$ and
$R$ sufficiently large. For large $i<k$ on the same parity let
$Z_i$ be the zero set of $F_{i,R}$ in $I$. A missing $qp$
at scale $k$ has $x=qp/a^k\in Z_i$, or one of the intervals
of radius $R$ at $a^j x$, $j=i+2,\dots,k$ in steps of two,
meets an exception. This follows by the two-factor descent.

At fixed $i$ the set $Z_i$ is a finite union of intervals and
possibly isolated points. By the prime number theorem the first
alternative costs

$$
\left(\frac{|Z_i|}{q\ln a}+o(1)\right)\frac{a^k}k .
$$

For each later $j$ there are $O(a^j/j^L)$ possible exceptional
integers. Each restricts $p$ to an interval of length
$2R a^{k-j}/q$. Cover its integer points by
$H=\lceil 2R a^{k-j}/q\rceil+2$ consecutive integers ending
at $U\ll a^k$. Every prime under consideration exceeds $H$ if
$i$ is large. Hence each divides $\binom UH$ and contributes
$\gg k$ to its logarithm. Since

$$
\ln\binom UH\le H\ln(eU/H)\ll a^{k-j}(j+1),
$$

the later alternatives cost at most a constant times
$(a^k/k)\sum_{j>i}(j+1)/j^L$. Let $k$ and then $i$ tend to
infinity on each parity, using $|Z_i|\to0$ by L15037. Summing
on the bands of that proof gives $o(X/\ln X)$ exceptional
primes up to $X$.

## Integer factors

If $qp$ factors as two Wooley integers then at least one divides
$q$. Conversely a fixed Wooley divisor $d$ of $q$ gives a
Wooley cofactor $(q/d)p$ for almost all primes. For $q=1$ the prime estimate gives
membership, and exclusion of 1 gives irreducibility.
The sum of the reciprocals of those primes diverges by partial
summation. For each such prime $p$, almost every multiple prime
to three has Wooley cofactor by L15037. The upper density of the
irreducibles is at most the product of $1-1/p$ for any finite
list of these primes, hence zero.

For the examples, Lagarias, pp. 100–101, gives an irreducible
$20$. Here is a direct verification. No argument divisible by
three is possible in any integer product. For $5$ and $10$ the
factor $G(5)=8/5$ supplies too many twos. The factor $G(1)=2$
is impossible for $5$ and would reduce $10$ to $5$. All
remaining arguments are at least seven. At most three factors
are possible for $5$ and at most five for $10$ by the lower
bound $3/2$, but $(11/7)^3<5$ and $(11/7)^5<10$. Thus $5$ and
$10$ are absent. The product of $G(d)$ on the list
$7,7,11,17,55,65,83$ is $20$, so $20$ is irreducible.

For any $l\ge1$ take distinct primes $p_i>5$ with
both $p_i$ and $5p_i$ irreducible. Every factorization of
$5p_1\cdots p_l$ into irreducibles pairs five with just one
of the $l$ primes, leaving the others separate. All $l$ choices
work. Each $20p_i$ has lengths two and three via $20,p_i$ and
$2,2,5p_i$. Their product has at least the lengths from $2l$
through $3l$.
