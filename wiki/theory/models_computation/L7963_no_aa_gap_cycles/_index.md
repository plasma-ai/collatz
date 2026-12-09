---
name: theory/models_computation/L7963_no_aa_gap_cycles
desc: |
  L7963: Open cycle exclusion for the positive native gap graph above three with no adjacent A symbols.
tags: []
sources: []
id: L7963
statement: |
  Let G_A(d)=2*d/3 on positive multiples of3 and
  G_B(d)=floor((4*d+1)/3). There do not exist a nonempty finite
  word w over {A,B} and an integer d>=4 such that w has no cyclic
  occurrence of AA and its native trajectory starts and ends at d.
status: open
depends_on: []
created: 2026-10-27T18:45:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/models_computation/L7963_no_aa_gap_cycles

[[theory/models_computation/_index|..]]

***

**Standing.** Open.

The cyclic condition includes the last-to-first adjacency. Equivalently,
the graph with states $(d,\text{previous letter})$, $d\ge4$, and
native edges avoiding $AA$ has no directed cycle. This is open; no
asymptotic conclusion follows from a finite acyclic box.

Every critical driver avoids $AA$. If the statement holds, it forbids
repetition of an augmented state, allowing at most two visits to any
integer above three. The explicit small-state graph gives at most four
visits below four. Thus it would supply $V(M)\le4$ in
[[theory/models_computation/L7960_gap_residues_and_visit_bound/_index|L7960's conditional bound]],
and exclude infinite critical gap survival. It would still not imply
the logarithmic bound L7957, all-wide depth, or FAST.

**How to test.** The
[[research/record_depth_duality/evidence/_index|finite evidence]] constructs
every augmented state and native edge for $4\le d\le65536$ and
checks an acyclic rank on every edge. It also tests longer local critical
languages. The all-$B$ driver has unbounded positive paths, so this claim
is a cycle exclusion, not termination for the entire no-$AA$ language.

## Roadmap

[[research/record_depth_duality/gap_returns|The return equation and ranking obstruction]]
retain the integer divisibility problem. Finite residue affine rankings
fail; a return-specific valuation charge or another arithmetic cycle
argument remains to be found. Strict weakness relative to boundedness is
unknown and has not been independently confirmed.

The [[theory/models_computation/L7967_critical_square_gap_cycles/_index|critical-square supplier]]
restricts the word language further. Its
[[theory/models_computation/L7965_balanced_gap_annular_reduction/_index|annular sufficient condition]]
retains a deterministic native map, its original minimum and every
residue mask. Success at that restricted condition would not by itself
prove the present no-$AA$ claim.
