---
name: theory/g2_divergence/L12988_paid_source_schedule_compactness/_proof
title: "Proof of L12988"
desc: "Complete author-recorded argument for L12988, with its precise scope."
tags: []
sources: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:21:54Z
---

# Proof of L12988

***

Write `prim` for division of an integral row by its positive gcd, with positive
leading coefficient, and `non6(z)=|z|/(2^v2(z)3^v3(z))` for nonzero integers.

## Originals and complete prices

Put E=An+B. Since gcd(A,B)=1, gcd(A,E)=1. Conversely every positive rational
q=E/A in lowest terms determines the unique original `(A,E-An)`. At a cut,
the transported row is

    (a,b)=prim(2^t A, 3^s_t B-A C_t).

Its positive value is X_t+b/a=P_t q. Since the local row is primitive, this
positive rational has denominator exactly a. The formula for a_t follows by
cancelling powers of2 and3 in P_t q.

For two local rows (a,b),(c,d), write N=aX+b and M=cX+d and set
g=gcd(cN,aM). Their primitive zero-sum triple is

    (cN,-aM,aM-cN)/g.

Its complete price is the product of the three non6 coordinates, multiplied
by g/(ac). Since q'/q=(M/c)/(N/a)=R/S, one has cN/g=S and aM/g=R. Thus
g/(ac)=(N/a)/S=P_t q/S, proving both price identities in the statement.
The third coordinate is nonzero precisely when q!=q'.

For q=E/A reduced and R/S reduced, cross cancellation gives

    E'=ER/(gcd(A,R)gcd(E,S)),
    A'=AS/(gcd(A,R)gcd(E,S)).

If a prime outside2,3 divides S, it cannot divide R. Any part not cancelled
by E therefore increases its denominator exponent above that in A. Hence
V' divides V exactly when S0 divides U. Removing the cancelled factors
gives the stated U',V'. This is admission to an edge, not a price estimate.

## Expiry and finite branching

For every positive integer x, T(x)+1<=(3/2)(x+1). Thus

    a_t>=V 2^(t-e),
    X_t+1<=(3/2)^t(n+1),
    a_t^2/X_t^3 >= V^2 2^(-2e) (32/27)^t/(n+1)^3.

A fixed q can therefore pay its leading bound only at finitely many absolute
cut times. This conclusion needs no monotonicity of X_t and does not assert
that a row becomes unpaid only once.

At any allowed next cut, set Amax=floor(C_a X_t^(3/2)). A local positive
primitive row corresponds to integers a,N with

    1<=a<=Amax, 1<=N<=C_v a X_t, gcd(a,N)=1.

There are finitely many, and q'=(2^t/3^s_t)N/a determines its original uniquely.
Expiry bounds the possible next times; this count bounds the possible next
rows at each time. Adding source divisibility, price, support, full-pd or
freshness restrictions can only remove children. A vertex may retain its
whole history when a restriction needs it.

If a root has descendants of arbitrarily large depth, at least one of its
finitely many children has descendants of arbitrarily large remaining depth.
Iterate this selection to obtain an infinite compatible branch. Its strictly
increasing integer cut times tend to infinity. The converse is immediate.
A finite initial bank can be handled by first selecting a root of unbounded
depth. A uniform payment bound at one fixed initial cut makes such a bank
finite. An initial cost bound that varies with the requested horizon is
outside this statement.

## Controls and integrality

The dictionary uses one fixed ordinary n and its actual complete prefixes;
the row count uses integer local numerators. The cancellation algebra also
holds for native five, replacing3,non6 by5,non10. Its expiry calculation has
factor32/125<1, so this proof does not bound all possible next times there.
The result constructs no successor and invokes neither H2 nor leastness.
Signed-three cycles cannot supply divergent scales for a later consumer.
