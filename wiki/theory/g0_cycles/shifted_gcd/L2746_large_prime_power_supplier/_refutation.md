---
name: theory/g0_cycles/shifted_gcd/L2746_large_prime_power_supplier/_refutation
title: "A large prime-power supplier for the denominator bound"
desc: "Author-recorded argument for L2746."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# A large prime-power supplier for the denominator bound

***

Take w=1^29,19. Then H=18, K=30, E=48, M=262143 and

    D=d=75583844616007=7^2*13*19*67*499*186793,
    T_0=2^29, tau=1, C_0=3^30-2^30=205890058352825>D.

The single non-one letter makes the word primitive. Its least ordinary
rational cycle value is C_0/D>1. Every maximal prime power in d is below
M; the largest is 186793. The exact replay verifies primality by trial
division, the product, every numerator row and cyclic closure. This
refutes both a large-prime and a large-prime-power supplier. The global
bound holds strongly on this example. A product argument must bound
combined uncancelled factors; identifying their product with d alone
restates the missing bound.
