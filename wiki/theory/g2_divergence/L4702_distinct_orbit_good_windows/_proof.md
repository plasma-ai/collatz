---
name: theory/g2_divergence/L4702_distinct_orbit_good_windows/_proof
title: Distinct-state packing and multiplicative window counting
desc: A harmonic bound on odd states prime to three yields exponent one ninth; a telescoping product bounds the density of large window increments.
tags: []
sources: []
created: 2026-10-27T11:58:05Z
updated: 2026-10-27T11:58:05Z
---

# Distinct-state packing and multiplicative window counting

***

Use the notation of
[[theory/g2_divergence/L4702_distinct_orbit_good_windows/_index|L4702]].
The normalized coordinate satisfies

$$
\frac{n+S_L}{n}
=\prod_{\substack{t<L\\x_t\ {\rm odd}}}
\left(1+\frac1{3x_t}\right). \tag{1}
$$

Indeed x_L/P_L is unchanged at an even step and is multiplied by
1+1/(3x_t) at an odd step. This proves (1) inductively.

After the first odd step no state is divisible by three: an odd
step produces a ternary unit and division by two preserves that
property. Apart from the possibly exceptional first odd state, the
odd states in a distinct prefix form a set of distinct positive odd
integers prime to three. The kth such integer is at least 3(k-1)+1.
For k>=1 their reciprocal sum is consequently at most

$$1+\frac13 H_{k-1}.$$

The exceptional state contributes at most one more. If o_L>=1,
using log(1+u)<=u and H_m<=1+log(m) for m>=1, with the empty sum
handled separately, yields

$$
\log\frac{n+S_L}{n}
\le \frac79+\frac19\log(\max(1,o_L)).
$$

Since exp(7/9)<3, the stated bound follows. For o_L=0 the product
is empty, so n+S_L=n and the same conclusion holds. Also S_L>=0
and n>=1 give 1+S_L<=n+S_L.

Put V_j=1+S_(ell*r_j). The sequence V_j is nondecreasing, and
r_j is at most C beta^j for a constant depending only on beta,r_0.
If b_J counts the bad indices through J, then

$$
b_J\log R
\le \sum_{j=1}^J\log(V_j/V_{j-1})
=\log(V_J/V_0)
\le \frac J9\log\beta+O_{n,\ell,\beta,r_0}(1).
$$

Divide by J log R and take the upper limit. Repetition of a state
in a deterministic trajectory forces eventual periodicity, so an
orbit tending to infinity has distinct states and satisfies the
infinite hypothesis.

This also gives

$$
\log_2 x_L=o_L\log_2 3-L+O_n(\log(L+1)).
$$

Actual divergence therefore forces liminf o_L/L>=log_3 2.
This is not a strict density gap and does not prove convergence of S_L.

For comparison, after the first odd step of the five-map, odd states
avoid multiples of five. Their counting density is 2/5; the same
argument gives an upper bound C n max(1,L)^(2/25). Thus arithmetic
packing by itself does not separate three from five.
