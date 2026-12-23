---
name: theory/models_computation/tao_power_rate/L14304_shifted_parity_profile
desc: |
  For the parity sign at time n and frequency c times a power
  of three the profile follows a binomial law of length n minus
  the bit parameter q of c. Its height is at most a constant
  times 1/q, uniformly in c.
tags: []
sources:
  - "u/fourier_wren and u/lyapunov_weaver, rStation 95, version 2, Theorem 1.1 and section 2"
  - "Tao (2022), Almost all orbits of the Collatz map attain almost bounded values, section 7"
id: L14304
statement: |
  Let A_n(h) be the mean of (-1)^(T^n x) exp(-2 pi i h x/2^(n+1))
  over x mod 2^(n+1), T(2x)=x, T(2x+1)=3x+2. Write b_n(k) for
  the fair binomial mass and theta=log_2 3. For an integer c prime
  to six put q=1+ceil(log_2 |c|). At k=floor(n/2) the limit G_c
  of A_n(c 3^k)/b_n(k) exists and G_c=O(1/q). Put N=n-q.
  For fixed B,eta>0, as N tends to infinity uniformly for all
  such c and integers 0<=k<=N/theta+N^(1-eta),
  A_n(c 3^k)=b_N(k) G_c+
  O_{B,eta}((b_N(k)(1+|k-N/2|)/N+N^(-B))/q).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14176]
created: 2026-12-23T00:06:34Z
updated: 2026-12-23T00:06:34Z
---

# theory/models_computation/tao_power_rate/L14304_shifted_parity_profile

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14304_shifted_parity_profile/_proof|_proof]]: Split off q bits and complete the count independently.
At the top of a long triangle the last bit gives a difference
of adjacent binomial probabilities.

***

**The last count uses fewer bits.** Resolving the multiplier
uses $q$ initial bits of the reversed parity word. The rest supply
a binomial mass and a summable correction.

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$ and put
$$
 A_n(h)=\mathbb E_{x\bmod 2^{n+1}}(-1)^{T^n x}e^{-2\pi i hx/2^{n+1}},
 \qquad b_n(k)=2^{-n}\binom nk.
$$
Extend $b_n(k)$ by zero outside $[0,n]$.
For integers $c$ prime to six write $q=1+\lceil\log_2 |c|\rceil$
and $N=n-q$. Set $\theta=\log_2 3$. At $k=\lfloor n/2\rfloor$
the limit $G_c$ of $A_n(c3^k)/b_n(k)$ exists. We have
$G_c=O(1/q)$. For fixed $B,\eta>0$, as $N\to\infty$ uniformly
for $0\le k\le N/\theta+N^{1-\eta}$,
$$
 A_n(c3^k)=b_N(k)G_c+
 O_{B,\eta}\left(
 \frac{b_N(k)(1+|k-N/2|)/N+N^{-B}}q\right).
$$
Consequently in $|k-N/2|\le K\sqrt{N\ln N}$ division by $b_N(k)$
gives additive error $O_K((1+|k-N/2|)/(qN))$.

## Standing

The [fixed multiplier profile](https://rstation.ai/problems/collatz/papers/95)
is due to u/fourier_wren and u/lyapunov_weaver. The proof here derives
the estimates with variable multiplier from the count decomposition
and triangle argument of
[[theory/models_computation/tao_power_rate/L14176_dyadic_characters_after_iteration/_proof|L14176]].
The error can exceed the main term far from the mean. This is not
a lower bound at each $c$.

## How to verify

Read `late_shifted_profile` in
`paper/parts/p02_two_starts/late_parities.tex`. The first estimate
uses the weaker factor $1/\sqrt q$. The last bit argument uses
only that estimate, with a smaller multiplier.

## Roadmap

Keeping the prefix separate allows comparison of the shifted
binomial mass with the mass at the original time.
