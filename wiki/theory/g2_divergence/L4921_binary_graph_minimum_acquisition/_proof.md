---
name: theory/g2_divergence/L4921_binary_graph_minimum_acquisition/_proof
title: "Proof of L4921"
desc: "Four binary original cuts remove a time-zero ternary restriction for the GE binary language while leaving its unrestricted exclusion open."
tags: []
sources: []
created: 2026-10-28T18:20:16Z
updated: 2026-10-28T18:20:16Z
---

# Proof of L4921

***

## Exact graph and guards

Use $z=x+1$, $F_1(z)=3z/2$ and $F_0(z)=(z+1)/2$. The input blocks are

$$
F_{M_0}(z)=\frac{243z+172}{128},\qquad
F_{M_1}(z)=\frac{243z+136}{128}.
$$

The state $G(z)=17z/36-19/9$ satisfies

$$
GF_{M_0}=F_{1100111}G,\qquad
GF_{M_1}=F_{0111110}G.
$$

After either first block the actual input coordinate $X$ satisfies
$X=5\pmod9$. The next two literal bits 11 give $X=0\pmod4$.
Together these give $17X-76=0\pmod {36}$, the full guard of $G$.
This applies at every subsequent block boundary, without an original
restriction modulo three. Endpoint integrality forces the entire output
word, by the dyadic-denominator argument in
[[theory/g2_divergence/L4920_balanced_deep_original_transducers/_proof|the literal word lemma]].

## Four original sources

Let $Y=G(F_{M_i}(z))$. Then

$$
Y=\frac{459}{512}z-\frac{756+68i}{512}.
$$

If the second block is 1, its source word starts 0 and take $m+1=F_0(Y)$.
If the first two labels are 10, take the first four letters 1100 of the
source word 1100111, so $m+1=F_{1100}(Y)=9Y/16+3/4$.
For labels 00 take $m+1=Y$. Expansion gives

| Labels | $m+1$ | $d(n)$ | $d(m)$ | Source cut after $G$ |
| --- | --- | --- | --- | --- |
| 00 | $459z/512-189/128$ | 2 | 2 | 0 |
| 01 | $459z/1024-61/256$ | 2 | 5 | 1 |
| 10 | $4131z/8192-159/1024$ | 3 | at least 3 | 4 |
| 11 | $459z/1024-39/128$ | 3 | 5 | 1 |

The stated source depths can also be read directly from the remaining
literal word: 00 starts 110; the second-block-1 cuts start 111110; and
10 starts 111 followed by the next block, so has depth at least three.
Its exact depth is three or five according to that next block.

The least positive input with first block $M_0$ has $z=92$, and with
first block $M_1$ has $z=40$. Hence $n\ge39$, the first endpoint $X\ge77$,
and $G(X)>1$. All the selected literal forward cuts remain positive.
Every table slope is between zero and one and every intercept is negative.
Therefore $0<m+1<n+1$ and $d(m)\ge d(n)$, proving strict original payment.

## Whole future and exact scope

Every output is a suffix of an infinite concatenation of 1100111 and
0111110. Its odd runs have length at most five, including across boundaries.
Consequently $D(T^s m)\le15$ for all $s$, and H2 follows from
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]].
Each output block has gain $243/128>1$ and nonnegative deposit, so its
positive boundary values grow geometrically. As for any deterministic
positive integer orbit, unboundedness implies divergence.

This contradicts a **global** J9 minimum in DIV intersect H2. It does not
contradict a minimum taken only within the input block language: the source
usually leaves that language. The unrestricted binary-language exclusion
GE_bin therefore remains open. The argument uses exact positive integer
guards and ternary coefficients; a rational word shadow, a newly lifted
original, or a signed/quinary cycle does not satisfy this construction.
