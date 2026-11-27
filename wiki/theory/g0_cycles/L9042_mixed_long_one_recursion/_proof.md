---
name: theory/g0_cycles/L9042_mixed_long_one_recursion/_proof
desc: "One full identity handles arbitrary mixtures of one-runs of lengths one, two and three."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9042_mixed_long_one_recursion/_proof

***

Let U_(r,n)=1^r 2^n. For arbitrary cyclic concatenations of the following
source blocks, use H(x)=(37x-1)/18 and the displayed images:

| r | allowed n | target |
| --- | --- | --- |
| 1 | n>=3 | 141 2^(n-3) 1 |
| 2 | n>=3 | 2131 2^(n-3) 1 |
| 3 | n=4 | 3 1^5 3 |
| 3 | n>=5 | 3 1^5 4 2^(n-5) 1 |

Each block has the same counts and satisfies

    18 N_t=37N-D.

For example, as coefficients of independent symbols P=4^n,Q=3^n, their
numerators are respectively

    4P-(17/9)Q,   8P+(23/9)Q,   16P+(217/9)Q.

The source numerators are 2P-Q, 4P+Q, 8P+11Q, with conductors
2P-3Q, 4P-9Q, 8P-27Q. These equalities prove the uniform identities;
the special r=3,n=4 word is checked directly. Concatenation then proves
one complete source identity, and each image is nonbinary. No switching
or order restriction between the three r values is imposed.


The exact target gcd is g gcd(37,D/g). The evidence matches the two
coefficients symbolically, then replays 1463 complete words with up to
three blocks, n=3,...,6, and repeated presentations. This supplements
the displayed identity; it does not extend its domain to shorter tails
or r>=4.

The [[research/g0_cycles/recursive_denominator_targets/algebra|full-source algebra]] gives the following
consequence. When a literal target has the same K,A and
N(t)=lambda N(w)+mu D with lambda,mu in Z[1/6], ordinary closure transfers
because D is prime to six. Every rotation is then integral. For a
primitive binary source a nonbinary same-cell target has smaller primitive
rank: either its root is shorter, lowering A-K, or its count b decreases.
The positive unit-three hypothesis excludes the cycle of one, since a
nontrivial ordinary source has A<2K. For lambda=a/s reduced with s supported
on two and three, the full rational gcd is

    gcd(N(t),D)=g gcd(a,D/g),    g=gcd(N(w),D).

These statements do not preserve exact gcd for every rational source and
do not cover ordinary sources outside the specified language. The native
3x-1 and 5x+1 cycles, negative 3x+1 cycles and positive one are retained in
the evidence. Their sign, forcing or multiplier hypotheses differ from
this positive unit-three descent.
