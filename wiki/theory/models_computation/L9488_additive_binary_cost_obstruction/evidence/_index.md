---
name: theory/models_computation/L9488_additive_binary_cost_obstruction/evidence
title: "Evidence for L9488"
desc: "Re-runnable exact integer and rational checks, with explicit finite scope and author standing."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:31:56Z
---

# Evidence for L9488

[[theory/models_computation/L9488_additive_binary_cost_obstruction/_index|..]]

[[theory/models_computation/L9488_additive_binary_cost_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9488_additive_binary_cost_obstruction/evidence/main.py
```

The checker reconstructs 384 literal integer blocks in 96 parameter
families, including every intervening valuation, both endpoint prefixes,
unit and halt guards, and avoidance of the explicit invariant W. It tests
405 exact one-window arithmetic-progression bounds, cyclic binary blocks
of lengths one through five for denominators 3^d with 1<=d<=9, and a
six-state permutation-reader control. The asymptotic block-extrema and
mean-head argument is in the proof; finite sampling does not establish it.

There are no cached-result inputs. The exact parameters and all assertions
are in `util/probe.py`. `util/support.py` loads the retained canonical
invariant definitions from L9487 by corpus-relative path. That dependency
does not rerun the older large cost census. Every obligation raises on
failure under both ordinary and optimized Python.

## Standing and limitations

These are author checks, not independent examination or formal verification.
The owning claim remains tier 0. No successful execution proves the Collatz
conjecture. Inputs are retained in the corpus; no private scratch path,
network access, or generated success log is required. The checker exits
nonzero on any failed obligation.
