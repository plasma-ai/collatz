---
name: theory/g0_cycles/shifted_gcd/L2763_integer_cell_residue_classes/_proof
title: "The integer case of the shifted-gcd bound as residue-class cycles"
desc: "Author-recorded argument for L2763."
tags: []
sources: []
created: 2026-10-27T17:44:00Z
updated: 2026-10-27T17:44:00Z
---

# The integer case of the shifted-gcd bound as residue-class cycles

***

Let n_0,...,n_(K-1) be the odd elements of a positive integer cycle, with n_(i+1)=(3n_i+1)/2^(e_i). Each n_i+1 is even, so G is even. If 4 divided every n_i+1, every n_i would be 3 modulo 4, so 3n_i+1 would be 2 modulo 4 and every e_i would be 1. Then E=K and D=2^K-3^K<0. But a positive cycle satisfies n_0 D=sum_j 3^(K-1-j)2^(E_j)>0. Hence G/2 is odd.

Therefore G<=2 holds exactly when G/2=1, that is, when no odd prime divides every n_i+1. For q=1, minimum greater than one means the cycle is not the trivial cycle {1}. This proves the stated equivalence.

From 2^(e_i)(n_(i+1)+1)=3(n_i+1)+2^(e_i)-2, a prime p dividing every n_i+1 divides 2^(e_i)-2. So 2^(e_i-1) is 1 modulo p, and e_i-1 is a multiple of the order of 2 modulo p. For p=3: since n_(i+1)2^(e_i)=3n_i+1, n_(i+1) is 2^(-e_i) modulo 3. This is 2 modulo 3 exactly when e_i is odd, so "every odd element is -1 modulo 3" is "every exponent is odd".

If L526 holds, the only positive integer cycle is trivial, and the q=1 case of L2730 holds vacuously. An ordinary closing sequence of L2760 gives, by that claim, a positive integer cycle with minimum greater than one, shifted gcd at least six and only odd exponents. It is a nontrivial T-cycle, contrary to L526. L2744 assumes 1<q. In particular its domain is empty at delta=2, since strip23(3)=1, and at delta=4, since every 1<q<=5 shares a factor with 90.
