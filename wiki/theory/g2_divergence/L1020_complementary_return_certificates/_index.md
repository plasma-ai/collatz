---
name: theory/g2_divergence/L1020_complementary_return_certificates
title: Complementary return certificates at the original seed
desc: |
  Equal-length, equal-odd-count return words have an explicit odd
  cancellation on complementary concatenations, with an original-seed
  height bound that allows unrestricted interior depths.
tags: []
sources: []
id: L1020
statement: |
  Let w_0,w_1 be shortcut 3x+1 parity words of common length L>=1
  and odd count O. In z=x+1 coordinates write F_i(z)=(Pz+E_i)/Q,
  where P=3^O and Q=2^L. For any binary word u of length k>=1,
  write F_u(z)=(Uz+E_u)/V, U=P^k, V=Q^k, and let bar(u) be
  its symbolwise complement. The complete period form for u bar(u)
  is R(Az+B), where R=(U-V)/(P-Q) is a positive odd integer,
  A=(P-Q)(U+V), and B=(P-Q)E_u+V(E_0+E_1)>=0.
  Its reduced height h=|A|+|B| is at most 4*3^(L(k+1)).
  If this word occurs at time t of one positive divergent integer
  orbit, with preceding odd count o and transformed deposit E_t,
  then A_0=A*3^o and B_0=A E_t+2^t B give a nonzero integer
  A_0 z_0+B_0 divisible by 2^(t+2kL). Further primitive division
  loses no dyadic precision. Its height is at most
  12*3^(L(k+1)+t), so its certified precision minus base-two logarithmic
  height exceeds (2kL-8L-3t)/5-4. In particular k>=4t+16
  gives surplus greater than t+4/5, with no interior depth bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-27T06:09:17Z
---

# Complementary return certificates at the original seed

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1020_complementary_return_certificates/_proof|_proof]]: Complete ordered deposits expose an odd divisor and retain the original seed through arbitrary preceding returns.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination or Lean warrant is claimed. The whole L528 target is open.

The [proof](_proof.md) also gives the sharper P5 specialization: encode
0 by depths 23 and 1 by depths 32. Any positive integer with prefix
u bar(u), for |u|=k, obeys `log_2(z_0)>6k-10`.

[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/_index|The Thue-Morse depth-word specialization]]
supplies such prefixes at every power-of-two half length and therefore
excludes that specified automatic word from positive integer orbits.

**Role in the argument.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/_index|The return construction applies this separator to bounded-depth and unbounded-excursion classes]].
The missing implication is occurrence of useful cancellations on every
hypothetical integer H2 orbit. Equal counts alone do not supply the
complement relation. The result is a sufficient certificate construction,
not an equivalence to L528 or a confirmed keystone.

## Roadmap

The exact cancellation and original-seed estimate are proved. Coverage
of arbitrary H2 returns remains an open research obligation.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/evidence/_index|finite exact checks of deposits, endpoint banks and control cycles]].
The universal height bounds follow from the written argument.
