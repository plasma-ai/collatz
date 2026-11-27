---
name: theory/g1_tower/L3884_arithmetic_bellman_oscillation
desc: Every separated carry Bellman potential must oscillate in each arithmetic progression; continuous phase and finite valuation profiles fail.
tags: []
sources: []
id: L3884
statement: |
  Fix integer h>=1 and 0<epsilon<1 on the positive prime-to-six carry
  graph with edges 2^K n=3^D m+C, D,K>=h, C positive prime to six,
  weighted by w=(1-epsilon)K-log2 C-epsilon log2(n/m). If a finite
  nonnegative function V satisfies w(m,n)<=A+V(m)-V(n) on all edges
  for some finite A, then in every class r modulo Q with 6 dividing Q
  and gcd(r,6)=1, liminf V(m)/log2 m<=epsilon and
  limsup V(m)/log2 m>=1 as m tends to infinity in the class.
  In particular V cannot have a continuous asymptotic profile
  V(m)/log2 m=F_r({log2 m},{log3 m})+o(1) on such a class.
  Adding any finite list of valuations v_p(P(m)) of fixed nonzero
  integer polynomials to a finite residue and continuous phase profile
  cannot provide a Bellman potential, since those tests can be fixed
  on a refined class. No unrestricted potential is ruled out.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:33:15Z
updated: 2026-10-27T18:34:48Z
---

# theory/g1_tower/L3884_arithmetic_bellman_oscillation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3884_arithmetic_bellman_oscillation/_proof|_proof]]: Opposed fixed-toll integer families force incompatible height slopes and intersecting continuous logarithmic phase constraints.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
elementary and has no published arithmetic premise. No independent
whole-statement review or formal verification is claimed.

**Scope.** The finite valuation clause concerns continuous phase profiles
on each fixed feature class, with an error o(1) as the bank grows. It does
not cover infinitely many tests, a discontinuous profile on unbounded data,
or arbitrary functions of the integer bank.

**How to verify.** Read the exact growth and contraction progressions in
the [proof](_proof.md), including their prime-to-six guards. From the
repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/separated_potentials/evidence/_index|finite examples]] check their arithmetic;
the density and asymptotic conclusions are proved symbolically.

## Roadmap

The specified regular potentials fail. The
[[theory/g1_tower/L3883_finite_entry_potential_obstruction/_index|optimal finite-entry repair]]
also fails at its stated scope. The
[[research/spine_potential/g1_tower_kill_l527/separated_potentials/_index|uniform cycle bound]] remains open.
