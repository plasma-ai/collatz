---
name: theory/models_computation/tao_power_rate/L15084_a_fully_ordered_suffix/_proof
desc: |
  Condition on the total count. Each suffix has a
  specified probability under the reference law. Count
  how many the tree can support.
tags: []
sources: []
created: 2026-12-25T03:00:54Z
updated: 2026-12-25T03:00:54Z
---

# theory/models_computation/tao_power_rate/L15084_a_fully_ordered_suffix/_proof

***

For [[theory/models_computation/tao_power_rate/L15084_a_fully_ordered_suffix/_index|L15084]]
## Count supported suffixes

By the central expansion in L15077 there are at most
$C\binom Hj 3^{-j}$ words in the tree. Each suffix
leaving $i$ ones before the cut has reference mass
$\binom mi/\binom Hj$. For $x=j/H$,
$$
 \ln\binom mi\le m S(x)+S'(x)(i-mx)
$$
by the binomial bound and concavity. At $m=0$ use
$\binom00=1$. The reference mass of supported suffixes
with right side $\le j\ln3-L$ is at most $Ce^{-L}$.
If $m/H\le\alpha-\epsilon$, take $L$ a small positive
multiple of $H$. Under the reference law the complement
of the test has exponentially small probability by
the hypergeometric bound for $i-mx$. This gives the
first claim.

## The transition

Take $L=H^{1/4}$. The reference mean and variance of
$i$ are $mx$ and $x(1-x)mN/(H-1)$. Also
$$
 (j\ln3-mS(x))/\sqrt H\to(1-\alpha)\delta\ln3-\beta S(p)
$$
since $S'(p)=\ln3$. The hypergeometric central limit
theorem gives the claimed probability for the test.
The supported share of this probability tends to zero,
so the reference measure outside the tree support
gives the stated lower bound.
