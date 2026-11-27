---
name: research/g0_cycles/integral_return_folding/one_exit
desc: "A reconstruction of the positive one-exit cycle base from the held all-cycle minimum bound and a complete exact finite remainder."
tags: []
sources: []
created: 2026-10-27T12:31:02Z
updated: 2026-10-27T12:31:02Z
---

# research/g0_cycles/integral_return_folding/one_exit

The positive ordinary accelerated 3x+1 map has no nontrivial cycle with
one exponent greater than one. The following author-recorded
reconstruction uses
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's
all-cycle minimum bound]] at its retained standing. It does not import
an unheld proof of the one-exit theorem.

Let K be the primitive number of odd steps, A their total exponent, and
m the cycle minimum. A positive cycle must have an exit. With one exit,
rotation to m gives the word (1^(K-1),A-K+1). Every exponent-one step
strictly increases a positive odd integer, so the only downward step
returns to this minimum. Direct composition gives

    m=(3^K-2^K)/(2^A-3^K).

Here A>=K+1. Reducing the closure equation modulo 2^K gives
2^K | m+1, since 3 is odd. Thus m>=2^K-1.

## Infinite range

L2921 gives m<(2^18433/3)K^(17/3). For
2^d<=K<2^(d+1), d>=15, the exact inequality

    2^d-1>18433+(17/3)(d+1)

holds at d=15 and improves with d: its left increment is 2^d and
its right increment is 17/3. Therefore

    2^K-1>=2^(K-1)>2^(18433+(17/3)(d+1))>m.

This contradicts the lower bound for all K>=32768. The first weak
inequality is enough; the following comparison is strict.

## Complete finite remainder

The exact ordinary minimum census used in
[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|L2439's
finite remainder]] shows that every odd start from 3 through 65535
has an accelerated iterate below itself. All 32767 starts descend
within 85 odd steps. The local evidence reconstructs this census
without assuming a global stopping theorem. A nontrivial cycle therefore
has m>=65537.

For K<32768, summing the positive logarithmic corrections yields

    0<A log(2)-K log(3)
      =sum_j log(1+1/(3x_j))
      <K/(3m)<=32767/(3*65537)<1/6<log(2).

Hence A=ceil(K log_2(3)). This integer is the bit length of 3^K:
there is no floating point logarithm or continued-fraction cutoff in
the finite calculation. For every integer 1<=K<=32767, test exactly

    (2^A-3^K) | (3^K-2^K).

The only hit is (K,A,m)=(1,2,1), the trivial cycle. This covers all
finite candidates and completes the reconstruction conditional on
the stated L2921 input.

## Controls and evidence

The 3x-1 cycle through 5 and the 5x+1 cycle through 13 have one exit.
They are preserved: the positive +1 correction, the multiplier-three
composition and the ordinary 3x+1 census above do not apply to them.
Rational one-exit words also exist. The divisibility of m+1 and the
ordinary minimum census use that this is one integer cycle.

The [local evidence](evidence/_index.md) checks every listed minimum,
every finite period and the exact base of the infinite comparison.
It does not rerun the analytic proof of L2921 and confers no independent
verification standing.
