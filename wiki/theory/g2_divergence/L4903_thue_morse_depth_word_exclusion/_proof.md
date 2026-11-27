---
name: theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/_proof
title: Complementary prefixes in the Thue-Morse depth word
desc: Binary digit parity pairs the depth word into 23/32 macros and supplies an unbounded positive-seed separator.
tags: []
sources: []
created: 2026-10-27T06:09:17Z
updated: 2026-10-27T06:09:17Z
---

# Complementary prefixes in the Thue-Morse depth word

***

Use the parity and depth conventions of
[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/_index|the statement]].
Binary digit parity satisfies

```text
tau(2i)=tau(i),   tau(2i+1)=1-tau(i).
```

Consequently the depth pair at positions 2i and 2i+1 is 23 when tau(i)=0
and 32 when tau(i)=1. In z=x+1 coordinates these pairs have maps

```text
F_0(z)=(243z+172)/128,    F_1(z)=(243z+136)/128.
```

For k=2^j, adding k to any 0<=i<k adds one binary digit with no carry
among its lower digits. Thus tau(k+i)=1-tau(i). The first 2k macros,
equivalently the first 4k depth blocks, are u followed by its symbolwise
complement, where u=(tau(0),...,tau(k-1)). Their total shortcut length is
14k, independent of u.

Apply the P5 specialization in
[[theory/g2_divergence/L1020_complementary_return_certificates/_index|L1020's complementary-return separator]].
To make the constants and nonvanishing explicit, put

```text
U=243^k, V=128^k, R=(U-V)/115,
E_u=sum_(i=0)^(k-1) E_(u_i)*243^(k-1-i)*128^i,
E_0=172, E_1=136,
A=115(U+V), B=115E_u+308V.
```

R is a positive odd integer. Complementation gives
E_u+E_bar(u)=308R. At actual integer endpoints of the complete prefix,

```text
R(Az_0+B)=2^(14k)(z_(14k)-z_0),   z_0=n+1.
```

Oddness of R therefore implies that 2^(14k) divides Az_0+B. Both A and B
are positive, so the form is nonzero for positive z_0 without a divergence
hypothesis. Also 136R<=E_u<=172R and hence

```text
A+B <= 287U+251V < 538*243^k < 2^(8k+10).
```

Since z_0>=2 is an ordinary integer, positivity, divisibility and the height
bound give

```text
2^(14k) <= Az_0+B <= z_0(A+B) < z_0*2^(8k+10),
log_2 z_0 > 6k-10.
```

An infinite realization would satisfy this for the same z_0 at every k=2^j,
which is impossible. Finite positive realizers may depend on k; their
existence is compatible with this growing lower bound.

## Controls and integrality

The ordinary positive integer is used in the nonzero divisibility lower
bound and is held fixed while k grows. A compatible two-adic seed, or a
sequence of larger ordinary finite realizers, does not give this contradiction.

The proof depends on an actual complementary-prefix law for this particular
depth word. It does not assert that every ternary or quinary orbit has that
law. The analogous restricted quinary calculation also has a favorable
exponent because 5^5<2^14; excluding that one word would not exclude general
divergent 5x+1 orbits. For 3x-1 the transformed deposits change sign, so
positive-coefficient nonvanishing is unavailable, and cycle zero forms remain
possible. These are the controls in L1020, with the occurrence hypothesis
retained. ∎
