---
name: theory/models_computation/tao_power_rate/L14317_entropy_at_the_harmonic_cutoff
desc: |
  With reciprocal input weights up to exp(cn + xi sqrt(n)), the
  entropy of the endpoint at time n, corrected for returns, equals
  ln n plus the component entropy and a Gaussian term up to o(1).
  Inputs whose first tilted minimum falls after date n have vanishing
  probability under reciprocal sampling but contribute a positive
  constant to endpoint entropy.
tags: []
sources: []
id: L14317
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and Shannon
  entropy H in nats. Let p be the natural densities of components
  under intersection of forward orbits, allowing unequal dates.
  Set c=ln(4/3)/2, sigma=ln(3)/2. Fix real xi. For integers n
  tending to infinity sample X proportionally to 1/x through
  floor(exp(cn+xi sqrt(n))). Put Y=T^n X, L_n(y)=sum_(0<=j<n)
  [T^j y=y] and F_n(W)=H(W)+E ln L_n(W). Let Z have the limiting
  law for uniform starts through R as R tends to infinity of the
  site at the earliest minimum of 2^(i/128) T^i x over i>=0.
  Independently draw J uniformly on 0,...,n-1. Put
  D_n=F_n(T^J Z)-ln n-H(p). Then H(p)<infinity, D_n>=0 and D_n
  tends to zero. For standard normal G and u_+=max(u,0) put
  A(xi)=E[(xi+sigma G)_+^2]/(2c). Then
  F_n(Y)=ln n+H(p)+A(xi)+D_n+O_xi(n^(-1/4)(ln n)^2).
  If B is the event that the earliest tilted minimum for X is
  after n, then Pr(B)=O_xi(n^(-1/2)) and Pr(B) H(Y given B)
  tends to A(xi). All positive starts reach one iff there are
  probability vectors q_n on the endpoint sets with
  liminf_n E ln(L_n(Y)/(n q_n(Y)))<=A(xi).
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13778, L14006, L14031]
created: 2026-12-23T00:37:16Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14317_entropy_at_the_harmonic_cutoff

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14317_entropy_at_the_harmonic_cutoff/_proof|_proof]]: Count strict arrivals before truncating the inputs. At a late
minimum the Gaussian tail controls the remaining time. A second
cut through the observation date converts that time into entropy.

***

**The inputs still short of their first tilted minimum have
vanishing probability but contribute a positive constant to
endpoint entropy.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Two inputs
belong to the same component when their forward orbits meet,
possibly at different dates. Let $p=(p_C)$ be the vector of
natural densities of these components. Use entropy in nats and put
$$
 c=\tfrac12\ln(4/3),\qquad \sigma=\tfrac12\ln 3,\qquad
 A(\xi)=\frac{\mathbb E[(\xi+\sigma G)_+^2]}{2c},
$$
where $G$ is standard normal and $u_+=\max(u,0)$.

Fix $\xi\in\mathbb R$. For positive integers $n$ tending to
infinity, put $M=\lfloor\exp(cn+\xi\sqrt n)\rfloor$. Draw $X$
on $1,\ldots,M$ with probabilities proportional to $1/x$.
Let $Y=T^n X$. For any random variable $W$ taking positive
integer values put
$$
 L_n(y)=\sum_{0\le j<n}[T^j y=y],\qquad
 F_n(W)=H(W)+\mathbb E\ln L_n(W).
$$
The count includes date zero. Off cycles it is one. On a cycle of
least shortcut period $\ell$ it is $\lceil n/\ell\rceil$.

Let $h(x)$ be the earliest date minimizing $2^{i/128}T^i x$
over $i\ge0$ and let $P(x)=T^{h(x)}x$. Take $Z$ with the limiting
law $\pi$ of $P(x)$ for uniform $1\le x\le R$ as $R\to\infty$.
Independently of $Z$ take $J$ uniform on $0,\ldots,n-1$.
Then $H(p)<\infty$ and
$$
 D_n=F_n(T^J Z)-\ln n-H(p)\ge0,\qquad D_n\longrightarrow0 .
