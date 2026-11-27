---
name: theory/g0_cycles/L11058_bounded_occupancy_many_valleys
desc: "An exact rational full-U block family has bounded reciprocal occupancy and arbitrarily many strict boundary valleys."
tags: []
sources: []
id: L11058
statement: |
  Use the literal A/B maps formed from L2729's paired anticycle by
  prepending eleven or twelve fixed edges. Put lambda=3^27/2^43,
  kappa=3^28/2^44 and rho=lambda*kappa>1. For every integer k>=1,
  let d0 be the least positive odd integer with rho^k*lambda^d0<1
  and put d=d0+2. The odd block word (AB)^k A^d has a positive
  closed rational full-U source. Its cyclic sequence of J=2k+d
  boundary S values has exactly k strict local minima, whereas
  O=sum_(i=0)^(J-1) min(S)/S_i is bounded by a constant independent
  of k. Thus bounded weighted occupancy does not bound the number
  of boundary valleys on this rational full-U domain. Ordinary S
  and physical primitivity are not assumed.
status: proved
tier: 0
depends_on: [L2729]
created: 2026-10-28T23:40:00Z
updated: 2026-10-28T23:44:47Z
---

# theory/g0_cycles/L11058_bounded_occupancy_many_valleys

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11058_bounded_occupancy_many_valleys/_proof|_proof]]: An expanding sequence of AB pairs followed by a contracting A run has bounded reciprocal mass but arbitrarily many valleys.

[[theory/g0_cycles/L11058_bounded_occupancy_many_valleys/evidence/_index|evidence/]]: Exact constructions at three parameter values check closure, the root of the minimum, valley counts and the geometric occupancy bounds.

***

The [_proof.md](_proof.md) gives the closed starting value and two geometric
sums. The result refutes a geometry-only step from small reciprocal
occupancy to a bounded number of valleys. It does not refute an implication
that additionally requires ordinary S.

**Dependency roles.**
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|L2729 supplies the literal anticycle, its reflected concatenation, and the A/B affine maps]].

**Standing.** Author-recorded proof, tier 0. Exact first tests at
$k=10,100,1000$ reconstruct the rational source, its minima and occupancy
bounds. Each tested source omits ordinary S. No claim of an ordinary
counterexample or independent review is made.

## How to verify

Read the proof and run from the repository root
`uv run --no-sync python -O wiki/theory/g0_cycles/L11058_bounded_occupancy_many_valleys/evidence/main.py`.
The [evidence index](evidence/_index.md) specifies the finite checks.

## Roadmap

The stated family has an author proof. The
[[research/g0_cycles/full_u_weighted_selection/occupancy|ordinary-source sketch]]
retains the missing arithmetic restriction; weighted occupancy alone does not
supply the unweighted valley-count input of a few-minima argument.
