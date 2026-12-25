---
name: theory/models_computation/tao_power_rate/L15040_factorization_counts_for_wooley_integers/_proof
desc: |
  Classify the possible cofactors of a large prime and
  count assignments of the missing primes to distinct
  large primes.
tags: []
sources:
  - "J. C. Lagarias, Wild and Wooley Numbers, American Mathematical Monthly 113 (2006), 97–108, §§2 and 4, Example 2.2, note added in proof on p. 107"
  - "P. Dusart, Estimates of Some Functions Over Primes without R.H., arXiv:1002.0442, Theorem 5.2"
  - "A. Languasco and A. Zaccagnini, Computing the Mertens and Meissel-Mertens constants for sums over arithmetic progressions, Experimental Mathematics 19 (2010), 279–284, equation (1) in arXiv:0906.2132v1"
created: 2026-12-24T20:39:08Z
updated: 2026-12-24T20:39:08Z
---

# theory/models_computation/tao_power_rate/L15040_factorization_counts_for_wooley_integers/_proof

***

For [[theory/models_computation/tao_power_rate/L15040_factorization_counts_for_wooley_integers/_index|L15040]]
## Classification

The bound $B$ exists by L15039. Let $p>B$ be prime and
$3\nmid q$. In a decomposition of $qp$ into two members
of $\mathcal W$ one must divide $q$ by unique factorization.
Conversely a divisor $d$ in $\mathcal W$ of $q$ leaves
$p(q/d)>B$ in $\mathcal W$. This proves the characterization
for all integers with such a prime factor. Each eligible
$q$ is at most $B$ so the families are disjoint.

If $n>B^3$ in $\mathcal W$ has no prime divisor above $B$,
multiply successive prime factors with multiplicity until
the product first exceeds $B$. The result is at most $B^2$
so it and the complementary factor both lie in $\mathcal W$.
This proves the classification. Sum the prime counts at the
finitely many fixed scales and use the prime number theorem.

## Typical factorization count

Let $r$ be the number of distinct prime factors above $B$.
For $B<p\le X^{1/3}$ the divisibility indicators have means
$1/p+O(1/X)$ and pairwise covariances $O(1/X)$ for distinct
primes, by counting multiples prime to three. Their sum has
mean $\ln\ln X+O_B(1)$ by Mertens and variance
$O_B(\ln\ln X)$. At most two larger primes occur, so
$r/(\ln\ln X)\to1$ in probability.

The part supported on primes through $B$ is bounded outside
a set of arbitrarily small probability, by truncating
finitely many valuations. Fix this part. If $t=0$ and $n>1$
then $F(n)=1$ since each prime belongs to $\mathcal W$.
For $t>0$ and $r\ge t$, match the $t$ occurrences with
distinct prime divisors above $B$. Each pair gives an
irreducible by the classification. Leaving the remaining
prime factors single gives exactly

$$
r(r-1)\cdots(r-t+1)\Big/\prod_{p\in\mathcal P}v_p(n)!
$$

different factorizations of this kind, since permutations
of equal small primes do not change the multiset of factors.

Every irreducible containing a prime above $B$ consists of
one such prime and a cofactor in $\mathcal Q$, whose prime
divisors all belong to $\mathcal P$. Any different
factorization therefore has at most $t-1$ distinct large
primes with nontrivial cofactors. There are $O((1+r)^{t-1})$
such factorizations. After we choose these primes only
boundedly many ways of distributing the fixed small part
remain, even if large prime factors are repeated.

This proves the first limit for each small part and hence
after removing the truncation. For each fixed small part
with $t>0$ the count tends to infinity in probability.
The limiting mass of $t=0$ is the stated product by the
Chinese remainder theorem. The single integer one has no
effect on the limit.
