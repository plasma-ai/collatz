---
name: theory/g0_cycles/L2430_complete_short_return_fold/evidence
desc: "Exact short rows, every new fold type, finite candidate universes, complete grammar counts, gap identities and the unresolved numerical consumer."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:15:43Z
---

# theory/g0_cycles/L2430_complete_short_return_fold/evidence

[[theory/g0_cycles/L2430_complete_short_return_fold/_index|..]]

[[theory/g0_cycles/L2430_complete_short_return_fold/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2430_complete_short_return_fold/evidence/main.py
```

The full exact computation verifies the five affine rows, their necessary
residues and all six ordinary predecessor/fold combinations. It checks
every maximum in the expanded candidate universes at H=8,...,14, a
superset of actual closed sources. This is finite confirmation of the
written inequalities, not a coverage argument for larger heights.

The complete tile counts are checked against explicit labelled paths.
Seven retained rational cycles test the rank-break inequality and every
signed gap equation; the sign, multiplier, nesting and alias controls
remain intact. The finite consumer recomputes all 10379 numerical
candidates and its 90 unresolved survivors. This last computation records
a failed exclusion attempt, not a theorem excluding those periods.

All required checks use the shared Checker and remain active under
optimized Python. The written proof supplies the universal fold and
grammar argument. No computation here gives independent verification,
ordinary realization of a rational control, or whole-cycle exclusion.
