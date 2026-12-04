---
name: theory/models_computation/L7975_finite_quotient_shadow_obstruction
desc: |
  L7975: A five-state native residue policy admits arbitrarily long finite paths with no divided native edge, but no infinite positive integer path.
tags: []
sources: []
id: L7975
statement: |
  There is a five-state policy on residues modulo81 for the native U,V
  maps of L7972 such that every finite true-phase word admits a positive
  integer path following the policy, with all values at least3, and no
  edge z -> z' has a native quotient edge q -> q' of the same kind with
  z=3q+r, z'=3q'+r' and r,r' in {-2,-1,0,1,2}. Nevertheless no infinite
  positive integer path with the true phase driver follows this policy.
status: proved
tier: 0
depends_on: [L7972, L7974]
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:18:14Z
---

# theory/models_computation/L7975_finite_quotient_shadow_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7975_finite_quotient_shadow_obstruction/_proof|_proof]]: A complete five-state congruence policy lifts every finite phase word and has positive return drift incompatible with an infinite integer path.

***

**Standing.** Author-recorded proof, tier 0; no independent or formal
verification. The [explicit policy and lifting argument](_proof.md) keep
one ordinary integer for each whole finite word. That integer may grow
with the word length. They do not supply an infinite ordinary integer.

**Dependency roles.**
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972 supplies the native digit guards and phase]].
[[theory/models_computation/L7974_finite_phase_memory_boundedness/_index|L7974 bounds any infinite integer path whose corrections follow this finite-memory policy]];
the policy's positive drift then excludes such a path.

The finite paths disprove repair by deleting a uniformly bounded prefix
before dividing the source by3 with remainder at most2. They do not
refute logarithmic native lifetime, because their entering integers vary.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py --correction-memory-only
```

The [[research/record_depth_duality/evidence/_index|finite checks]] construct
whole positive paths and check every native guard and quotient failure.

## Roadmap

The stated finite/infinite separation is proved at author standing.
[[research/record_depth_duality/annular_cycles/correction_memory|General correction histories and their signed defects]]
remain outside this particular policy and are not excluded.
