---
name: theory/models_computation/L7953_pole_height_obstruction
desc: |
  L7953: bounded-real rational-pole potentials are infinite below
  denominator penalty one, equal size at one, and have unbounded
  native reset drift above one. Finite pole lists also miss resets.
tags: []
sources: []
id: L7953
statement: |
  For M>=1, real beta and positive integer x define H_beta(x) as the
  supremum of v2(3^k*x+b)-beta*k*log2(3), over integers k>=0 and
  1<=b<=M*3^k, requiring 3 not to divide b when k>0. Then H_beta(x)
  is infinite for beta<1 and equals log2(x+M) for beta=1. For beta>1
  it is finite. Fix an odd n>=1 with D=2^(n+1)+1>3M. For odd B
  tending to infinity, x_B=(2^(B+n+1)-D)/3 and y_B=2^B-1 are
  positive integers joined by one odd shortcut 3x+1 step followed
  by n even steps. Uniformly over all denominators in the supremum,
  H_beta(x_B)<=max(0,2-beta)*B+O(1) and H_beta(y_B)>=B. Therefore
  for every alpha>0, log2(x)+alpha*H_beta(x) has unbounded increase
  along these fixed-length native segments. Likewise, for any finite
  set S of rational numbers with odd denominators containing -1,
  log2(x)+alpha*max_{p in S} v2(x-p), alpha>0, or a finite linear
  combination with positive coefficient at -1, has unbounded increase
  on such a family for an appropriate odd n. Values at any positive
  poles are omitted; all sufficiently large family members avoid them.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T13:35:37Z
---

# theory/models_computation/L7953_pole_height_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7953_pole_height_obstruction/_proof|_proof]]: Uniform native reset families and the complete denominator-penalty
trichotomy for bounded-real rational poles.

***

The [proof](_proof.md) covers the infinite denominator supremum directly.
A bounded denominator search cannot certify its value, particularly at the
critical penalty where the supremum is attained only as a limit in general.

**Standing.** Author-recorded proof, with the native reset and irrational
rotation arguments included. No independent review or formal verification
is claimed. Exact reset checks in the
[[research/record_depth_duality/evidence/_index|research evidence]]
test the constructions for several parameters; they do not replace the
uniform proof.

**Scope.** These are obstructions to uniform local upper-drift inequalities
for the stated positive-credit potential families. The reset prefix may be
a downward excursion. No theorem excludes a potential restricted to record
times, a history-dependent charge, or a proof of the record-rate statement
by a different mechanism. The result does not establish an unbounded orbit.

## Roadmap

The stated potential obstructions are proved. The remaining coefficient-three
record-rate input is stated in
[[research/record_depth_duality/fast|the FAST sketch]].
