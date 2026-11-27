---
name: theory/g2_divergence/L12996_recovery_lattice_closure
title: "Native recovery lattices and residual closure"
desc: "A different bounded recovery must lose shared native powers or use extra divisor content; recovery and positive-difference closure stays in a fixed rational lattice."
tags: []
sources: []
id: L12996
statement: |
  Let M=uP, N=vQ, D=M-N>0 be pairwise coprime positive integers,
  where P,Q are positive powers of different primes 2 and 3 and
  gcd(uvD,6)=1. Let m=u'P', m-d=v'Q'>0 be another such primitive
  triple, with gcd(u'v'd,6)=1. Write g=gcd(d,D), d1=d/g, D1=D/g,
  and L=gcd(P2,P2')gcd(P3,P3'), where P2,P3 and P2',P3' are the
  powers assigned to 2 and 3 in the two triples. For w=Dm/(dM),
  if M,m carry the same native prime then D1m-d1M=kL and
  w=1+kL/(d1M); otherwise D1m+d1N=kL and
  w=kL/(d1M)-N/M, for an integer k. Thus w!=1 and 0<w<=B imply
  (PQ/L)d1>=Q/((B+1)u). Separately, start with a positive rational
  q*=2^e0 3^f0 U0/V0, with U0,V0 coprime and prime to 6. Under
  operations q -> q m/d with positive integers m,d, gcd(m,d)=1,
  gcd(d,6)=1 and d dividing the nonnative numerator core of q,
  and positive differences of previously obtained values, every
  result lies in (2^e0 3^f0/V0) times the positive integers. If two
  such multipliers from q have denominators dividing its numerator
  core U and their nonzero absolute difference is less than 1,
  the positive difference of their outputs has numerator core <U.
  On a positive shortcut-three orbit with X_t/P_t bounded above,
  this closure cannot supply cofinally late rows satisfying fixed
  upper value and leading bounds P_t q<=C_v X_t and
  den(P_t q)<=C_a X_t^(3/2).
status: proved
tier: 0
depends_on: [L12988]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:15:36Z
---

# Native recovery lattices and residual closure

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12996_recovery_lattice_closure/_proof|_proof]]: Both native colorings give an exact recovery lattice; native valuations and nonnative denominators give a finite bounded closure.

[[theory/g2_divergence/L12996_recovery_lattice_closure/evidence/_index|evidence/]]: Portable original-row inputs for five small carriers, complete finite recovery banks, and off-fixture integer identity checks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary
integer and rational algebra. The finite recovery tests are ancillary and
do not prove a cofinal supplier or a statement about all paid operations.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 supplies the complete row convention and fixed-row expiry used in the application]].
The closure here permits arbitrarily many different nonnative primes, but
excludes introducing new native denominators. The latter exclusion is
essential: [[theory/g2_divergence/L12993_paid_affine_return_blocks/_index|L12993's supported affine schedules contain native denominator resets]].

## How to verify

Read the [proof](_proof.md), especially the hypotheses on the permitted
operations. From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12996_recovery_lattice_closure/evidence/main.py
```

The [evidence account](evidence/_index.md) declares the exact finite inputs,
coverage and support distinctions. Successful arithmetic does not promote
this author-recorded argument to independent verification.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/recovery_lattice|recovery analysis]]
uses this obstruction to rule out indefinite renewal by recoveries and
positive differences alone. Acquiring repeatedly paid native denominator
resets with actual source and coefficient support remains open. This is
not a refutation of L528 or of the full AF forcing statement.
