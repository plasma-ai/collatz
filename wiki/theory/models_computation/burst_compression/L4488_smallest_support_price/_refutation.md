---
name: theory/models_computation/burst_compression/L4488_smallest_support_price/_refutation
title: "The smallest terminal support always pays: refutation"
desc: "An exact alternating-packet counterexample separates parity solvability from its full integer price."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# The smallest terminal support always pays: refutation

***

Take $n=48$, $M=864$, $b=24$, $c=25$. Let every bit be zero except

$$\epsilon_{M+b-2-j}=1-(j\bmod2),\qquad0\le j<24.$$

This is a packet of length 24 ending at index 886, with twelve nonzero bits.
On columns $25,\ldots,73$ the 48-row rational matrix has rank 48. Its
primitive integer kernel generator has maximum coordinate of bit length
54239, whereas $R_{48}$ has bit length 44171. Every other nonzero integer
vector in the same one-dimensional rational kernel is a nonzero integer
multiple of that primitive vector, so no such vector pays the budget.

The evidence constructs the kernel by exact rational elimination followed
by complete integer saturation, checks every original moment, rank,
primitivity and the exact integer inequality. The input bits and support
are specified above; no cached reduction output is a premise.

The vector's coordinate $r_{73}$ is odd and its weighted excess is zero.
Its failure is entirely its price. For the same word, allowing column 74
gives a rank-two saturated kernel with an odd, zero-excess vector of
29286 bits. Allowing through column 76 gives rank four and a 16903-bit
odd vector. The evidence checks these integer vectors and their full
heights. This disproves the proposed uniform restriction of support,
not the cofinal supplier on the full terminal lattice.
