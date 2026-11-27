---
name: theory/g0_cycles/L2665_one_height_isolation
desc: "The positive ordinary determinant exceeds every legal one-height power difference, so each such repair interval has at most one hit."
tags: []
sources: []
id: L2665
statement: |
  For integers K>=2 and A with 2^A>3^K, D=2^A-3^K satisfies
  D>2^(A-K). More generally, for any positive word of length K and
  total A and any odd admission modulus E coprime to 3 with
  E>2^(A-K)-1, changing one native prefix height has at most one
  value that both keeps all letters positive and makes the full carry
  zero modulo E. At ordinary positive counts E=D this applies to every
  profile. In particular an already admitted positive source word has
  no other admitted word obtained by changing one native height.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:26:19Z
---

# theory/g0_cycles/L2665_one_height_isolation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2665_one_height_isolation/_proof|_proof]]: Exact small counts and a qualified logarithmic tail bound the determinant; positive letters bound each one-height interval.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0, consuming
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective bound]]
with its published-source qualification. No independent verification
or Lean warrant is added. See [_proof.md](_proof.md).

**Conventions.** The carry uses multiplier 3. Changing phase zero is
allowed; common normalization multiplies the carry by a power of two
and does not change admission. Negative heights use inverse powers
modulo E. The assertion is uniqueness, not existence, and does not
exclude a useful repair of a different source-derived profile.

The [[research/g0_cycles/trace_integrality/cofactor_slices/row_profiles|full row defect law]]
identifies the residue that a successful repair must meet. The
[[research/g0_cycles/trace_integrality/cofactor_slices/coupled_repair|coupled-height consumer]]
is not reduced to separate one-height solvability. The
[[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|evidence contract]]
retains the exact finite and tail checks, run with:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_slices/evidence/main.py
```

## Roadmap

The uniqueness theorem is complete at author standing. Forcing a hit
from an actual ordinary source remains open.
