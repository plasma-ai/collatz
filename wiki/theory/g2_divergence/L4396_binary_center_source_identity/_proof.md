---
name: theory/g2_divergence/L4396_binary_center_source_identity/_proof
title: "Proof: Two-sided binary minima and their original sources"
desc: "The original integral residue class, exact past/future cylinders, monotonicity and the bounded full deposit give the center-source identity."
tags: []
sources: []
created: 2026-10-27T14:10:00Z
updated: 2026-10-27T14:10:00Z
---

# Proof: Two-sided binary minima and their original sources

***

## The original integer lattice

In z=x+1 the depth pairs (2,3) and (3,2) have shortcut words
1101110 and 1110110. Label them s=0,1 respectively. Direct branch
substitution gives

```text
128 z'=243 z+172-36s.
```

After one macro, z'=5 modulo nine. A next macro requires four to
divide z', so every endpoint of an infinite tape, after discarding
at most its first macro, has z=32 modulo 36. The coordinate

```text
y=(115z+172)/36
```

is then an integer congruent to 107 modulo 115. Positivity is
equivalent to y>=107 in this class. The recurrence becomes

```text
128 y'=243y-115s,
y=128a+s  ==>  y'=243a+s.
```

Conversely, positive integer iterates in this residue class give
z=(36y-172)/115=32 modulo 36. The condition y=s modulo 128
forces z=92 modulo 512 for s=0 and z=168 modulo 512 for s=1.
These give the respective seven literal branches 1101110 and 1110110;
substitution gives the displayed positive macro endpoint. Thus an
infinite orbit of F is an original positive integer macro tape, and
discarding one macro maps every such tape to this F system.

The class is invariant because P=Q modulo 115 and Q is coprime
to 115. The inverse branch, when allowed, is unique: y'=s modulo
P determines s, and y=(Qy'+115s)/P. It is positive, integral and
in the same original residue class. In particular a finite legal
past cannot secretly introduce a negative or fractional source.

## Exact cylinders and minima

The residues allowing k future letters and h past letters are

```text
F_k={115 sum_(i<k) s_i Q^i P^(-i-1) mod Q^k},
B_h={-115 sum_(i<h) s_i P^i Q^(-i-1) mod P^h},
```

with binary s_i. Each set has exactly 2^k or 2^h members: the
first differing letter gives a unit after dividing by the corresponding
base power. The distinct moduli Q^k, P^h and 115 are pairwise
coprime, so every word choice has a positive simultaneous representative.
All minima in the statement therefore exist.

On allowed integers y_2>y_1, with corresponding bits s_2,s_1,

```text
F(y_2)-F(y_1)=lambda(y_2-y_1)-(lambda-1)(s_2-s_1)>=1.
```

Thus F is strictly increasing on its domain. Moving n steps backward
from an n-past/n-future center gives a positive source with 2n future
letters. Moving n steps forward reverses this operation. The bijection
preserves order, so its least center is F^n(a_(2n)).

Iteration with its entire deposit retained gives

```text
F^n(a)=lambda^n(a-u_n),
u_n=(lambda-1) sum_(i=0)^(n-1) s_i lambda^(-i-1),
0<=u_n<=1-lambda^(-n)<1.
```

This proves the stated source inequality.

## The exact exclusion equivalence

The sets of positive original sources admitting L letters are nested.
Their least elements a_L form a nondecreasing integer sequence. If
it is bounded, its eventual constant value belongs to every set and
has an infinite F orbit. Conversely any such orbit bounds every a_L.
Thus exclusion is equivalent to a_L tending to infinity. The center
inequality proves the equivalent normalized divergence of mu_n.

A stronger sufficient assertion is mu_(n+1)>=P mu_n for all n,
or eventually for all n, since P/lambda=Q>1. It remains unproved.
Elementary monotonicity only gives
mu_(n+1)>=lambda mu_n-(lambda-1): the predecessor of an
(n+1)-past/(n+1)-future center is an n-past/n-future center.
That critical inequality is compatible with one fixed initial source.

The exact successor-search CRT algorithm and exhaustive small checks
are retained in the evidence owner. They are finite measurements;
the equivalence does not turn them into a growth theorem or exclude
another argument that could establish the stronger inequality.
