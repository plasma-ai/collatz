---
name: theory/g0_cycles/L1146_rotation_collision_geometry
desc: "Rotation collisions are controlled by the reduced denominator, with a sufficient class-energy certificate and an exact signed order-class sum."
tags: []
sources: []
id: L1146
statement: |
  For a primitive binary word w of length N, weight K>=1 and
  D=2^N-3^K>0, put q=D/gcd(D,rho(w)). Two rotations separated
  by an arc of length s and weight t have equal numerator
  residues modulo D iff q divides 2^s-3^t. In particular,
  adjacent rotations collide iff q=1. For any rotation-invariant
  family F of primitive words, sum_r h_F(r)(h_F(r)-1)<N(N-1)
  excludes integer cycles in F. For e dividing D, the sum of
  its character transform over characters of exact order e is
  N times the sum over necklaces in F of c_e(D/q), where c_e
  is the Ramanujan sum.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T18:50:08Z
---

# theory/g0_cycles/L1146_rotation_collision_geometry

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1146_rotation_collision_geometry/_proof|_proof]]: Rotation collisions are controlled by the reduced denominator, with a sufficient class-energy certificate and an exact signed order-class sum.

[[theory/g0_cycles/L1146_rotation_collision_geometry/evidence/_index|evidence/]]: Exact executable checks for L1146, with finite coverage and limitations.

***

**Standing.** Author-recorded proof, tier 0.
No independent mathematical review or Lean warrant is claimed.
The exact argument is in [_proof.md](_proof.md).



## Evidence

The checker verifies the arc rule on all primitive positive-conductor words through N=10, class propagation in the complete (16,10,3) family, and its exact signed order-class totals 1920,-48,-1920,48. It also checks the required literal controls. Runtime is normally seconds.
Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1146_rotation_collision_geometry/evidence/main.py
```

## Roadmap

The proposition's proof is complete at author standing.
[[research/g0_cycles/phase_sensitive_cycle_counting/_index|The phase-sensitive cycle argument identifies the remaining
uniform exclusion problem and the scope of this result]].
