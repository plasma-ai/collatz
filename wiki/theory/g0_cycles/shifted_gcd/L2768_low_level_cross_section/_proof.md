---
name: theory/g0_cycles/shifted_gcd/L2768_low_level_cross_section/_proof
title: "Strict crossing returns meet level zero or one"
desc: "Author-recorded proof of L2768."
tags: []
sources: []
created: "2026-10-27T23:55:44Z"
updated: 2026-10-28T00:02:01Z
---

# Strict crossing returns meet level zero or one

***

At a canonical S(l,a) with l>=2, the residue condition a!=15 modulo 64
gives v2(21a+5)<6. Since 21*8^l*u is divisible by 64, an allowed high
row must have parameter k_Q in {0,1}. If k_P is the other parameter, its
next signed relative level is L=l+k_P-k_Q>=1; orientation cannot flip here.

Put C=21a-5(8^l-1). Direct substitution into the two adjacent rows gives

    C_next = 3C/(2*8^k_Q) + (5/2)(8^L-1).

A strict crossing has 0<C<(5/2)(8^l-1). In particular C>0, so the next
signature lies strictly above the crossing strip and retains positive carry.
A high-sibling strip sends C to C/64 and l to l-2. If
C>(5/2)(8^l-1), then
C/64>(5/2)(8^(l-2)-1/64)>(5/2)(8^(l-2)-1).
Thus the above-strip inequality persists under every such strip as long as
the level remains at least two. Induction rules out another strict crossing
until the canonical level reaches zero or one.

For two phases of one K-cycle, the two exponent totals over K synchronous
rows are equal. Their actual pair values and their raw affine signature
therefore repeat after K rows; canonicalization is deterministic, so its
signature repeats too. In particular the original strict crossing returns.
The first part then forces a finite low-level entrance. This periodicity
argument uses one shared cycle. Bounded paths in unrelated cycles could
have different average exponents and do not supply it.

The finite first test retains 579 exact entrances from the 98 specified
residual cylinders, including offsets 12954 and 32992. Its replay checks
the shared input, every physical row, and the absence of an earlier low
entrance. This inventory illustrates the unbounded-offset obligation;
the proof above, not the inventory, supplies the general assertion.
