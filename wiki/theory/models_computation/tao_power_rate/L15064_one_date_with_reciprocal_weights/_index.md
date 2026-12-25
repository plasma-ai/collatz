---
name: theory/models_computation/tao_power_rate/L15064_one_date_with_reciprocal_weights
desc: |
  A logarithmic average over starts at one date keeps the
  actual escaping paths. A parity sign detects any failure
  of the Collatz conjecture.
tags: []
sources: []
id: L15064
statement: |
  Use the observation and model notation of L15063. For x
  through 2^(beta t) with mass 1/(tx), the model has fair
  part (beta-gamma)_+ ln 2 times U and orbit part kappa/t
  times each density on its last min(t,floor(beta t/gamma))
  observations before t, kappa=gamma ln 2. Half the first
  norm error is ln 2 times E min((beta-gamma)_+,K(W)/t)
  plus o(1) as t grows, uniformly for bounded beta>=0 and
  all h,m.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15063]
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# theory/models_computation/tao_power_rate/L15064_one_date_with_reciprocal_weights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15064_one_date_with_reciprocal_weights/_proof|_proof]]: Integrate the interval laws with the same separating set.
Evaluate the visit weights by a Gaussian substitution.
Apply the multiplier bound on each orbit.

***

**The error of the model has an exact leading term for all
word lengths and moduli.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$, the observation $O$, the word
$W$, its precision $K(W)$, the law $\mathcal U$ and the
component notation of [[theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_index|L15063]]. Let $\kappa=\gamma\ln2$,
$l=\lceil t(1-\beta/\gamma)_+\rceil$. Put
$$
 A_\beta=\frac1t\sum_{1\le x\le2^{\beta t}}
                       \frac{\delta_{O(T^t x)}}x,\qquad
 R_\beta=(\beta-\gamma)_+(\ln2)\mathcal U+
       \frac{\kappa}t\sum_C d_C\sum_{i=l}^{t-1}\delta_{O(T^i u_C)} .
$$
Uniformly in bounded $\beta\ge0$ and all observations,
$$
 \tfrac12\|A_\beta-R_\beta\|_1
    =(\ln2)\mathbb E\min\{(\beta-\gamma)_+,K(W)/t\}+o(1).
$$

## What it says

Let $\rho$ denote the density reaching one. The sum
$$
 L_t=\frac1t\sum_{x\le2^t}\frac{(-1)^{T^t x}}x
$$
tends to zero if $\rho=1$, and in general
$\limsup L_t\le-\kappa(2\log_{10/3}2-1)(1-\rho)$.
Each component has positive density by L14158, applied at
a site prime to three. The sum of all densities is one by
`landing_law` (e). Thus a nonnegative
upper limit suffices for all starts to reach one.

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/one_date|Freund's law]]
gives the future word with $h=o(t)$, $\beta=1+h/t$ and
modulus one. The sign criterion is his. The full formula
allows arbitrary precision and a variable cutoff.

## How to verify

See `terminal_logarithmic` and `terminal_sign` in
`paper/parts/p04_backward_tree/inverse_mass.tex`.
In L15063 the separating set uses $t,h,m$ alone.
This is what permits integration in first norm.

## Roadmap

To use equal weights up to one cutoff, keep the phase of
each escaping orbit in the arrival profile.
