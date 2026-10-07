---
name: research/spine_potential/schema_v2_reduction_l38/doors/finite_model_attacks
desc: |
  Door (walled): refute the reduction by finite-model search --
  encode the schema semantics over small deterministic symbol systems
  with non-convergent orbits and hunt for a certificate they wrongly
  accept. The search closes every crack; the two places a crack could
  live are exactly the two absorbed repairs (direct-to-1 suppositions
  and inclusive thresholds), re-derived as necessary. Designs
  preserved for re-attack.
tags: []
sources: []
status: walled
created: 2026-07-23T12:30:00Z
updated: 2026-10-07T20:57:06Z
---

# research/spine_potential/schema_v2_reduction_l38/doors/finite_model_attacks

[[research/spine_potential/schema_v2_reduction_l38/doors/_index|..]]

***

**The approach.** The reduction quantifies over certificates, so it
is refutable in principle by a single object: one valid schema-v2
certificate for a deterministic system whose orbits provably do NOT
all reach 1. Encode the schema semantics -- rules reading symbol
prefixes, partitions, thresholds, gauges, margins -- as executable
predicates over small systems (single-digit state counts suffice for
the structural cases: 2-cycles, 3-cycles, tails into cycles, and a
direct-jump-to-1 system probing the Step-2 supposition), then search
certificate space exhaustively: rule tables (memoryless, capped,
adaptive on the start symbol, never-firing, empty-prefix-firing) x
partitions (by symbol, singletons) x per-class threshold grids x
gauges x alpha x q. Any single pass on a bad system refutes the
theorem; a good control system must still admit a certificate, or the
encoding is vacuous.

**The wall.** The search returns zero passes on every bad system
while the control passes, and the kills aggregate structurally to the
three obligations: deterministic window boundaries from a cycle stay
on the cycle, the Phi-ratios around the cycle multiply to 1, so some
window has ratio >= 1 > q -- its start is either covered ((O2)
breaks) or below threshold, forcing the cycle under N* where (O3)
breaks; and rules that never fire break (O1). The two places a crack
could have lived are exactly the two repairs absorbed into
[_proof.md](../../../../../theory/spine_potential/L38_schema_v2_reduction/_proof.md):

- *Direct-to-1 orbits* (Step 2's explicit double supposition): a
  system that jumps to 1 without entering (1, N*) probes exactly the
  case a sloppier supposition drops; the proof settles it before the
  descent starts.
- *Inclusive thresholds* (Remark 3): a 9-state system with a 7 <-> 9
  cycle, singleton classes, and the threshold 7 parked ON the
  violating window's start is accepted under the strict reading and
  provably never sends 7 to 1; the inclusive reading kills it at
  (O2). This witness makes the strict-reading variant of the
  statement false, not merely unproved -- the repair is necessary,
  not stylistic.

Secondary probes -- restart semantics of (S) on fresh windows
(deterministic, first-stop, symbol-only re-verified along real
orbits) and the first-stop/any-stop ambiguity (harmless; the
definition pins first-stop, and any-stop obligations are a superset)
-- also close.

**What survives.** The attack design itself, as the standing
falsification protocol for this claim: any future strengthening or
re-statement of the reduction should be re-run against the same
finite-model battery before it is relied on (bad systems with cycles
and tails; empty-prefix and never-firing rules; threshold grids
straddling the sup-achieving class). The wall is honest judgment
about search exhaustion within its finite scope -- zero hits over the
enumerated certificate space -- backed by the theorem for the two
repaired corners; it is not a claim that no infinite-scope attack
exists. The search harness and its pass counts are not retained in
this repository: L38's card describes the independent review that ran
the finite-model search, with no report, grade or verification record
filed, so the zero-pass outcome above is described, not recorded, and
warrants no tier. Only the checker-level fragments are executable:
[[theory/spine_potential/L38_schema_v2_reduction/evidence/_index|L38's
evidence/main.py]] keeps them falsifiable (mutation legs: corrupted
windows, sub-bound margins, gauge gaps, overlaps).
