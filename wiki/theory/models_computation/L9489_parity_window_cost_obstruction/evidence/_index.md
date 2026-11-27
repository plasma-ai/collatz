---
name: theory/models_computation/L9489_parity_window_cost_obstruction/evidence
title: "Evidence for L9489"
desc: "Re-runnable exact integer and rational checks, with explicit finite scope and author standing."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:31:56Z
---

# Evidence for L9489

[[theory/models_computation/L9489_parity_window_cost_obstruction/_index|..]]

[[theory/models_computation/L9489_parity_window_cost_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9489_parity_window_cost_obstruction/evidence/main.py
```

The checker reconstructs 93 literal predecessor families and fifteen
same-length expanding-edge families, with exact integer arithmetic and
explicit invariant and unit guards. The largest parity window has 158282
bits; its long zero segment is checked by an exact valuation jump. It also
checks the affine register identity on 4097 ordinary odd inputs, the
whole-source window shift on 3928 pairs, fixed-modulus counterexamples,
and the small-reader and joint-feature failures described in the
[[research/models_computation/odd_normalized_binary_costs/parity_windows|parity-window construction]].

There are no cached-result inputs. `util/families.py`, `util/registers.py`
and `util/finite_readers.py` generate their exact parameters. The latter
uses exact rational replay of any linear-programming certificate; floating
answers alone do not pass. `util/support.py` loads the retained invariant
definitions and exact linear arithmetic from L9487 by corpus-relative
path. Every obligation remains active under optimized Python. These finite
checks calibrate the formulas; the arbitrary-state one-cycle-rate
contradiction is the analytic proof, not a finite enumeration.

## Standing and limitations

These are author checks, not independent examination or formal verification.
The owning claim remains tier 0. No successful execution proves the Collatz
conjecture. Inputs are retained in the corpus; no private scratch path,
network access, or generated success log is required. The checker exits
nonzero on any failed obligation.