$$
The corrected endpoint entropy satisfies
$$
 F_n(Y)=\ln n+H(p)+A(\xi)+D_n
                 +O_\xi\big(n^{-1/4}(\ln n)^2\big).             \tag{1}
$$
For $B=\{h(X)>n\}$,
$$
 \Pr(B)=O_\xi(n^{-1/2}),\qquad
 \Pr(B)H(Y\mid B)\longrightarrow A(\xi).                       \tag{2}
$$
A weighted conditional entropy is zero when the event has
probability zero.

Every positive start reaches one if and only if there are
probability vectors $q_n$ on the finite endpoint sets such that
$$
       \liminf_{n\to\infty}\mathbb E\ln
              \frac{L_n(Y)}{n q_n(Y)}\le A(\xi).               \tag{3}
$$
A zero in the denominator gives infinite loss.

## What it says

Given the endpoint, append a uniform index from $1$ through
$L_n(Y)$. The joint entropy is $F_n(Y)$. This counts the time
spent on repeated visits even when there are few distinct sites.
The term $\ln n$ accounts for a uniform choice of date.
At $\xi=0$ the contribution from (2) is $(\ln 3)^2/(16c)$,
even if all starts reach one. Subtracting both contributions
leaves a limit of $H(p)$.

## What it does not give

The rate in (1) gives a lower bound after omitting $D_n$.
There is no rate here for $D_n$ or for meetings within a component.
The argument fixes $\xi$ and supplies no upper estimate proving (3).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (1)]]
gives a total variation comparison at $\xi=0$. Its proof can
discard the upper range of inputs that matters in (2).
[[theory/models_computation/tao_power_rate/L13902_powers_of_endpoint_weights/_index|L13902]]
uses the same return count on all inputs and subtracts a zeta
function to recover component entropy.
[[theory/models_computation/tao_power_rate/L14084_endpoint_information_and_moving_powers/_index|L14084]]
gives a Gaussian profile on one multiplicative interval.
Here the input ranges from one to the moving cutoff, with all
contributions to each endpoint pooled before taking entropy.
[[theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_index|L13825]]
instead measures a component label after deleting edges at a
height cutoff.

**The search behind this comparison.** Searches of the ledger,
theory, research and library cards for “harmonic cutoff”,
“harmonic endpoint”, “component entropy”, “entropy of the endpoint”
and the formula $L_n(y)$ led to these comparisons. They concern
the corpus only. No literature search or priority claim is made.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from working notes on the harmonic input cutoff. Two Astra
readers independent of the writer and the card author separately
examined the argument, including the finite minimum and the
one-sided error bound. The card author derived (1) to (3) from
the inputs below, bounding the positive arrival sums before
expanding their signed coefficients. The cited inputs are used
at tier 0 without rederiving them. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give the law $\pi$, its support and mass bounds, and the natural
densities of invariant sets.
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031, proof Section 1]]
gives the convolution for strict integer arrivals at fixed
duration and odd count with an absolute tail bound.
[[theory/g2_divergence/L14006_first_entry_clocks/_index|L14006, proof Section 1 and (6)]]
covers even and periodic terminals and identifies the coefficient
sum at each global minimum site.

## How to verify

In the [proof](_proof.md), check the two thresholds in (8) and
the factor $c$ in the integral in (10). Verify that the independent
date ranges through $n-1$ and that the visit bound includes a
partial cycle. In Section 4 check the prefix weight at a fixed
duration and the strict suffix from the finite minimum to the
global minimum.
The argument requires no numerical search.

## Roadmap

For (3) it would suffice to bound the expected loss along one
subsequence for a specified family of endpoint laws. The
[[research/models_computation/tao_power_rate/meeting_time_densities|comparison by meeting times]]
instead separates the densities entering cycles by least period.
