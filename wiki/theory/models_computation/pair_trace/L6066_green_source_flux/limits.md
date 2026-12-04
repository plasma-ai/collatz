---
name: theory/models_computation/pair_trace/L6066_green_source_flux/limits
desc: "Actual return counterexamples and the exact full-conductor integer-entry correction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:36:44Z
---

# theory/models_computation/pair_trace/L6066_green_source_flux/limits

***

Use the notation of [_proof.md](_proof.md). Two proposed boundary
contractions fail on actual positive integers. For m=16j+3, j>=1,
the word 1100 has successive values m,(3m+1)/2,(9m+5)/4,
(9m+5)/8,(9m+5)/16. At cutoff B=m its three interior values exceed B
and the last is below B. Its complete guard is 16x-5=9m. Its
normalized mass (9m/(9m+5))^s tends to one, refuting a uniform
strict loss per returning excursion.

For m=8j+3, j>=1, cutoff B=floor(4m/3), the word 110 first exits
at its first step and returns at its third. The guard is 8x-5=9m and
the raw clock is 9/8>1. This refutes a pointwise raw-clock return rule,
not a cumulative signed estimate.

For m_k=2^k-1, k>=2, the word 1^k first crosses B_k=3^k-2 at
endpoint 3^k-1. Its normalized mass is
[(1-2^(-k))/(1-3^(-k))]^s, tending to one. Thus U_B cannot be
O(B^(-delta)) for delta>theta*log(2)/log(3). Independently, its
defining source tail gives U_B>=(B+1)^(1-theta)/(theta-1), so every
delta>theta-1 is impossible as well. Neither lower bound supplies
an upper rate at the remaining exponents. Original 27 has positive exit mass greater than .854
at s=2,B=4615, using its time-45 head to 4616; at B=4616 its finite
component reaches a cycle and its exit mass is zero.

## The exact integer-entry correction

Let a=0. For a word w of length t, count P and carry C_w, let m_w
be its unique realizer in {1,...,2^t}, and x_w=(p^P m_w+C_w)/2^t.
All positive realizers are m_w+k2^t, k>=0, with endpoints x_w+k p^P.
Therefore

```text
N_w(B)=max(0,1+floor((B-x_w)/p^P)).
```

The entire source guard is used. The shifted realizer m_w-2^t is
nonpositive, and strictly negative when P>0. Nonpositive integers
are invariant, and negative integers cannot reach zero. Consequently
1<=x_w<p^P for P>0; the all-even endpoint is 1. Thus
abs(N_w(B)-B/p^P)<1. With S_t(B)=sum_(x<=B)K_s^t 1(x),

```text
S_t(B)=B*m_p(s)^t+R_t(B),
m_p(s)=2^(-s)(1+p^(s-1)),
R_t(B)=sum_(|w|=t)(p^P/2^t)^s[N_w(B)-B/p^P],
|R_t(B)|<=q_p(s)^t,  q_p(s)=2^(-s)(1+p^s).
```

For p=3 and 1<s<2 the Haar main term is summable, but the displayed
absolute errors are not. More precisely q_3(s)>(3/2)^s. A fixed source
m first exits a sufficiently large height B at a time tau satisfying
B<x_tau<=(m+1)(3/2)^tau-1. Thus the absolute error allowance at a
depth including this head grows at least as (B/(m+1))^eta with
eta=log(q_3(s))/log(3/2)>s. Choosing depth to keep that allowance
subcritical eventually omits the same source's exit head.

This diagnoses an inadequate depth-grouped upper bound, not a lower
bound on the true signed error.
[[theory/models_computation/pair_trace/L6070_deep_occupation_split/_index|L6070 sums by odd count instead]]: every shallow-conductor error is
bounded by O(B^kappa), kappa<1, while the remaining deep contribution
is a positive actual-source occupation sum. Its uniform bound remains
open. L6070's consumer_strength.md also proves, conditionally on a
linear Green sum, the first-exit rate U_B=O(B^(1-s)) at a=0.
The literal Haar constant
is refuted by [[theory/models_computation/pair_trace/L6068_haar_mean_transfer/_index|L6068's exact finite lower sum]]; an arbitrary larger constant is not refuted.
