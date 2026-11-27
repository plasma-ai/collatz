---
name: theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction
desc: "A literal ternary capture family crosses binary holes, while reverse-minimum lifts defeat every fixed direct inverse depth."
tags: []
sources: []
id: L5856
statement: |
  Let S and P,U,V be the literal nonnegative index map and inverse
  letters. The word W=PUPUU V^9 is legal exactly on n=155176 mod531441
  and sends each positive n in that class to the nonnegative integer
  m=(524288n-206321)/531441<n. For n_h=8^(2^h)-3 with h odd, this
  guard holds exactly for h=32101 mod39366. Conversely, 7 has no smaller
  inverse ancestor. For each E>=0 and every n>=7 congruent to 7 mod3^E,
  no inverse word with at most E U/V letters, however many P letters it has,
  ends below n. For every E>=3 there is a unique odd h class modulo
  2*3^(E-3) with n_h=7 mod3^E; it intersects every odd binary h class
  modulo a power of 2 in an infinite ordinary integer progression.
  Thus any fixed direct inverse budget, even combined with the binary-depth16
  catalogue of L5854, leaves infinitely many actual n_h unresolved.
  The actual family member n_1=61 has no smaller inverse ancestor even
  without a depth bound. None of these obstructions excludes forward capture.
status: proved
tier: 0
depends_on: ["L5854"]
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T05:02:06Z
---

# theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction/_proof|_proof]]: Exact argument and scope for L5856.

[[theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction/evidence/_index|evidence/]]: Executable author checks for L5856.

***

The [proof](_proof.md) supplies the exact argument. Standing is
author-recorded, tier 0; no independent review or formal verification is claimed.

The obstruction is to a precise bounded inverse query, with actual integer witnesses. The positive supplier and the obstruction both require literal arithmetic guards.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/_index|recursive construction]] distinguishes this
result from universal capture and outer termination. The
[[theory/models_computation/recursive_capture/L5856_mixed_guard_obstruction/evidence/_index|executable evidence]] states its exact finite domains.

## Roadmap

The stated result has no remaining author proof gap. The outer capture
construction remains open; this result supplies only the interface stated above.
