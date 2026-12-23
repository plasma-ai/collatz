---
name: theory/models_computation/tao_power_rate/L14305_the_first_multiplier
desc: |
  In the convention with a negative Fourier exponent,
  the first limiting parity coefficient has real part
  below -0.002 and imaginary part below -0.265.
tags: []
sources:
  - "Benjamin Whitesides, Synchronous mergers, exact-order root pinches, almost-Mersenne density-1 contraction, and nonvanishing Fourier peaks for Mersenne Collatz orbits, version 4, Theorem 1a, DOI 10.5281/zenodo.24659333"
id: L14305
statement: |
  For the shortcut T given by T(2x)=x, T(2x+1)=3x+2,
  let k=floor(n/2). Divide the mean over x modulo 2^(n+1)
  of (-1)^(T^n x) exp(-2 pi i 3^k x/2^(n+1)) by
  2^(-n) binom(n,k). Its limit G_1 has Re G_1 < -0.002,
  Im G_1 < -0.265 and |G_1| > 1/4. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14304]
created: 2026-12-23T00:07:32Z
updated: 2026-12-23T00:16:34Z
---

# theory/models_computation/tao_power_rate/L14305_the_first_multiplier

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/_proof|_proof]]: A quadratic majorant and orthogonality over one period
bound both infinite tails. A finite calculation encloses
the remaining sum at two different resolutions.

[[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/evidence/_index|evidence/]]: The integer calculation of the central sum, the finite middle
band and three averages, with rational checks on the margins.

***

**Both coordinates have a definite sign.** With the negative
Fourier exponent of
[[theory/models_computation/tao_power_rate/L14304_shifted_parity_profile/_index|L14304]]
we have
$$
 \operatorname{Re}G_1<-0.002,\qquad
 \operatorname{Im}G_1<-0.265,\qquad |G_1|>1/4.
$$
Here $G_1$ is the limit of the parity coefficient at
$3^{\lfloor n/2\rfloor}$ divided by the central binomial mass.

## Standing

[Whitesides, Theorem 1a(2)](https://doi.org/10.5281/zenodo.24659333)
reports $|G_1|>0.22809$. The use of a polynomial majorant,
finite bands and orthogonality on powers of three follows that
strategy. This calculation uses its own finite bounds.

## How to verify

See `late_explicit_profile` in
`paper/parts/p02_two_starts/late_parities.tex` and the
[[theory/models_computation/tao_power_rate/L14305_the_first_multiplier/evidence/_index|integer calculation]].
Keep the sign of the Fourier exponent fixed when comparing
coordinates. Conjugation changes the sign of the imaginary part.

## Roadmap

One nonzero coefficient supplies a nonzero leading constant
for a family of growing multipliers. This gives an obstruction
to extending the binomial approximation.
