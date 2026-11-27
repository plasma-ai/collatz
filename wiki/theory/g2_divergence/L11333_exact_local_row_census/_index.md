---
name: theory/g2_divergence/L11333_exact_local_row_census
title: An exact continued-fraction census of small local rows
desc: "All primitive rows with twice price times residual core below the state occur in a finite smooth-number continued-fraction census."
tags: []
sources: []
id: L11333
statement: |
  Let p be 3 or 5, X>=3 an integer, nonS(z)=abs(z)/(2^v2(z)*p^vp(z)),
  and P=max(a,abs(b)). All primitive integer rows (a,b), a>0,
  aX+b nonzero, with 2*P*nonS(aX+b)<X are exactly those obtained by
  enumerating S=2^u*p^v<=X^2, taking the reduced continued-fraction
  convergents a/K of S/X, setting b=S*K-a*X, and retaining precisely
  the rows with a>0, gcd(K,2*p)=gcd(a,b)=1 and 2*P*K<X.
  Terminal exact convergents are included. There are O((log X)^3)
  convergent candidates, without a bit-complexity assertion.
  At a prefix of one positive ordinary p-map source n, pull each row
  back to its primitive original (A,B), put E=A*n+B and
  Q=2^v2(E)/(A+abs(B)), N=P/Q. Every omitted row has N>=X/(2*n).
  Thus two census rows with the two least N and second N<X/(2*n)
  certify the global minimum product of two distinct original prices.
status: proved
tier: 0
depends_on: [L11328]
created: 2026-10-29T10:43:52Z
updated: 2026-10-29T10:43:52Z
---

# An exact continued-fraction census of small local rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11333_exact_local_row_census/_proof|_proof]]: Elementary completeness, endpoint exceptions, and exact ordinary-source price certificates for the local-row census.

[[theory/g2_divergence/L11333_exact_local_row_census/evidence/_index|evidence/]]: Independent exhaustive boxes for both native primes and nineteen exact ordinary-source price certificates.

***

**Standing.** Author-recorded, tier 0. The [_proof.md](_proof.md)
contains the elementary completeness argument, including the rational
approximation lemma and the exact-convergent exception. This is an
algorithm for a specified integer state, not an asymptotic statement
about the states of a divergent orbit.

**Dependency role.**
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328 supplies the ordinary-source normalization and quality bound]]
used only in the last assertion. The census itself is map-free.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/_index|paid-schedule construction uses the census to certify unrestricted local exclusions and separate intrinsic outputs from literal provenance]].

The strict test is $2PK<X$, including odd $X$. Replacing it with
$PK<\lfloor X/2\rfloor$ loses valid boundary rows: at $X=3,p=3$,
the rows $(1,-1),(1,0),(1,1)$ all have $PK=1$. The $(1,0)$ row
is a terminal exact convergent and has no next partial quotient.

## How to verify

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11333_exact_local_row_census/evidence/main.py
```

The evidence compares the census with independent exhaustive boxes and
computes exact certificates on nineteen unchanged-source cuts. No
cached search output is read. It does not test infinite-orbit supply.

## Roadmap

Completeness and the fixed-source exclusion threshold are proved at
author standing. Forcing two affordable literal originals at cofinal
cuts remains the separate open supplier problem.
