---
name: stewart_1975_greatest_prime_factor/theorem_2
desc: |
  Theorem 2: effective large-prime-factor bounds at prime and twice-prime
  cyclotomic indices for fixed coprime positive bases.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T08:32:04Z
---

# stewart_1975_greatest_prime_factor/theorem_2

***

Source: [[stewart_1975_greatest_prime_factor/_index|Stewart (1975)]], p. 428; notation on p. 427. Read status: **claims checked**; proof not verified.

## Statement

Fix relatively prime integers $a>b>0$. For a positive integer $n$, let

$$
\Phi_n(a,b)=\prod_{\substack{1\le j\le n\\\gcd(j,n)=1}}(a-\zeta^j b),
$$

where $\zeta$ is a primitive $n$th root of unity. Write $P(m)$ for the greatest prime factor of a positive integer $m>1$, and $P_n=P(\Phi_n(a,b))$ whenever the value is greater than one.

There is an effectively computable number $C$, depending only on $a$ and $b$, such that every prime $p>C$ satisfies

$$
P_p>\frac12p(\log p)^{1/4},
\qquad
P_{2p}>p(\log p)^{1/4}.
$$

The print does not declare the base of the logarithm; the natural logarithm is the reading adopted here, consistent with the exponential $e^{(\log n)^{\lambda}}$ in equation (6) on p. 429. The assertion concerns sufficiently large primes, where the relevant cyclotomic values exceed one.

## Proof pointer and scope

The proof is in §4, pp. 431–432. The introduction identifies Baker's logarithmic estimates as an input. Neither that proof nor an explicit numerical threshold is verified here.

The bases are fixed; the index is prime or twice a prime. The bound is on a cyclotomic factor, not an arbitrary expression with unrelated exponents. A Collatz use would need to identify such a factor and a separate reason why its large prime divisor is prohibited. The existence of a large divisor alone is compatible with an ordinary orbit term.
