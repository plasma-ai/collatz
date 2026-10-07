---
name: lagarias_1990_rational_cycles/theorem_2_1
title: "Theorem 2.1: periodic parity words and rational points"
desc: |
  Every binary word gives a unique odd-denominator rational point fixed by the corresponding iterate.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T05:53:17Z
---

# Theorem 2.1: periodic parity words and rational points

[[lagarias_1990_rational_cycles/_index|Source digest]]

***

## Statement

Let R be the rationals expressible with odd denominator. Their parity is the parity of the numerator, and the shortcut map is `T(x)=x/2` for even x and `T(x)=(3x+1)/2` for odd x.

For every integer n >= 1 and word `v=(v_0,...,v_(n-1))` with entries in {0,1}, there is exactly one x in R satisfying `T^n(x)=x` whose parity sequence starts with v, that is, x, T(x), ..., T^(n-1)(x) have the parities v_0, ..., v_(n-1). Write `s = v_0 + ... + v_(n-1)`. The source's formula (2.1) is

    x(v) = [sum from j=0 to n-1 of v_j 2^j 3^(v_(j+1)+...+v_(n-1))]
           / (2^n - 3^s).

The sum in an exponent is zero when j=n-1. The theorem's “period n” means a return after n steps, not necessarily least period n: a repeated word can represent a shorter cycle. The all-zero word gives zero and is included.

## Proof and limits

**Read status: claims checked; proof not independently verified.** The domain, theorem, and formula were read visually on journal page 36, with the proof continuation on page 37 located in the [primary scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa56/aa5614.pdf). These are both on PDF page 3. The source argument solves the affine fixed-point equation and then checks that its branch sequence is the actual parity sequence.

This formula is useful for separating a periodic parity construction from integer realizability. The theorem asserts neither positivity nor integrality of x(v). Counting words as distinct cycles also requires accounting for rotations and repeated periods; the rational parametrization alone settles none of the nontrivial positive-integer-cycle question.
