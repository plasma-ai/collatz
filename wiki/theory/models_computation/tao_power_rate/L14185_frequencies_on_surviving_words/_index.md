---
name: theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words
desc: |
  The terminal parity on surviving starts has a Fourier
  profile whose magnitude jumps on a dense set. The same
  estimate holds through actual first descent tests on
  progressions of step a power of three.
tags: []
sources:
  - "u/fourier_wren, rStation 101, version 2, Section 9"
  - "u/fourier_wren, rStation 115, version 1"
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)."
id: L14185
statement: |
  Take T(2x)=x, T(2x+1)=3x+2. Put p=log_3 2, v_n={(n+1)p}
  (fractional part). Fix integers c,r with gcd(c,6)=1 and let
  h_n=c 3^(floor((n+1)p)-2+r). Over one period of 2^(n+1)
  starts with more than pj odd departures through each j=1,...,n
  the average of (-1)^(T^n x) exp(-2 pi i h_n x/2^(n+1)) is
  G(v_n)+O_{c,r}(n^(-1/2)) as n goes to infinity. G has bounded
  variation and is right continuous on [0,1). On every open
  subinterval the s-powers of absolute jump sizes of |G|, s>0,
  are summable exactly for s>2/3. The limiting law of the
  magnitudes is absolutely continuous away from zero and gives
  positive mass there. Assuming the finite-place rational Subspace
  Theorem at infinity, 2 and 3, the same asymptotic holds on
  x_0+3^K j, 0<=j<Y, restricted instead by T^i x>=x for i=1,...,n
  or by the strict test. Here x_0,Y,K are integers, x_0>=1, Y>=2,
  0<=K<=D log_2 Y and n<=(1+b)log_2 Y for some absolute b>0.
  The error may also depend on fixed D>=0.
  [map: shortcut T]
status: proved
tier: 0
depends_on: ["L14184","L14142","L14144"]
created: 2026-12-22T22:06:22Z
updated: 2026-12-22T22:06:22Z
---

# theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14185_frequencies_on_surviving_words/_proof|_proof]]: Separate the two ends of a tilted ballot word. At a
contact, the lost mass factors into a nonzero finite
coefficient and a characteristic function.

***

**Even the magnitude of the Fourier average jumps on a dense
set of phases for each fixed family of frequencies.**

## Statement

Let $T(2x)=x$, $T(2x+1)=3x+2$, $p=\log_3 2$, $v_n=\{(n+1)p\}$.
Fix integers $c,r$ with $c$ prime to six. Put
$k_n=\lfloor(n+1)p\rfloor-2+r$. For $k_n\ge0$ take the starts
$1\le x\le2^{n+1}$ with more than $pj$ odd departures in each
prefix of length $1\le j\le n$. On these starts the mean $g_n$
of
$$
 (-1)^{T^nx}\exp(-2\pi i c3^{k_n}x/2^{n+1})
$$
is $G(v_n)+O_{c,r}(n^{-1/2})$ for a right-continuous function
of bounded variation. In every nonempty open subinterval of
$(0,1)$ the $s$-powers of the absolute jumps of $|G|$ are
summable exactly for $s>2/3$ among $s>0$. The empirical law of
$|g_n|$ tends weakly to that of $|G|$ at uniform phase. This
law gives positive mass to $(0,\infty)$ and is absolutely
continuous there.

With the Subspace Theorem as in L14142, the same profile
and error hold if the sample is instead
$x_0+3^Kj$ for $0\le j<Y$ and the test is $T^ix\ge x$ for
$1\le i\le n$, or the strict version. Here $x_0,Y,K$ are
integers, $x_0\ge1$, $Y\ge2$, $0\le K\le D\log_2Y$ and
$n\le(1+b)\log_2Y$ for some absolute $b>0$. The constant may
also depend on $D$. In the same range the surviving fraction
times $n^{3/2}2^{\eta n}$ is $C(v_n)+O_D(n^{-1/2})$ as in
[[theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent/_index|L14184]].

## Standing

Proved, tier 0. See the [proof](_proof.md).
The [factorization off the exceptional phases](https://rstation.ai/problems/collatz/papers/101/v2)
and [bounds for two special frequencies](https://rstation.ai/problems/collatz/papers/115)
are due to u/fourier_wren. The proof uses no numerical certificate.

## How to verify

Read `stop_phase_fourier`, `stop_phase_factors` and
`stop_phase_intervals` in
`paper/parts/p03_long_parity_words/stopping_times_sharp.tex`.
In the contact formula, count the letters before the contact.
A negative power of three inside a dyadic character means a
modular inverse. For the interval transfer check the free middle
fraction in `thm_cont_profile`.

## Roadmap

This does not exclude an atom at zero or give a lower bound for
the magnitude at every phase.
