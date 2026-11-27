---
name: theory/models_computation/L5054_odd_run_reflection
desc: An exact reflection pairs each odd return-map index with a smaller or larger co-orbit index and divides its odd-run peak potential by three in the descending case.
tags: []
sources: []
id: L5054
statement: |
  Let S(n)=(3n+1)/2 for odd n, S(n)=3n/4 for n=0 mod 4,
  and S(n)=(n-2)/4 for n=2 mod 4, on nonnegative integers.
  For odd n>0 write n+1=2^h q with q odd and Y=3^h q-1.
  If Y=2 mod 4, then S^(h+1)(n)=S^h((n-1)/2), and the
  guarded path consisting of h+1 forward steps followed by
  U,V,...,V (h-1 copies of V), where U(y)=4y/3 and
  V(y)=(2y-1)/3 with their integer guards, ends at (n-1)/2
  and has maximum Y. If Y=0 mod 4, then
  S^(h+1)(n)=S^(h+2)(2n+1), and 2n+1 is in the preceding case.
  The potential Psi(x)=(x+1)(3/2)^v_2(x+1) is unchanged by
  an odd S-step and satisfies Psi((n-1)/2)=Psi(n)/3.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# theory/models_computation/L5054_odd_run_reflection

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5054_odd_run_reflection/_proof|_proof]]: Explicit odd-run formulas and guarded inverse replay prove the reflection and its peak-potential identities.

***

The [proof](_proof.md) gives every intermediate integer and inverse guard.
The descending case supplies certificates with unbounded depth, so it is
not subject to a fixed-word obstruction. It does not cover all odd starts:
the other case pairs the index upwards.

**Area frame.** The [[theory/models_computation/_index|models and computation
chapter]] studies exact index relations. The
[[research/basin_section_rigidity/stateful_descent/_index|stateful descent
sketch]] uses this reflection as one probe and records why repeated upward
cases defeat its proposed compensation rule.

## Standing and evidence

Author-recorded proof, tier 0. The
[[research/basin_section_rigidity/stateful_descent/evidence/_index|finite
evidence]] replays both cases, the required difficult starts, and four
native control basins. It also checks that the reflection gives an already
available section normalization, rather than a new finite-span relation.

## Roadmap

The stated identity has no remaining author proof gap. Universal capture
after repeated upward cases remains open in the linked sketch.
