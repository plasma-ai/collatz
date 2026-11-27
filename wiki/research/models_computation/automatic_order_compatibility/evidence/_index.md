---
name: research/models_computation/automatic_order_compatibility/evidence
title: "Exact compatibility evidence and finite construction tools"
desc: "Literal rewrite checks, 72 rational witnesses, and two explicit subsystem cones accompany a bounded suffix-cone discovery tool."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T08:54:53Z
---

# Exact compatibility evidence and finite construction tools

[[research/models_computation/automatic_order_compatibility/_index|..]]

[[research/models_computation/automatic_order_compatibility/evidence/main.py|main.py]]: ...

[[research/models_computation/automatic_order_compatibility/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/evidence/main.py
```

The default and `--quick` modes run the same complete suite, usually within
several seconds. Python's integer and `Fraction` arithmetic check all
identities, closure equations, inequalities and certificate sums.
`assets/certificates.json` enumerates exactly 72 rational witnesses;
each other listed JSON contains explicit rows and multipliers, not a
success receipt. The checker rebuilds those rows and checks legal source
contexts for the window witnesses. No solver is imported by this entry
point. The numerical minimum-ancestor exclusion has its own owner and
[[theory/models_computation/L7700_minimum_ancestor_separation/evidence/_index|entry point]].

`util/rewrites.py` contains the exact semantics and native controls.
`util/calibration.py` constructs the literal merger inputs.
`util/constraints.py` reconstructs window and residue rows.
`util/certificates.py` checks the rational witnesses.
`util/cones.py` checks natural coefficients and the two explicit subsystem
models, and requires both models to fail when the missing dynamic rule is
restored. These author checks confer no independent verification tier.

For the retained bounded suffix-cone synthesis tool run:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/evidence/produce.py cone --dimension 2 --bound 2 --rays 2 --focused
```

The optional discovery tool requires the repository's Z3 installation;
the guarded-window discovery mode additionally uses SciPy and NumPy.
It bounds solver time, reports `unknown` as unknown, and writes disposable
products only under ignored `output/`. It is not evidence of nonexistence
outside the stated search bounds. A returned model is checked in natural
arithmetic before it is reported. The calibration mode pins the known
odd-only and even-only models and tests the encoding positively.
The bit-vector width is chosen above
\(\max((d+1)^3b^4,(d+1)b^2,r\max(2,b)b)\), which bounds all intermediate
products in these one- and two-symbol rule constraints. No modular overflow
is intended or used. A solver's unsatisfiable report alone is not an
independent proof of the mathematical template's impossibility.


The displayed dimension-two, coefficient-two instance is excluded
by the separate necessary binary semantic inequalities, independently
of the cone solver's outcome. The
[[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|semantic enumerator and native ternary construction inputs]]
retain that scope and the live copy/reset instances.
