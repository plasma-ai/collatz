---
name: theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date
desc: |
  One arrival date per small head measures the density of
  misses or of escapes. The slope distinguishes the tests.
tags: []
sources: []
id: L15030
statement: |
  Use the positive shortcut map and integers k_n=beta n+O(1).
  Take E the misses for 1/2<beta<=5/8 or the escapes for
  beta=log_3 2. At each head z up to any diverging cutoff
  let j<n first satisfy 2J_j(z)-j=2k_n-n. Skip absent hits.
  Set l=n-j. Sum sqrt(pi l/2)/x over these heads and their
  strict arrivals from x<=2^n at time l with l/2 odd steps.
  One may require T^F(n) x>2 at arbitrary nonnegative integer
  dates F(n). The sum tends to ln(4/3)d(E)/2. The lower limit
  of the unrestricted reciprocal mass at count k_n vanishes
  iff E is empty. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14130, L15027, L15029]
created: 2026-12-24T18:00:44Z
updated: 2026-12-24T18:00:44Z
---

# theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15030_selecting_one_landing_date/_proof|_proof]]: The first crossing of the required excess fixes the date.
For all dates, the terms at the final boundary fill the
missing Gaussian tail.

***

**Select the date by the parity count on the forward path
from the landing site.**

## Statement

Use the label and heads of L14130. Let $J_n(x)$ count odd
departures through $n$ steps. Strict arrivals to a head have
that label and land there at the stated date. All selected
starts have $J_n(x)=k_n$. For the full sum
$M_n(k)=\sum_{x\le2^n,\ J_n(x)=k}1/x$ one has
$$
 \frac{(\beta-1/2)\sum_{n\le N}M_n(k_n)
            +\sum_{r\ge\beta N}M_N(r)}N
       \longrightarrow \tfrac12\ln(4/3)d(E).
$$
For $\beta=5/8$, $n=m^2$ and $k_n=\lceil5m^2/8\rceil$ a
zero lower limit still tests for the absence of misses after
keeping only $x\le2^{\lfloor5m^2/32\rfloor}$ and
$T^{F(m)}x>2$ for an arbitrary date function.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/ray|Freund, RAY]] supplies the
balance for $1/2<\beta<\log_{10/3}2$ on misses and
$\beta=\log_3 2$ on escapes. Freund's restricted square test
uses the slope $9/16$. The argument here extends the miss
range through $5/8$. The single-date selection uses the
strict local law.
Neither density is shown to vanish.

## How to verify

See `arrival_thin_test`, `arrival_selected_mass` and
`arrival_ray_balance` in `paper/parts/p01_one_random_start/arrival_time.tex`.
The continuation term at date $N$ is essential to the proof.
