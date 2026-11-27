---
name: theory/g2_divergence/L1019_original_seed_periodic_certificates/_proof
title: Proof of periodic-continuation certificates at the original seed
desc: "Exact affine certificates keep the original seed, lose no dyadic precision on primitive division, and have valuation equal to the first mismatch with a specified periodic continuation."
tags: []
sources: []
created: 2026-10-24T23:20:58Z
updated: 2026-10-24T23:20:58Z
---

# Proof of periodic-continuation certificates at the original seed

***

Use the conventions of [[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|the precise statement]].

For a word w of length l, write its affine branch composition as
`2^l x'=3^O x+C_w`. This identity holds in the two-adic integers as
well as at ordinary integer realizers. A period u has fixed point
`C_u/Delta`, with odd denominator Delta. Modulo 2^p it has the
prescribed parity word, since `Delta=-3^o mod 2^p`. Pulling this
point back through v gives

```text
r=(2^a C_u-Delta C_v)/(3^O Delta)=-B_0/A_0.             (1)
```

Repeating u verifies its entire itinerary. At any realization of the
prefix v, the same affine identity gives

```text
A_0 n+B_0=2^a(Delta x_a-C_u).                         (2)
```

Since A_0 is odd, g is odd. Removing it costs no dyadic precision.
A tape starting with vu^k agrees with r modulo 2^(a+kp), proving the
divisibility statement.

If two tapes first differ at time t, their seeds agree modulo 2^t.
Their common affine prefix has odd numerator coefficient; after
division by 2^t the two endpoints have opposite parities. Thus their
seed difference has valuation exactly t. Applied to nu and r, and
using that A is odd, this proves the mismatch valuation.

If the form vanishes at a positive integer n, (2) puts x_a at the
fixed point of its actual period. The deterministic future is periodic,
contrary to divergence. When `3^o>2^p`, Delta<0 and C_u>0, so both
A_0 and B_0 are negative. The root is then negative. The latter sign
argument does not use a divergent-orbit hypothesis.

Finally `|Delta|<3^p`, `C_u<=3^p-2^p`, `C_v<=3^a-2^a`, and O<=a.
Therefore

```text
|A_0|+|B_0|
 <=3^(a+p)+3^p(3^a-2^a)+2^a 3^p
 =2*3^(a+p).                                         (3)
```

The full odd g can make primitive height far smaller than this raw
estimate; no general lower bound on that improvement is asserted.

## Controls

For odd branch `(q x+b)/2`, the same calculation gives
`A_0=q^O(2^p-q^o)` and
`B_0=b((2^p-q^o)C_v-2^a C_u)`. Its gcd is odd, and the mismatch
identity is unchanged. For 3x-1, u=110 has expanding multiplier but
positive periodic root 5: the negative-root assertion needs b=+1.
For the 5x+1 cycle through 1, u=11000 has Delta=7>0; it lacks the
expanding-period hypothesis. Neither control supplies a contradiction
to the conditional divergence assertion. ∎
