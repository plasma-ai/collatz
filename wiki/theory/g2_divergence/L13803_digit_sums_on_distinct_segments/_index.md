---
name: theory/g2_divergence/L13803_digit_sums_on_distinct_segments
desc: |
  On every segment of N distinct states the sum of about
  1.1 log_B N leading digits has a Gaussian limit. Use
  base three at shortcut steps or base two at odd returns.
tags: []
sources: []
id: L13803
statement: |
  Take any N consecutive pairwise distinct sites x_i of
  the positive shortcut map T with B=3, or of the positive
  odd Syracuse map S with B=2. Select i uniformly. Write
  L=log_2 N, n=floor(log_B R), R=N^(11/10). One may
  increase R up to the lesser of N^15 and the power mean
  of order -10/11 of the N sites. Use digits d_j(i)
  after the leading base B digit, padded with zeros. For any
  fixed real g of mean zero and variance one on the uniform
  digits, the interpolated process of partial sums of
  g(d_j(i)) through tn, divided by sqrt(n), converges in law
  on C[0,1] to standard Brownian motion. The sum of the n
  leading digits including the first, centered at n(B-1)/2
  and divided by sqrt(n(B^2-1)/12), has a standard normal
  limit. After omitting ceil(L^(1/3)) at each end of 1,...,n,
  any at most L^(1/20) specified positions have joint law
  within O(2^(-c L^(3/50))) of independent uniform digits in
  total variation for some absolute c>0. These conclusions
  hold for every choice of segments as N tends to infinity.
  For a full lap of a cycle with log(max x_i/min x_i)
  of order o(sqrt(L)), the normal limit holds for the
  entire digit sum with the site's own length in place of n.
  Use the finite-place rational Subspace Theorem.
  [map: shortcut T and odd Syracuse]
status: proved
tier: 0
depends_on: [L328, L13799]
created: 2026-12-12T17:05:04Z
updated: 2026-12-12T17:05:04Z
---

# theory/g2_divergence/L13803_digit_sums_on_distinct_segments

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13803_digit_sums_on_distinct_segments/_proof|_proof]]: Difference the exponential sums in time with a choice of
  shifts adapted to each frequency. The negative moment of
  the sites bounds the accumulated phase error.

***

**Choose one site uniformly from a segment of distinct
states. Its leading digits have a normal sum law even
when the starting point is prescribed.**

## Statement

Use either convention.

- In base $B=3$ take $x_i=T^ix$ for a positive integer $x$
  with $T(2y)=y$, $T(2y+1)=3y+2$.
- In base $B=2$ take $x_i=S^ix$ for a positive odd $x$,
  with $Sy$ the odd part of $3y+1$.

Assume the $N$ sites with $0\le i<N$ are pairwise distinct.
Put
$$
 L=\log_2 N,\quad R=N^{11/10},\quad
 r_i=\{\log_B x_i\},\quad m_i=B^{r_i}.
$$
One may increase $R$ up to
$$
  \min\left(N^{15},
        \left(\frac1N\sum_{i<N}x_i^{-10/11}\right)^{-11/10}\right).
$$
Use $n=\lfloor\log_B R\rfloor$ for the chosen $R$.
Define the digits after the leading digit by padding with zeros.
$$
             m_i=\lfloor m_i\rfloor+\sum_{j\ge1}d_j(i) B^{-j}.
$$
Choose $i$ uniformly. For any fixed real $g$ of mean zero
and variance one under the uniform law on $\{0,\ldots,B-1\}$,
$$
 \left(\frac1{\sqrt n}\sum_{1\le j\le tn}g(d_j(i))\right)_
          {0\le t\le1}
       \ \Longrightarrow\ \text{standard Brownian motion}.      \tag{1}
$$
Use linear interpolation at the grid $t=k/n$ and the uniform
topology on continuous paths. Thus for the sum $U$ of the
first $n$ digits **including** the leading digit,
$$
              \frac{U-n(B-1)/2}{\sqrt{n(B^2-1)/12}}
                    \ \Longrightarrow\ \mathcal N(0,1).
$$
Omit $\lceil L^{1/3}\rceil$ positions at each end of
$1,\ldots,n$. On any selection of at most $L^{1/20}$ of
the remaining positions, the total variation distance from
independent uniform digits is $O(2^{-c L^{3/50}})$ for an
absolute $c>0$. Equation (8) in the proof allows a time
interval and a linear phase in the time index.

These assertions hold for every choice of segments as
$N\to\infty$. The constants are ineffective.

On a full lap of a cycle for which
$\log(\max_i x_i/\min_i x_i)=o(\sqrt L)$ the normal limit
also holds for the entire digit sum, with the number of
digits of the chosen site in place of $n$ in the centering
and scaling. This includes any bounded ratio.

## Comparison

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]]
studies the odd count for a random start.
[[theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/_index|L13802]]
counts leading trits at a fixed time over many starts.
Here the segment can be chosen arbitrarily. The random
index selects a site on that segment, and the process
parameter moves along the digits of that one site.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
bounds the distance from a rational rotation on both clocks.
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]]
bounds the sum of the powers $x_i^{-10/11}$, using the
finite-place rational Subspace Theorem.

**Scope.** The statement concerns neither independence
between sites nor the distribution of the least significant
digits. It applies to a single lap of a cycle and to finite
segments of an escaping orbit if such examples exist.
It does not exclude either type of exception.

## How to verify

Check the moment bound on the odd clock. In (6) charge
each individual phase error at most $h$ times and retain
the truncation at one. Track both the decrease in log
frequency and the loss from square roots. In the last
step check that cancellation between digit frequencies
cannot create a small nonzero frequency.

## Roadmap

- [x] Control the digit sum along every distinct segment.
- [x] Bound the joint error on growing sets of digits.
- [ ] Independent adversarial verification for tier 1.
- [ ] Relate the digit law to restrictions on least significant digits.
