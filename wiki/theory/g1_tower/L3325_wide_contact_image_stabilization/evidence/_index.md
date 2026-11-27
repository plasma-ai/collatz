---
name: theory/g1_tower/L3325_wide_contact_image_stabilization/evidence
desc: |
  Exact integral-kernel images test the degree bound, signed and unit
  evaluations, and retained roots at the same integer.
tags: []
sources: []
created: 2026-10-28T15:50:00Z
updated: 2026-10-28T16:36:45Z
---

# theory/g1_tower/L3325_wide_contact_image_stabilization/evidence

[[theory/g1_tower/L3325_wide_contact_image_stabilization/_index|..]]

[[theory/g1_tower/L3325_wide_contact_image_stabilization/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3325_wide_contact_image_stabilization/evidence/main.py
```

The driver reconstructs 336 unrelated rational-jet cases. It uses the
eight contact pairs (1,1),(1,3),(2,2),(2,3),(3,2),(3,4),(4,3),(5,5),
seven coprime evaluation pairs (2,3),(8,9),(5,4),(-4,9),(1,1),(-1,2),
(4,1), and six deterministic jet lists in each case. Denominators include
5 and 7, so they are not restricted to primes of the evaluation point.
For each case the complete integral coefficient kernel is computed by
an integer unimodular Hermite transformation. The index and equality of
the three image lattices at N=p+q,p+q+1,p+q+2 are checked exactly.

Another 54 rational-jet cases impose f_0=0 and g_0=1/t, for t=2,3,6,
six contact pairs and three signed or positive evaluation pairs. They
check the exact index and image equality at degrees p+q-1 and p+q.
Eight rational-function controls at M=1,7 retain an exact root while
having the same normal constants f_0=0,g_0=1/2.

The driver also checks the rank-one counterexample at p=q=1,N=1 and
constant-jet root controls at M=1,7,-1. The latter keep the entire
Bezout-polynomial lift, rather than discarding the zero value. They are
algebraic root controls, not claims that an arbitrary rational jet is an
infinite Collatz orbit.

Arithmetic uses integers, rational fractions, and python-flint. Expected
runtime is a few seconds and memory is below 1 GiB. There is no quick mode
and no cached output is required. Failure is nonzero even under Python -O.
The finite checks support the exact computations; the universal statement
rests on the written local pairing proof. No cofinal price or independent
review is established by running this driver.
