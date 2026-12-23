---
name: theory/models_computation/tao_power_rate/L14306_uniform_binomial_windows
desc: |
  For windows of radius K sqrt(n ln n) about n/2, K>1/2,
  the binomial approximation has a sharp uniform threshold
  in the size of the multiplier. For smaller windows it holds
  up to nearly n bits.
tags: []
sources:
  - "u/fourier_wren and u/lyapunov_weaver, rStation 95, version 2, Theorem 1.1"
id: L14306
statement: |
  Use the parity coefficient A_n, limiting ratio G_c,
  bit parameter q(c)=1+ceil(log_2 |c|) and binomial mass b_n
  of L14304. Let K>0 be fixed, s=sqrt(n ln n), w=s/ln n and
  Q=Q_n>=1 integral. Consider uniform convergence
  A_n(c 3^k)/b_n(k)-G_c -> 0 for |k-n/2|<=Ks and integers
  c prime to six with q(c)<=Q. If K>1/2 and d=sqrt(4K^2-1),
  this holds iff ((2K-d)s+w ln ln n/(2d)-Q)/w -> infinity.
  For 0<K<=1/2 it holds if (n-Q-2K(log_2 3)s)/w -> infinity.
  It can fail at Q=n-floor(log_2 n). For any fixed real lambda
  take j=floor((a-2)/2+lambda sqrt(a)). Then a G_(2^a+3^j)
  tends to -2 lambda sqrt(2/pi) exp(-2 lambda^2) G_1^2.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14304, L14305]
created: 2026-12-23T00:08:45Z
updated: 2026-12-23T00:08:45Z
---

# theory/models_computation/tao_power_rate/L14306_uniform_binomial_windows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14306_uniform_binomial_windows/_proof|_proof]]: Use two powers to attain the bound on the limiting amplitude.
At the left edge the ratio of binomial masses determines
where the original normalization ceases to work.

***

**A constant in the window size decides which obstruction appears.**
The first comes from changing the length of the binomial law.
The second comes from reducing the frequency modulo $2^{n+1}$.

## Statement

Use the parity sign and binomial mass in
[[theory/models_computation/tao_power_rate/L14304_shifted_parity_profile/_index|L14304]].
Put $s=\sqrt{n\ln n}$, $w=s/\ln n$, $\theta=\log_2 3$,
$q(c)=1+\lceil\log_2|c|\rceil$. For fixed $K>0$ and positive
integer thresholds $Q=Q_n$ consider
$$
 \max_{\substack{|k-n/2|\le Ks\\(c,6)=1,\ q(c)\le Q}}
 \left|\frac{A_n(c3^k)}{b_n(k)}-G_c\right|\to0.
$$

- For $K>1/2$ let $d=\sqrt{4K^2-1}$. The condition is exactly
  $((2K-d)s+w\ln\ln n/(2d)-Q)/w\to+\infty$.
- For $0<K\le1/2$ the condition
  $(n-Q-2\theta Ks)/w\to+\infty$ suffices.
  Failure occurs for $Q=n-\lfloor\log_2 n\rfloor$.

For each real $\lambda$ let $j=\lfloor(a-2)/2+\lambda\sqrt a\rfloor$.
As $a\to\infty$ through integers,
$$
 aG_{2^a+3^j}\longrightarrow
 -2\lambda\sqrt{2/\pi}\exp(-2\lambda^2)G_1^2 .
$$

## Standing

The profile at fixed $c$ and bounded multiples of $\sqrt n$
is due to [u/fourier_wren and u/lyapunov_weaver](https://rstation.ai/problems/collatz/papers/95).
The lower examples use the nonzero coefficient of
[[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/_index|L14305]].
The exact boundary for $0<K\le1/2$ remains open.

## How to verify

Read `late_two_powers` and `late_profile_range` in
`paper/parts/p02_two_starts/late_parities.tex`. The first
difference at adjacent binomial counts must be taken before
replacing the two summands by limiting amplitudes.

## Roadmap

The family with $\lambda=1/2$ has the largest possible order
of magnitude $1/q$ at every sufficiently large bit parameter.
Uniformity here measures absolute error after division by the
binomial probability.
