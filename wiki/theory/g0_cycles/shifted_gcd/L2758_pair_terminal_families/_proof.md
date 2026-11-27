---
name: theory/g0_cycles/shifted_gcd/L2758_pair_terminal_families/_proof
title: "Two uniform terminal rules for coupled paths"
desc: "Author-recorded argument for L2758."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Two uniform terminal rules for coupled paths

***

For n(U)=2M U-d and a as stated,

    3n(B^l u-a)+d=B^l(3n(u)+d).

The exact exponents differ by delta l, so the next odd numerators agree. Two distinct phases of a primitive cycle have distinct successors, giving the first assertion. No claim is made about two unrelated trajectories that may merge.

For zero offset, while U is even the valuation of 3M U-d is zero, so e=1 and U_next=3U/2. Remove the finite common run of such rows until the first input is odd, say w. Its next allowed row has k>=1 and therefore

    3M w=d modulo B.

The other input is B^l w. Its next delta l rows have e=1, and its resulting odd value is 3^(delta l)w. Its allowed continuation gives

    3M*3^(delta l)w=d modulo B.

Because d is odd, the first congruence is a unit modulo B. Division gives 3^(delta l)=1 modulo B. This uses the finite valuation of one nonzero ordinary integer; it is not a conclusion about arbitrary 2-adic inputs.

For delta>=3 the order of three modulo 2^delta is 2^(delta-2). An elementary proof starts with order two modulo eight and uses v2(3^(2^j)-1)=j+2 for j>=1, by factoring successive squares; odd powers of three are not one modulo eight. For delta=2, delta l is even and three squared is one modulo four.

At delta=3,d=5 the coalescence offsets are 5(8^l-1)/21 for even l. Zero offsets require l even. The terminal states therefore keep the distinction between injectivity on a cycle and persistence of unrelated paths.
