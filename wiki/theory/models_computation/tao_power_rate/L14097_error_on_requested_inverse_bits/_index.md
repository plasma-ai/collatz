---
name: theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits
desc: |
  For the two fair offsets, the chance of any mistake on bits
  requested from the true past has order the expected number
  of requests divided by the smaller precision. One offset
  can be known exactly.
tags: []
sources: []
id: L14097
statement: |
  Take independent fair bits b_i, k_i=sum_(j<=i) b_j. Write
  Y,V for the real and ternary sums of b_i 3^(k_i-1)/2^i
  over i>=1. Observe floor(2^N Y) and V mod 3^Q. Either
  precision may be infinite, giving that coordinate exactly.
  Let U=min(N,Q) be a sufficiently large finite integer.
  At i=1,...,floor(U/2) request b_i by any fixed function
  of the true earlier bits. Answer from the observations
  and those bits, without seeing future requests. If D is
  the number requested, the least probability of any mistake
  is comparable to E[D]/U with absolute constants. The upper
  bound allows arbitrary real error at most 2^(-N). Without
  feedback the optimal probability of a mistake on the whole
  first m bits has order min(1,m/U) for every m>=1.
  [map: fair shortcut offsets]
status: proved
tier: 0
depends_on: [L13786, L13804, L14031]
created: 2026-12-18T04:21:45Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits/_proof|_proof]]: Reverse two affine trajectories at a random date.
The first merger charges distinct requests separately.
An entropy bound gives the other direction.

***

Take independent fair bits $b_i$, $k_i=\sum_{j=1}^i b_j$.
Write $Y,V$ for the real and ternary sums of
$$
                  \sum_{i\ge1} b_i3^{k_i-1}2^{-i}.
$$
Observe $\lfloor2^N Y\rfloor$ and $V\bmod3^Q$, with integer
precisions. An infinite precision gives the corresponding
coordinate exactly. Take $U=\min(N,Q)$ finite and sufficiently
large.

At each $i\le\lfloor U/2\rfloor$ a function of the true bits
before $i$ determines whether to request $b_i$. Answer using
the observations and the true bits before $i$, with no advance
notice of future requests. The functions are known and can vary
with the precisions. If $D$ counts the requests, then
$$
       \inf\Pr(\text{at least one wrong answer})\asymp
                        \mathbb E D/U .                         \tag{1}
$$
The constants are absolute. In particular, conditional on
**any** given string of $i-1$ earlier bits in this range,
the least probability of a wrong next bit has order $1/U$.
Take a single request on that string and divide by its probability.

Without any earlier bits supplied, the optimal probability
of any mistake in the first $m$ bits is comparable to
$\min(1,m/U)$ for all $m\ge1$. Both upper bounds allow any
real reading within $2^{-N}$ of $Y$, with the exceptional set
of histories chosen before perturbation. The lower bounds
use the displayed observations.

The mask cannot use the observations. For instance, requesting
only the first bit when $Y<1/2$ gives positive expected demand
and no error. Nor can the actual mask be given in advance.
Request the first bit and then request bit $i$ precisely when
$b_{i-1}=1$. Seeing all requests reveals every bit in range
except the last. Its error is $O(1/U)$ despite order $U$
expected requests.

## Roadmap

The result is for the joint fair law. It gives no lower bound
after prescribing a particular infinite ternary address.

## Inputs

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the real density bounds.
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|L13804]]
gives the affine merger estimates in its proof (4).
The strict rows in
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_index|L14031]]
give a uniform ternary lower bound before the half-count test.
