---
name: theory/models_computation/tao_power_rate/L15037_sharp_lengths_of_wooley_products
desc: |
  Products of odd step ratios attain the largest possible
  length at almost every integer prime to three.
tags: []
sources:
  - "J. C. Lagarias, Wild and Wooley Numbers, American Mathematical Monthly 113 (2006), 97–108, §§2 and 4, pp. 100–101 and 107"
  - "A. Languasco and A. Zaccagnini, Computing the Mertens and Meissel-Mertens constants for sums over arithmetic progressions, Experimental Mathematics 19 (2010), 279–284, equation (1) in arXiv:0906.2132v1"
id: L15037
statement: |
  Fix integers D,r>=0. Let a=3/2 and W_k be the integers
  that are products of k>=1 ratios (3d+1)/(2d) for odd d>D.
  Using Mertens' theorem in fixed reduced progressions,
  for fixed A>1 all but o(a^k) integers prime to three in
  (a^k,Aa^k] lie in W_k. For almost every x>1 and every s>0,
  eventually all integers prime to three within k^s of a^k x
  lie in W_k. For all but o(X) integers n<=X prime to three,
  K=floor(log_a n) is the maximum length and every length
  K-r,...,K occurs. At D=0 the count of distinct Wooley
  integers up to X is 2X/3+o(X).
status: proved
tier: 0
depends_on: []
created: 2026-12-24T19:38:20Z
updated: 2026-12-24T19:38:20Z
---

# theory/models_computation/tao_power_rate/L15037_sharp_lengths_of_wooley_products

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15037_sharp_lengths_of_wooley_products/_proof|_proof]]: Two factors, a sieve, divisible starts and dilations give
the sharp threshold for the length.

***

**The lower bound on each ratio determines the typical maximum
length of an integer product.**

## Statement

Fix a nonnegative integer $D$. Write $a=3/2$ and
$G(d)=(3d+1)/(2d)$ for odd $d>D$. Let $W_k$, $k\ge1$, be the
positive integers that are products of $k$ of these ratios, with
repetitions allowed. Each exceeds $a^k$ and is prime to three.
For every fixed $A>1$,

$$
\#\{a^k<n\le A a^k:3\nmid n,\ n\notin W_k\}=o(a^k).
$$

For almost every real $x>1$ and every $s>0$, all sufficiently
large $k$ have every integer prime to three within $k^s$ of
$a^k x$ in $W_k$. For a fixed integer $r\ge0$ put
$K(n)=\lfloor\log_a n\rfloor$. For all but $o(X)$ integers
$n\le X$ prime to three, $K(n)$ is attainable, as are the
$r$ lengths immediately below it.

## Scope

[[../library/lagarias_2006_wild_wooley/_index|Lagarias]] asks in
§4 for the growth of the count of distinct Wooley integers,
the union for $D=0$. The answer is $2X/3+o(X)$. Irreducibles
are a separate question. The factors can come from unrelated
odd steps. Nothing requires their arguments to form a path.

## Standing

Proved, tier 0. The two-factor descent and the count of
distinct integer products come from the project's argument
for Lagarias's question. The proof here uses starts divisible
by each small endpoint to identify the exact length threshold.
Independent readers checked the arithmetic, the sieve, the
choice of modulus and the limiting argument.

**Dependency roles.** The
[[../library/languasco_zaccagnini_2010_mertens_progressions/equation_1|fixed-progression Mertens estimate]]
(claims checked) applies at each fixed $b\ge5$ prime to six
in the reduced class $-2\cdot3^{-1}\bmod b$. It gives both
the bound on descent exceptions and the supply of prime
divisors for a fixed list of offsets.

## How to verify

Read `wo_descent` through `wo_dilation`, `wo_lengths` and
`wo_maximum` in
`paper/parts/p03_long_parity_words/joint_digits.tex`. The fixed
modulus in the first count can be very large. Keep it fixed
as the counting variable tends to infinity.

## Roadmap

No proof obligations remain for these assertions.
