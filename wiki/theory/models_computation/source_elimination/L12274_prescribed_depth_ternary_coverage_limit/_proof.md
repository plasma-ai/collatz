---
name: theory/models_computation/source_elimination/L12274_prescribed_depth_ternary_coverage_limit/_proof
title: "Prescribed-depth ternary coverage limit: proof"
desc: "A fixed E allowance cannot cover every original at every sufficiently large prescribed odd depth; early stopping and source-dependent depth remain possible."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# Prescribed-depth ternary coverage limit: proof

***

## Residues of ordinary sources

Let P=2*3^23. For distinct nonnegative j,j',

    H0(j)-H0(j')=+/-4*2^N(min(j,j'))*(2^(P*abs(j-j'))-1).

The elementary identity v3(4^k-1)=1+v3(k) gives

    v3(H0(j)-H0(j'))=24+v3(j-j').

It follows that for p>=24, H0(j) modulo 3^p depends exactly on j
modulo 3^(p-24). In particular the nonnegative integer representatives
0<=j<3^(p-24) give 3^(p-24) distinct source residues. Every one is
represented by an ordinary positive input; no infinite free ternary tail
is substituted for an integer.

## Words can cover only one residue each

For a word with p O and e E, the endpoint has the form

    F_W(H)=(2^(p+e)H-beta_W)/3^p,

with integer beta_W. Since 2 is a unit modulo 3^p, endpoint integrality
allows at most one H residue modulo 3^p for that word. Native admission
can only reduce this set. Ignoring positivity, canonicality and price
therefore gives a valid upper bound on the number of admitted sources.

A word ending O with p O and e E is determined by a composition of e
into the p gaps before the O letters. There are binom(p+e-1,e) such
words. For Emax=floor(3p/5)+C the total number is

    B(p,C)=sum_(e=0)^Emax binom(p+e-1,e)=binom(p+Emax,Emax).

No restriction on intermediate edits or their temporary arithmetic damage
has been used.

## Growth is too slow for every prescribed depth

For 0<z<1 the power series identity

    sum_(e>=0) binom(p+e-1,e) z^e=(1-z)^(-p)

follows by multiplying p copies of the geometric series. Since
z^e>=z^Emax for e<=Emax,

    B(p,C)<=z^(-Emax)(1-z)^(-p).

Take z=3/8. This gives

    B(p,C)<=(8/3)^C * [(8/3)^(3/5)*(8/5)]^p.

The exponential base is strictly less than 3, because

    8^8<3^8*5^5.

For every fixed C, therefore B(p,C)<3^(p-24) for all sufficiently
large p. There are more ordinary source residues than available words,
so some ordinary j has no admitted word in the class. This proves the
assertion. Exact integer binomial counts give the first strict shortfalls
at p=553, 788 and 1148 for C=0, 10 and 25, respectively; those finite
figures supplement the growth argument.

## The excluded quantifier exchange

This disproves the demand for one C and coverage of every j at every
sufficiently large prescribed p. It does not disprove

    for every j, there exists a source-dependent p and a paying word.

Nor does it bound from below the size of an unpaid residue set after
other branches have already stopped. A procedure may have settled many
sources before the compared depth. Consequently this is not a theorem
that every successful procedure must accumulate unbounded temporary
E debt, and it is not an obstruction to all source-dependent selection.

The argument uses exact residues of ordinary integers and a finite count
at each p. It supplies no termination conclusion and excludes none of
the 3x-1 or 5x+1 control cycles. Their full source words and original
prices would be additional requirements in any proposed application.
