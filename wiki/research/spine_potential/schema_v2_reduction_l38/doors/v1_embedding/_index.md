---
name: research/spine_potential/schema_v2_reduction_l38/doors/v1_embedding
desc: |
  Door (walled): read schema v1 as a special case of schema v2, so
  that v1's emptiness theorems would transfer upward for free. Walled
  by two exact witnesses: v1's residue-indexed gauges fall outside
  (P), and class-indexed window lengths are not symbol-reading. Only
  the narrower conjunct survives: fixed-length GLOBAL rules are the
  bounded special case.
tags: []
sources: []
status: walled
created: 2026-07-23T12:30:00Z
updated: 2026-10-07T20:57:06Z
---

# research/spine_potential/schema_v2_reduction_l38/doors/v1_embedding

[[research/spine_potential/schema_v2_reduction_l38/doors/_index|..]]

***

**The approach.** Exhibit the v1 schema (residue-gauged potentials
n * gamma(n mod 2^tau) with fixed per-class window lengths L_c; see
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]]) as a special
case of schema v2. The prize: v1's emptiness theorem
([[theory/spine_potential/L27_schema_v1_impossibility/_index|L27]]), and the
excursion obstruction proved on v1's block algebra
([[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]], a kill of
first-return windows for t-gauges, not an emptiness theorem), would
transfer to the corresponding v2 fragment
with no new work, and the v2 schema could be described as "v1 plus
stopping rules" -- one schema, one hierarchy.

**The wall.** Two exact witnesses, both checkable in a line of
arithmetic, and the wall is a theorem-level fact about the
definitions rather than a judgment call:

- *Residue gauges fall outside (P).* A v2 potential reads
  n^alpha * g(t(n)) -- the gauge sees only the trailing-ones value.
  The residues 1 and 5 mod 8 share t = 1 but are distinct v1 gauge
  arguments mod 8: any gamma with gamma(1) != gamma(5) has no
  representation g(t(n)) at all. The v1 gauge class is not a
  sub-class of (P); it is transverse to it.
- *Class-indexed lengths are not symbols-only.* A v1 certificate may
  assign different window lengths to classes whose determined symbol
  prefixes agree. The classes 3 and 11 mod 16 share the determined
  prefix (t = 2; then v = 1, t = 1): a rule with L_{3 mod 16} = 1 and
  L_{11 mod 16} = 2 stops at different depths on identical symbol
  streams, so no stopping rule S reading (v,t)-prefixes alone
  realizes it, whatever tie-break is tried. (S) is a real
  restriction, not a re-notation.

**What survives.** The repaired conjunct of the statement: rules that fire at
one fixed global length L are symbol-reading (the prefix length is a symbol
datum), and for them (O1) is immediate -- so *fixed-length global rules* are the
bounded special case of schema v2. The two schemas overlap there and only there:
v2 with unbounded symbol-reading rules is genuinely new territory, which is why
L27's emptiness does not settle it, and why the firing obligation (O1) carries
the arithmetic wall
([[research/spine_potential/schema_v2_reduction_l38/doors/firing_wall/_index|firing wall
door]]).
