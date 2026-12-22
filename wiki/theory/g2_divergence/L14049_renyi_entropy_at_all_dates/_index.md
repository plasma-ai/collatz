---
name: theory/g2_divergence/L14049_renyi_entropy_at_all_dates
desc: |
  The sharp entropy rate of one affine record holds at all
  dates and all orders simultaneously for most translations.
tags: []
sources: []
id: L14049
statement: |
  Use binary logs, g=1-(log 3)/2 and N=ceil(m/g). Start from
  floor(b+vU) for U uniform on [0,1), |v|<=2^m. Apply shortcut
  steps with at most q=o(m) nonzero scheduled integer additions
  in total. Let P_n record odd count and endpoint at date n.
  Fix coefficients and schedule before sampling. For p>1 set
  a=1-1/p, including a=1 at infinity. The supremum of H_p(P_n)
  equals max_{0<=s<=a} [s(m-n)+n(1-log(1+3^(-s)))]/a + o(m).
  At p=1 use (m-gn)_+ + o(m). For any fixed slope of magnitude
  in [2^(m-1),2^m], fractional intercept and schedule, vary the
  integer intercept over any 2^N consecutive integers. Outside
  an exponentially small fraction the errors are at most eps m
  simultaneously for all dates and orders for each fixed eps>0.
  The strict arrivals needed here use geometric means in
  (2,4), within the range of L14048.
  [map: shortcut T on integers]
status: proved
tier: 0
depends_on: [L13847, L14045, L14046, L14048]
created: 2026-12-17T11:05:19Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14049_renyi_entropy_at_all_dates

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14049_renyi_entropy_at_all_dates/_proof|_proof]]: Count inverse paths at fixed density and average power sums over translations.

***

## A record at any observation date

Use binary logs. Fix a nonnegative integer budget $q=o(m)$ as $m\to\infty$. Take $U$ uniform on $[0,1)$ and
$$
 y_0=\lfloor b+vU\rfloor,\qquad |v|\le 2^m,\qquad
 y_{i+1}=T(y_i)+c_i .
$$
Here $T(2z)=z$ and $T(2z+1)=3z+2$ on the integers. The schedule $(c_i)$ has integer entries of arbitrary magnitude and at most $q$ nonzero terms. Fix all choices before sampling. Let $P_n$ be the law of the number of odd departures before time $n$ together with $y_n$. Write $H_p$ for Rényi entropy, with the Shannon and minimum entropy conventions at one and infinity.

Put $g=1-(\log3)/2$. For $1<p\le\infty$ let $a=1-1/p$ and define
$$
 R_p(m,n)=\frac1a\max_{0\le s\le a}
 \{s(m-n)+n[1-\log(1+3^{-s})]\},\qquad R_1(m,n)=(m-gn)_+ .
$$
The supremum over coefficients and schedules is $R_p(m,n)+o(m)$ uniformly over all integer dates $n\ge0$ and orders $1\le p\le\infty$.

In fact, fix the schedule, the fractional part of $b$ and a slope with $2^{m-1}\le |v|\le 2^m$. Vary $\lfloor b\rfloor$ uniformly over any $2^{\lceil m/g\rceil}$ consecutive integers. For every fixed $\epsilon>0$,
$$
 \Pr_b\left\{\sup_{n\ge0,\ 1\le p\le\infty}|H_p(P_n)-R_p(m,n)|>\epsilon m\right\}
 \le 2^{-\Omega_\epsilon(m)}.
$$
The same rate is sharp if all inputs and trajectories must be positive. In that case take the translation block high enough to satisfy this restriction. The exceptional fraction gives no estimate for an individually specified translation.

## Roadmap

The exceptional set can include an individually prescribed
translation.
