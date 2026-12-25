---
name: theory/models_computation/tao_power_rate/L15038_prime_wooley_integers_and_irreducibles
desc: |
  Almost every prime reaches the sharp length. Irreducibility
  of a typical prime multiple depends only on its cofactor.
tags: []
sources:
  - "J. C. Lagarias, Wild and Wooley Numbers, American Mathematical Monthly 113 (2006), 97–108, §§2 and 4, pp. 100–101 and 107"
  - "P. Dusart, Estimates of Some Functions Over Primes without R.H., arXiv:1002.0442, Theorem 5.2"
id: L15038
statement: |
  In L15037 fix integers D,r>=0, q>=1 prime to three and A>1.
  Using the prime number theorem, all but o(a^k/k) integers
  qp in (a^k,Aa^k] with p prime lie in W_k. For n=qp with
  all but o(X/ln X) primes p<=X, K=floor(log_a n) is
  the maximum length and every length K-r,...,K occurs.
  At D=0, for almost all primes p, qp is irreducible among
  integer products iff q has no Wooley divisor. Irreducibles
  have natural density zero. For each l>=1 some integer has
  exactly l factorizations into irreducibles up to order.
  Some integer also has all such lengths from 2l through 3l.
status: proved
tier: 0
depends_on: [L15037]
created: 2026-12-24T19:38:20Z
updated: 2026-12-24T20:39:25Z
---

# theory/models_computation/tao_power_rate/L15038_prime_wooley_integers_and_irreducibles

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15038_prime_wooley_integers_and_irreducibles/_proof|_proof]]: Count primes in the early intervals and use the binomial
coefficient bound for the later exceptions.

***

**After exclusion of any fixed finite set of arguments,
almost every prime attains the maximum length.**

## Statement

With the notation of L15037, for fixed $D\ge0$, $A>1$ and a
positive integer $q$ prime to three,

$$
\#\{p\ \text{prime}:a^k<qp\le Aa^k,\ qp\notin W_k\}
=o(a^k/k).
$$

Fix a nonnegative integer $r$. For all but $o(X/\ln X)$
primes $p\le X$, the maximum length of a representation of
$qp$ is $K=\lfloor\log_a(qp)\rfloor$, and each of the lengths
$K-r,\dots,K$ occurs.

Take $D=0$. A Wooley integer is irreducible when it is not
the product of two Wooley integers. The unit is excluded.
For almost every prime $p$, the integer $qp$ is irreducible
if and only if $q$ has no Wooley divisor. For each integer
$l\ge1$ some Wooley integer has exactly $l$ factorizations
into irreducibles up to order. Some Wooley integer also has
factorizations of every length from $2l$ to $3l$.

## Scope

For $q=1$ this gives $e(p)=0$ for almost all primes in
[[../library/lagarias_2006_wild_wooley/_index|Lagarias, §4]].
For $p\ne3$, $e(p)$ is the least nonnegative exponent for which
$2^{e(p)}p$ is a Wooley integer. The argument here allows
a thin exceptional set. The
[[theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products/_index|uniform theorem]]
shows that it is finite and
[[theory/models_computation/tao_power_rate/L15040_factorization_counts_for_wooley_integers/_index|the irreducible count]]
gives an asymptotic formula. In particular the irreducibles
have density zero.

## Standing

Proved, tier 0. The result uses the interval argument at a
fixed early index and the separate count for shorter
intervals derived here. An independent reading checked both
ranges and the two factorizations of $20p$. The note on
[p. 107 of the published article](https://doi.org/10.1080/00029890.2006.11920285)
reports a proof that factorization need not be unique.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15037_sharp_lengths_of_wooley_products/_index|L15037]]
supplies the descent exception bound, convergence of the
interval indicators and ordinary density for the cofactor
argument. Its ordinary density conclusion by itself would
allow all primes as exceptions. The prime number theorem
for fixed endpoints follows by partial summation from the
$k=1$ bound in
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_5_2|Dusart, Theorem 5.2]]
(claims checked). It is used on the early intervals and in
the sum over prime Wooley integers.

## How to verify

Read `wo_lengths`, `wo_maximum` and `wo_irreducible` in
`paper/parts/p03_long_parity_words/joint_digits.tex`. First hold
the initial index fixed on one parity. Let the final index tend
to infinity before increasing the initial index.

## Roadmap

No proof obligations remain for these assertions.
