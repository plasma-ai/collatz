---
name: theory/g2_divergence/L4355_prime_tick_integral_transport/_proof
title: "Proof: Backward odd ticks and complete common content"
desc: "Backward odd-tick alignment gives exact ternary divisibility only with integral history; joint forward and backward gains occur as full prefix content."
tags: []
sources: []
created: 2026-10-26T16:20:00Z
updated: 2026-10-26T16:20:00Z
---

# Proof: Backward odd ticks and complete common content

***

## Backward transport

Between the preceding odd position and the current endpoint there is one
odd branch followed by d-1 even branches. Iterating
`2z'=3^epsilon z+1-epsilon` gives

```text
3z_start=2^d z_end-(2^d-2).
```

The identity `kappa_(i,h)2^d_(i,h)=2^(Gamma_h-Gamma_(h-1))kappa_(i,h-1)`
proves the displayed aligned recurrence, including its constant term.
After k zero defects, `3^k M_k=2^Gamma_k M_0`. All M_h are integers,
so `3^k` divides M_0. If the next defect is a unit modulo three,
the next recurrence makes M_k a unit modulo three, giving exact valuation.

The past cannot be replaced by a formal 2-adic history. The formal odd
seed x_0=-1/3 maps to x_1=0, so z_0=2/3 and z_1=1. One backward
tick with gamma=1,mu=0 has zero defect and `3z_0=2z_1`, yet 3 does not
divide the ordinary endpoint z_1. The missing hypothesis is precisely
3-integrality of the past.

## Joint primes and the entire source pair

Use the forward alignment of
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350 for the same starts and coefficients]].
Its odd-next defect gives `v_2(M_0)=m` and nonzero evaluation. The
backward equations simultaneously give `3^k | M_0`.

More is true than a divisibility of the evaluated value. Regard all
prefix identities as affine polynomials in z_0, keeping the tape fixed.
The zero defects are constant polynomial identities, hence
`2^Gamma_k M_0(Z)=3^k M_k(Z)` in `Z[1/2][Z]`. Every original prefix
coefficient of M_k has only a power of two in its denominator. Therefore
the two integer coefficients of `2^T M_0(Z)=A Z+B`, T=max t_i, are
both divisible by `3^k`. This does not require a second realization of
the tape by another seed.

Let `P_t=3^O(t)`, `2^t z_t=P_t z_0+E_t`, and
`W=sum |gamma_i|(P_(t_i)+E_(t_i))/2^t_i+|mu|`. Then
`|A|+|B|<=2^T W`. Division by the full gcd `g=2^e h` removes e
precision bits and divides height by `2^e h`; the resulting surplus is
at least `m-log_2 W+log_2 h`. Since `3^k|h`, the stated weaker bound
follows. It would double count the same factor to add a separate
ternary bonus after already crediting the full odd content.

## Scope and controls

The same derivation with the literal modified coordinate works for 5x+1,
with prime five in place of three. The constant-multiplier map
`V(x)=ceil(3x/2)` has the analogous backward recurrence. These controls
retain the fixed-seed consumer and do not give a height theorem. Adding
backward constraints can remove a forward selected class; no general
nonemptiness or selected-height estimate for that intersection is asserted.
