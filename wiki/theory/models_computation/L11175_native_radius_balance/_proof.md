---
name: theory/models_computation/L11175_native_radius_balance/_proof
title: "Native radius balance: proof"
desc: "Divergence gives subexponential real normalization while the exact odd denominator restores the finite-place cost."
tags: []
sources: []
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:00:00Z
---

# Native radius balance: proof

Let a=3 or5 and b=1, and suppose the one positive ordinary path diverges.
With o_j its cumulative odd count, put

```text
y_j=x_j/a^o_j, t_j=2^j*y_j.
```

The full native recurrence gives, exactly,

```text
t_(j+1)/t_j=1+e_j/(a*x_j),
t_j=x0+sum_(k<j) b*e_k*2^k/a^o_(k+1).               (Q4)
```

Since x_j tends to infinity, the logarithm of the ratio tends to zero.
Cesaro averaging gives log(t_j)=o(j), so the real radius of sum y_j X^j
is exactly2. This is a genuine divergence-conditioned estimate at the
same original, not an estimate for all finite word realizers.

It does not remove the odd denominators. After the first odd step, a does
not divide x_j: an odd step has numerator a*x+1 prime to a, and subsequent
even steps divide only by 2. Thus y_j has exact denominator a^o_j. From

```text
log(x_j)=o_j*log(a)-j*log(2)+log(t_j)
```

and eventual x_j>=1 follows

```text
liminf o_j/j >= log(2)/log(a).
```

The a-adic radius is exactly a^(-limsup o_j/j). The real radius times this
one nonintegral finite-place radius is therefore at most1. In particular,
real subexponential t_j growth supplies no positive radius-product margin.
No external rationality theorem is invoked here. A proposed criterion
requiring such a positive margin would fail its numerical premise.

There is an elementary determinant version of the same failure. For the
n by n Hankel matrix of y_(i+j+1), rescale its entries to t_(i+j+1).
The determinant changes by 2^(n^2). Hadamard bounds its rescaled real
determinant by exp(o(n^2)). But clearing the determinant can require the
odd power a^L, where

```text
L=max_permutation sigma sum_i o_(i+sigma(i)+1).
```

If o_j=(log(2)/log(a))*j+o(j), this exponent is
L*log(a)=n^2*log(2)+o(n^2), exactly the quadratic real scaling to
leading order. At a subsequence of larger odd density, the reverse
permutation already gives L>=n*o_n. The real estimate therefore does not
pay a strictly negative final height. The least actual clearing and its
odd cancellations may improve this ceiling, but need a separate theorem.
