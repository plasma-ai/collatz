---
name: theory/models_computation/L7709_guarded_sequential_feature_obstruction
title: "A balanced feature witness excludes a guarded sequential rank machine"
desc: "Two explicit ternary machines refined by the residue modulo eight have an exact 228-edge zero feature combination."
tags: []
sources: []
id: L7709
statement: "Let M be the reachable product of the two ternary transition tables projective_0.json and projective_1.json and the modulo-eight table mod8.json retained under this claim's evidence/assets. Start all three machines at state zero. M has 230 states. Let Phi(n) count its 690 state-digit transitions on the canonical most-significant-first ternary word of n and record its 230 final-state indicators, with Phi(1)=0. There are 228 literal unit edges (n_i,T(n_i)), 1<n_i<=1990, and positive integer coefficients a_i such that sum_i a_i(Phi(n_i)-Phi(T(n_i)))=0 in all 920 coordinates. Consequently no finite lexicographic tuple of arbitrary real linear forms in Phi strictly decreases on every unit edge; nor can a scalar such form be weak on all unit edges and strict on every edge of either parity."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T12:10:43Z
---

# A balanced feature witness excludes a guarded sequential rank machine

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7709_guarded_sequential_feature_obstruction/_proof|_proof]]: A positive sum of lexicographically positive differences cannot be the zero vector.

[[theory/models_computation/L7709_guarded_sequential_feature_obstruction/evidence/_index|evidence/]]: Three transition tables and a positive 228-edge integer combination certify the fixed-machine obstruction.

***

Here \(T\) is the halted shortcut \(3x+1\) map, and a unit means
\(3\nmid n\). The tables and the full coefficients are part of the
statement, identified by their paths, and are checked from the tree.
Transition weights include the separate start transitions, so leading-digit
weights are covered. The terminal override at one is part of the feature map.

The [proof](_proof.md) reduces the obstruction to an exact integer vector
identity. The [evidence](evidence/_index.md) reconstructs the product and
checks every coordinate using integers, with no optimizer. The largest
target is 2963 and the largest coefficient is 1237117200138479.

**Standing and verification.** Author-recorded proof with exact executable
evidence, tier 0. The two tables arise by projective determinization of an
explicit failed tropical model; that model and the closure equations are
also retained. The obstruction itself needs only the three tables and the
literal-edge identity.

## Roadmap

The fixed 230-state structure and its 44-state joint projection are excluded
for the stated linear feature tuples. This is a balanced relation between
features of distinct integers, not a positive-integer Collatz cycle.
[[research/models_computation/automatic_order_compatibility/sequential_ranks|Different transition structures, infinite projective orbits and general matrix ranks]]
remain open.
