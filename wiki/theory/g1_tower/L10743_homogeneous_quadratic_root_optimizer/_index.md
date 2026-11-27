---
name: theory/g1_tower/L10743_homogeneous_quadratic_root_optimizer
desc: "Homogeneous positive prefix quadratics have exact full content and an exact finite optimizer over all coprime rational parameters."
tags: []
sources: []
id: L10743
statement: |
  Fix sigma>=0,N>=1, a=3^sigma, b>0 odd with gcd(a,b)=1, and C>0
  odd with gcd(C,3)=1. Suppose one positive integer M satisfies
  aM+b=2^N n with n positive odd. Put Q=2^N C and U=aX+b.
  For every coprime pair (u,v) define P=(uU+vQ)^2+2v^2 U^2,
  epsilon=1 if u,v are both odd and zero otherwise, and p=1 if u
  is even and zero otherwise. Then v2(P(M))=2N+epsilon and
  content(P)=2^p 3^L c, where
  L=min(sigma,v3((ub+vQ)^2+2v^2 b^2)), c=gcd(C,u^2+2v^2).
  Its norm H equals the maximum of
  ((a+b)u+Qv)^2+2(a+b)^2v^2 and
  ((b-a)u+Qv)^2+2(b-a)^2v^2. Hence its primitive ratio is
  2^(2N+epsilon)3^L c/H.
  Its maximum over all coprime (u,v) is exactly the maximum of
  2^(2N+p_u p_v)3^l c/H_min over 0<=l<=sigma, divisors c of C,
  roots rho_3^2=-2 modulo 3^l, rho_c^2=-2 modulo c, and nonzero
  parity classes (p_u,p_v), where H_min is the full minimum on
  u=(rho_3-Q/b)v mod 3^l, u=rho_c v mod c and the specified parity.
  Modulus one imposes no restriction. Every minimum exists and is
  effectively computable by exact two-dimensional convex minimization.
  For v!=0 P is strictly positive on R; for v=0 its only root is negative.
  These finite optimizer statements assert no cofinal H1 bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:11:54Z
---

# theory/g1_tower/L10743_homogeneous_quadratic_root_optimizer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10743_homogeneous_quadratic_root_optimizer/_proof|_proof]]: Complete author argument with every source, denominator, content and scope condition retained.

***

**Standing.** Author-recorded, tier0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant.

**Significance.** The
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|original-source construction sketch]] uses this result
at its stated scope. It does not prove L527 or supply a uniform cofinal
estimate on one actual H1 source.

**Integrality and controls.** The integer-polynomial consumer uses one
fixed positive ordinary integer and a nonzero actual value. Finite parity
realizers, rational sources and 2-adic words do not replace that hypothesis.
The algebraic statements do not exclude the inhabited signed or quinary
controls; no positive-three H1 selector is silently transferred to them.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/finite_tests|exact finite comparisons]]. From the repository
root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/evidence/main.py
```

The finite tests check complete original coefficients, content, norm and
source precision. The general statements rely on the proof, not a census.

## Roadmap

The stated algebraic or conditional estimate is proved at author standing.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/priced_sections/_index|cofinal original gain and arbitrary-H1 selection]]
remain open; no strictly weaker keystone classification is asserted.
