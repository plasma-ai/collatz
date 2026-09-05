---
name: research/spine_potential/excursion_obstruction_105_l28/doors/deep_partition_escape
desc: |
  Refutation approach to L28: escape the family-level kill by
  refining 105 mod 128 into deeper subclasses whose first-return
  windows behave differently. Walled: the window is decided at
  depth 7 and every refinement inherits it.
tags: []
sources: []
status: walled
created: 2026-07-23T13:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/excursion_obstruction_105_l28/doors/deep_partition_escape

[[research/spine_potential/excursion_obstruction_105_l28/doors/_index|..]]

***

**The approach.** The family-level claim -- run-based amortization is
dead for ALL trailing-ones gauges -- would break if a certificate could
refine 105 mod 128 into deeper subclasses on which the first-return
window behaves differently: a longer determined window, a different
valuation pattern, or an endpoint whose trailing-ones count escapes
t = 1 on some sublineage.

The wall is structural, not a search report: the
(B1) window of a class is determined by the class data alone, and a
subclass of 105 mod 128 at any deeper modulus runs the same four
determined blocks -- refinement can only EXTEND the window past block
4, never alter the first four valuations or the block-4 endpoint's
residue class 1 mod 4, which pins t = 1 there by (D1) (on
[[theory/spine_potential/L27_schema_v1_impossibility/_proof|L27's proof page]]).
So every subclass obligation over the first-return window fails
identically: there is no escape by depth. Honest judgment: the
structural argument is a one-line consequence of (B1) determination;
the machine probe over finitely many depths is a cross-check, not the
brick.

**Machine leg.** `evidence/main.py` (escape probe) recomputes the
determined window of every subclass of 105 mod 128 at depths 8 through
12: all inherit valuations (2, 1, 1, 1) with an endpoint class 1 mod 4.
