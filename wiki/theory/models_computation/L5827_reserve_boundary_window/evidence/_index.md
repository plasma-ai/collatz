---
name: theory/models_computation/L5827_reserve_boundary_window/evidence
desc: "Complete finite negative-head enumeration and independent full-versus-compressed inverse minimum comparisons."
tags: []
sources: []
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5827_reserve_boundary_window/evidence

[[theory/models_computation/L5827_reserve_boundary_window/_index|..]]

[[theory/models_computation/L5827_reserve_boundary_window/evidence/main.py|main.py]]: ...

***

The window computation enumerates every possible negative endpoint under
the proved potential bound and traverses its deterministic reverse path,
rejecting by a proved bound rather than by a convergence assumption or a
time cap. It reconstructs the windows for e=1,...,12 and compares 675
complete minima for K<=18, e<=6 and units 1,2,4,5,7,8,10,17,80.
It uses the exact query helpers of L5824, whose finite-rank comparison is
proved in L5822. Runtime is seconds; all arithmetic is integer or Fraction.
