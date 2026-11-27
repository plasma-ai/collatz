---
name: theory/models_computation/L9484_periodic_invariant_units/_proof
title: "Proof of the periodic-invariant obstruction"
desc: "Halting-safe affine images remove the binary part of a period; a finite affine action then fills every unit residue."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of the periodic-invariant obstruction

***

Write an eventual period of V as q=2^a m with m odd. Membership below
the eventual-periodicity threshold is unrestricted.

## Removing the binary part of the period

Because V is infinite, it contains all sufficiently large members of some
residue class r modulo q. For n=r+q*t sufficiently large, the first a
shortcut steps have a fixed parity word and do not encounter one: every
intermediate value is at least n/2^a. If the word has o odd steps, their
endpoints are an arithmetic progression

    T^a(r+q*t)=c+3^o m*t.

Since gcd(3^o m,q)=m, this progression visits every residue modulo q
that is c modulo m, arbitrarily far out. Eventual periodicity and
invariance therefore put all sufficiently large integers congruent to c
modulo m in V.

Let R be the set of residues u modulo m for which every sufficiently large
positive integer congruent to u modulo m is in V. The preceding argument
shows R is nonempty.

For u in R, even representatives give all sufficiently large members of
the residue u/2 modulo m, so R is closed under division by two. On a finite
set this permutation also makes R closed under multiplication by two.
Odd representatives give an arithmetic progression with step 3m and
residue (3u+1)/2 modulo m. Since gcd(3m,q)=m, eventual periodicity modulo
q again fills this entire residue modulo m. Consequently R is closed under

    h(u)=2u,       g(u)=3u+1       (mod m).

Filling by eventual periodicity matters here: the odd images alone only
occupy one third of a residue class modulo m.

## The finite affine action

Write m=3^b c with gcd(c,6)=1. The image P of R modulo c is nonempty
and forward invariant under h and g. Both maps are permutations modulo c;
their restrictions therefore preserve P in both directions. Their conjugate
and quotient give the translation

    (h g h^(-1)) g^(-1)(u)=u+1       (mod c).

Thus P is all of Z/cZ.

Choose e>=b, e>=1, divisible by the finite permutation order of g modulo
c. Iterating g gives

    g^e(u)=3^e u+(3^e-1)/2.

Modulo c this is u. Modulo 3^b it is the fixed unit -1/2. It follows
that R contains, in Chinese-remainder coordinates, every pair

    (-1/2, v),       v in Z/cZ.

For b>=1, multiplication by two acts transitively on the units modulo
3^b: the binomial expansion of 4^(3^t) gives
v3(4^(3^t)-1)=t+1, and hence the order of 2 is 2*3^(b-1).
Applying powers of h to the displayed full fibre puts every pair
(u,v) with u a unit modulo 3^b in R. If b=0, the preceding conclusion
P=Z/cZ already says R is all residues modulo m.

Therefore every sufficiently large positive integer not divisible by three
lies in V. For any fixed positive y not divisible by three, choose j so
that 2^j*y is above that threshold. This integer lies in V, and its literal
halving path to y proves y is in V.

In particular, 41 belongs to every such V, ruling out the specified
separator. Finite resolved orbit sets are not excluded. Nor are regular sets
whose membership is not ultimately periodic.

## Control scope

The proper periodic invariant of integers not divisible by three exists for
both the ternary positive and signed maps. It contains the signed cycles and
provides no all-edge well-foundedness certificate. The obstruction concerns
separation by periodic sets, not exclusion of native cycles or divergence.
