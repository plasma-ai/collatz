---
name: theory/models_computation/L9490_base_six_cost_census/evidence
title: "Evidence for L9490"
desc: "Re-runnable exact integer and rational checks, with explicit finite scope and author standing."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:31:56Z
---

# Evidence for L9490

[[theory/models_computation/L9490_base_six_cost_census/_index|..]]

[[theory/models_computation/L9490_base_six_cost_census/evidence/main.py|main.py]]: ...

[[theory/models_computation/L9490_base_six_cost_census/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9490_base_six_cost_census/evidence/main.py
```

The default check reconstructs the complete canonical carry product for
every one- and two-state table. It checks all 4032 reachable two-state
tables, with 64 unreachable-second-state tables reduced to the one-state
case. It replays all rational Farkas multipliers against newly generated
inequalities, not stored success labels. The fixed-table duals, both
directions of bounded-language equality, actual native cycles, the
eight-odd-edge path, and a failed four-state candidate are also checked.
The full census usually takes under a minute. `--quick` checks only 256
census tables and explicitly reports reduced coverage; it retains all
fixed controls and is insufficient for the full theorem.

Retained input roles:

- `assets/two_state_duals.json.gz`: all table codes and exact rational duals.
- `assets/fixed_duals.json`: exact tables and duals for the seven named unit
  structures, an unfiltered native structure, and the two native controls.
- `assets/four_state_candidate.json`: exact weights, sixty seed sources,
  and the actual failing edge 110 to 55. The checker reevaluates every cost.
- `assets/search_instances.json`: reproducible search parameters and observed
  solver outcomes. These reports are not premises of the census; UNKNOWN
  proves neither existence nor nonexistence and timeouts need not reproduce
  identically on a different host.

`util/radix.py` constructs the exact product, potentials and coefficient
maps. The dual replay in `main.py` uses only integers and Fractions.
`util/checks.py` includes nontrivial positive controls for both halving
encodings. `util/support.py` loads L9487's retained exact linear solver;
the theorem does not use its binary-cost census as a premise. Assertions
remain active under optimized Python.

## Optional discovery

`produce.py --method cegis` runs counterexample-guided table synthesis;
`--method full` imposes the complete symbolic product; `--method fixed`
tests a named transition structure. Add `--help` after the method for its
options. The first two write only to ignored `output/` by default or to
`--outdir`; the fixed-table tool requires an explicit `--out` path. A
concrete candidate is separated with exact arithmetic and decoded to an
actual canonical pair. A witness too large for its interface remains
unresolved; it is never relabeled UNSAT. These tools are optional discovery,
not verification entry points. The universal even-branch constraint is
enabled with `--halving`; no complete paying machine is retained.

## Standing and limitations

These are author checks, not independent examination or formal verification.
The owning claim remains tier 0. No successful execution proves the Collatz
conjecture. Inputs are retained in the corpus; no private scratch path,
network access, or generated success log is required. The checker exits
nonzero on any failed obligation.
