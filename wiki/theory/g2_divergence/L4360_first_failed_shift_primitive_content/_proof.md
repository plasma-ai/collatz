---
name: theory/g2_divergence/L4360_first_failed_shift_primitive_content/_proof
title: "Proof: Complete content at a first failed shift"
desc: "The first failure of a seed-zero relation has an exact affine image and gcd; source-zero firing loses every precision bit, and the basic triangle estimate loses all earlier zero columns."
tags: []
sources: []
created: 2026-10-26T16:20:00Z
updated: 2026-10-31T21:28:12Z
---

# Proof: Complete content at a first failed shift

***

Multiplication of the aligned recurrence by q^(T+s) gives the
polynomial identity

```text
F_(s+1)=P_s F_s+q^(T+s)delta_s,
A_s=p^Omega_s A_0.
```

Iteration through the first j zero defects proves the displayed
first-failure identity. Evaluation at z_0 gives
`q N_(j+1)(z_0)=delta_j`. Ordinary integrality of this later value
implies q divides delta_j. Since `B_0=-z_0 A_0`, subtracting the
integer multiple -z_0 of the first coefficient from the second gives
the exact gcd formula. Its odd part divides the odd part of delta_j,
because q is a power of two.

If A_0=B_0=0, the first-failure polynomial is the nonzero constant
`q^(T+j)delta_j`. Its complete content is its absolute value, leaving
the primitive constant +1 or -1 and zero dyadic precision. If F_0
is a nonzero multiple of Z-z_0, its homogeneous source direction
must remain in the formula; erasing it would change the polynomial.

For the adaptive ternary normalization,
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 gives the full weight and clock bounds]], which its refutation as stated leaves standing.
At s=j+1, `3^Omega_s<3*2^(j+1)`, whence

```text
|A_(j+1)|+|B_(j+1)|
 <= 3^Omega_(j+1)(|A_0|+|B_0|)+2^(T+j)|delta_j|
 <= 2^(T+j)(6W_0+|delta_j|).
```

The raw nonzero evaluation has dyadic valuation
`T+j+v_2(delta_j)`. With full content `g=2^e h`, primitive precision
is `T+j+v_2(delta_j)-e`. Subtracting the logarithm of the displayed
height bound divided by g gives exactly the stated surplus lower
bound. Since `2^v_2(delta_j) h<=|delta_j|`, it is at most
`log_2(|delta_j|/(6W_0+|delta_j|))`. This is nonpositive, and is
strictly negative for any nonzero coefficient relation with W_0>0.
All j earlier zero columns have canceled from this estimate.

This conclusion concerns the lower bound furnished by the triangle
inequality. It does not prohibit a sharper estimate of the two
coefficients together. Exact finite examples with a nonzero seed-zero
polynomial can have positive actual surplus. The retained witnesses
test both zero-polynomial and nonzero seed-zero classes for Collatz,
V, 5x+1, and the full-digit seed-four map. Constructing a zero class
using the known seed is a control, not a nonzero certificate supplier.
