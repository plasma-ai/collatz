---
name: theory/models_computation/recursive_capture/L5847_isometric_packet_closure/_proof
desc: "Exact argument and scope for L5847."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5847_isometric_packet_closure/_proof

***

Write words in chronological order. The elementary valuation identity
v3(4^h-1)=1+v3(h) for nonzero integer h follows by factoring powers
prime to 3 and then cubing: if v3(z)=j>=1, the three terms of
(1+z)^3-1 have minimum valuation j+1. The binomial expansion handles
the prime-to 3 exponent. Hence powers of 4 induce bijections
Z/3^j -> (1+3Z)/(3^(j+1)) and extend to a bijection of Z_3 with
1+3Z_3. Dividing differences by 3 proves that phi is an isometry.

More generally W=o^t p^s has

    W(0)=phi(s)+3^t/2^(t+2s),
    G(n)=A*n+B,
    A=2^t*4^s/3^t,
    B=2*A/3+(2/3)^t/3-1.

Its inverse guard is exactly P^s(n)+1=0 mod 3^t, equivalently
n=phi(s) mod 3^t. If A<1 and t>=1, then B<0, so an integer endpoint
is smaller than n. All guarded V steps from a nonnegative integer
start at least 2 and end at least 1; positivity is preserved.
For t=4s+1, A=(2/3)*(64/81)^s<1. Thus every synchronized word pays.

The centers phi(s), s>=0, are dense because nonnegative integers are
dense and phi is a homeomorphism. Each C_s contains its center, so
their union is dense and open. Countable subadditivity gives

    measure(C) <= sum_(s>=0) 3^(-4s-1) = 27/80.

A positive-measure complement is uncountable: every singleton has
measure zero. Rational 3-adic numbers are countable, so uncountably
many omitted points are irrational. They are all closure points by
density. There is no forward prefix restriction on the binary coordinate.

An explicit uncountable omitted parameter set consists of kappa whose
ternary digits all lie in {1,2}. If kappa=s mod 3^t then
s>=(3^t-1)/2>=t. A paying P^s V^t instead requires t>3s, because
(3/2)^3<4. The two inequalities are incompatible. This also applies
to the synchronized t=4s+1 family.

The obstruction to a rational-limit argument is specific: a p suffix
is a 3-adic isometry, not a contraction. Unbounded isometric suffixes
can move centers toward irrational limits. The omitted points here
need not avoid every possible capture certificate.

The exact coordinate relations are P:kappa->kappa-1,
v3(n+1)=v3(kappa), and v3(n)=v3(2*kappa+1). For the latter use
phi(-1/2)=0 and the isometry; the square root of 4 congruent to 1 mod 3
is -2. Writing a=4^(-kappa), V replaces a by(2a+1)/3 and U by(4a+2)/3.
No positive integer n has an ordinary integer kappa, since phi(s)<0
as a rational number for every ordinary integer s. Finite ordinary
digit length therefore supplies no rank on positive original indices.
