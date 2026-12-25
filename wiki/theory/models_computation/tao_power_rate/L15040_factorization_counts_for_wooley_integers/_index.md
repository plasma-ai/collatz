---
name: theory/models_computation/tao_power_rate/L15040_factorization_counts_for_wooley_integers
desc: |
  Count the irreducible integer products of odd step ratios
  and determine the typical size of the factorization count.
tags: []
sources:
  - "J. C. Lagarias, Wild and Wooley Numbers, American Mathematical Monthly 113 (2006), 97–108, §§2 and 4, Example 2.2, note added in proof on p. 107"
  - "P. Dusart, Estimates of Some Functions Over Primes without R.H., arXiv:1002.0442, Theorem 5.2"
  - "A. Languasco and A. Zaccagnini, Computing the Mertens and Meissel-Mertens constants for sums over arithmetic progressions, Experimental Mathematics 19 (2010), 279–284, equation (1) in arXiv:0906.2132v1"
id: L15040
statement: |
  For any fixed cutoff D in L15039 let W be the union over
  lengths. Let Q be the positive integers prime to three
  with no divisor in W, and P the primes in Q. Then Q is
  finite. Apart from finitely many cases the irreducibles
  are exactly the disjoint families qp with q in Q, p a
  large prime. Their count to X is asymptotic to X/ln X
  times the reciprocal sum over Q. For n uniform up to X
  prime to three, the unordered factorization count times
  the product of the factorials of the valuations at P,
  divided by (ln ln X) raised to their sum, tends to one
  in probability. For each fixed l>=1 the limiting mass at
  counts 1 through l is the product of 1-1/p over P.
status: proved
tier: 0
depends_on: [L15039]
created: 2026-12-24T20:39:08Z
updated: 2026-12-24T20:39:08Z
---

# theory/models_computation/tao_power_rate/L15040_factorization_counts_for_wooley_integers

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15040_factorization_counts_for_wooley_integers/_proof|_proof]]: Classify the possible cofactors of a large prime and
count assignments of the missing primes to distinct
large primes.

***

**A finite list of small integers determines the asymptotic
count of irreducibles and the typical factorization count.**

## Statement

Let $\mathcal W$ be the union over lengths in L15039, with
fixed cutoff $D$. We call a member irreducible when it cannot
be expressed as a product of two members. Write

$$
\mathcal Q=\{q\ge1:3\nmid q,\ \text{no divisor of }q
                              \text{ is in }\mathcal W\},
\qquad \mathcal P=\{p\in\mathcal Q:p\text{ prime}\}.
$$

Choose $B\ge3$ such that all integers above $B$ prime to
three belong to $\mathcal W$. Then $\mathcal Q$ is contained
in $[1,B]$. The sets $\{qp:p>B\text{ prime}\}$ for
$q\in\mathcal Q$ are disjoint sets of irreducibles whose union
contains every irreducible above $B^3$. The number through
$X$ is

$$
\sum_{q\in\mathcal Q}\pi(X/q)+O_D(1)
   \sim \frac{X}{\ln X}\sum_{q\in\mathcal Q}1/q ,
$$

using a fixed choice of $B$ for each $D$.

Let $F(n)$ count factorizations into one or more irreducibles
up to order, zero for nonmembers. Write
$t=\sum_{p\in\mathcal P}v_p(n)$ for the total multiplicity
of these primes in $n$. For $n$ uniform among positive
integers through $X$ prime to three,

$$
\frac{F(n)\prod_{p\in\mathcal P}v_p(n)!}{(\ln\ln X)^t}
   \longrightarrow1\quad\text{in probability}.
$$

For every fixed integer $l\ge1$ the probability of
$1\le F(n)\le l$ tends to $\prod_{p\in\mathcal P}(1-1/p)$.

## Scope

For $D=0$ these irreducibles are the Wooley numbers in
[[../library/lagarias_2006_wild_wooley/_index|Lagarias, §2]].
Product length in ratios and factorization length in
irreducible integers are different.

## Standing

Proved, tier 0. An independent reading checked the
classification, the use of distinct partners even at
repeated prime factors and the probability limits.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L15039_uniform_lengths_of_wooley_products/_index|L15039]]
gives the existence of $B$. The prime number theorem, for
instance by partial summation from
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_5_2|Dusart, Theorem 5.2]],
gives the estimate for the irreducibles. The
[[../library/languasco_zaccagnini_2010_mertens_progressions/equation_1|reciprocal prime sum]]
gives the mean of the truncated count of prime divisors.
Both estimates are claims checked.

## How to verify

Read `wo_irreducible` and `wo_typical` in
`paper/parts/p03_long_parity_words/joint_digits.tex`. First
fix the small part of the integer, then remove the truncation.

## Roadmap

No proof obligations remain for the stated counts.
