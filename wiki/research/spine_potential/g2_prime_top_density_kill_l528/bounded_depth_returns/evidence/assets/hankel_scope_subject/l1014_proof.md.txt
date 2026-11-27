---
name: theory/g2_divergence/L1014_seed_certificate_characterization/_proof
title: Proof of unrestricted seed certificates characterize positive nonintegrality
desc: |
  L1014: arbitrarily strong dyadic linear certificates with no positive
  integer root exist exactly for two-adic seeds outside the positive
  integers. This is a coordinate equivalence, not a certificate supplier.
tags: []
sources: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:23:56Z
---

# Proof of unrestricted seed certificates characterize positive nonintegrality

***

Use the conventions of [[theory/g2_divergence/L1014_seed_certificate_characterization/_index|the statement]].

The congruence `B=-A R_M mod 2^M` proves the lattice formula and
its determinant. If nu=n>=1 and An+B is nonzero, ordinary integer
divisibility gives

```text
2^M <= |An+B| <= n(|A|+|B|).                           (1)
```

It rules out the asserted unbounded surplus.

If nu=p/q is rational in lowest terms with q>0 odd, and is not a
positive integer, the fixed pair `(q,-p)` has zero two-adic value and
no positive integer root. Its height is constant, so it works for
every M. This includes q=1 with p<=0.

Suppose nu is irrational. Let lambda_M be the Euclidean length of a
shortest nonzero vector of Lambda_M. These nested lattices have
`lambda_M->infinity`: otherwise some bounded nonzero integral vector
would belong to arbitrarily deep lattices, and hence to their
intersection. That would give A nu+B=0. A=0 forces B=0, and A!=0
makes nu rational, both impossible.

For completeness choose a shortest vector u in Lambda_M. It is
primitive as a lattice vector, since a nontrivial integral multiple
would not be shortest. It extends to a lattice basis u,v. Subtract
an integer multiple of u from v so that
`|u.v|<=||u||^2/2`. Minimality gives `||v||>=||u||` and therefore
the sine of their angle is at least sqrt(3)/2. Consequently

```text
||u||||v|| <= (2/sqrt(3)) 2^M.                         (2)
```

Every point of R^2 is within distance at most
`(||u||+||v||)/2<=||v||` of a lattice point: round its two basis
coordinates independently. Apply this to the point
`(1+2||v||,1+2||v||)`. The resulting lattice point (A,B) has A,B>=1
and `A+B<=2+6||v||<=2+8||v||`. Since ||v||>=1, (2) gives

```text
A+B <= (20/sqrt(3)) 2^M/lambda_M < 32*2^M/lambda_M.
```

Its surplus is greater than `log_2(lambda_M)-5`, which tends to
infinity. Both coefficients are positive, so it has no positive
integer root. This proves the converse without any condition on an
underlying parity tape.

The equivalence separates a consumer from a construction: selecting
these vectors by using a conclusion such as nu not being a positive
integer does not prove that conclusion for a specified tape. ∎
