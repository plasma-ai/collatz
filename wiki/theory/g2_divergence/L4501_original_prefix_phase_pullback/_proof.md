---
name: theory/g2_divergence/L4501_original_prefix_phase_pullback/_proof
title: "Original-source prefix repairs into a transformed tail \u2014 argument"
desc: "Exact argument and scope of L4501."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Original-source prefix repairs into a transformed tail — argument

***

Use [[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500's literal $B$ tail]] and its word/carry convention.
The following table gives exact pullbacks. The input prefix consists of
the displayed depths, each followed by one even step; $x$ is its endpoint.

| initial depths | next depth $e$ | source $m$ | output word to $B_e(x)$ |
| --- | --- | --- | --- |
| 4 | 2 | $(51n-93)/64$ | 1110 |
| 4 | 3 | $(51n-93)/64$ | 1011 |
| 5 | 3 | $(459n-277)/512$ | 11 |
| 5 | 2 | $(544n-1081)/729$ | 1111111010100110 |
| 6 | 3 | $(68n-77)/81$ | 11111101011001 |
| 6,2 | 3 | $(459n-373)/512$ | 110111 |

For the fourth row require $n\equiv601\pmod{729}$, and for the fifth
require $n\equiv19\pmod{81}$. These are exactly the required odd
divisibilities. For the other rows the source parity prefix, together with
the next return and the first two odd steps of the following return,
forces divisibility by the displayed power of two. This can be checked
without a search: compute $r=-3^{-a}c(w)\bmod2^{|w|}$ for that input
prefix $w$ and substitute $r$ into the numerator. Since its modulus is
a multiple of the denominator, the check applies to the whole cylinder.

All entries satisfy the affine identity
$3^{|V|_1}m+c(V)=2^{|V|}B_e(x)$. For example, the fourth row has
$B_2(x)=(4131n-1213)/2048$, $|V|=16$, $|V|_1=11$ and
$c(V)=223867$. The fifth has $B_3(x)=(12393n+4265)/4096$,
$|V|=14$, $|V|_1=10$ and $c(V)=73193$. These identities are also
checked symbolically by the evidence. Integer endpoints force the literal
word by the uniqueness argument in L4500.

Every slope is in $(0,1)$ and every offset is negative. The initial
depths give $n\ge15,31,63$ as applicable; substituting these lower bounds
already gives $m>0$. Thus $0<m<n$ on each row. The finite output prefix
ends in the actual $B$ orbit, which is divergent H2 by L4500; a finite
prefix changes neither property. No join to the original orbit is needed.

The odd denominators are a use of the one original integer's congruence;
they cannot be supplied by choosing new finite lifts. Replacing 3 by 5
changes the required multipliers, for example to $544/5^6$ and $68/5^4$
for the two odd-denominator rows. Changing the affine sign changes the
carry constants. The same formulas do not intertwine those controls.
