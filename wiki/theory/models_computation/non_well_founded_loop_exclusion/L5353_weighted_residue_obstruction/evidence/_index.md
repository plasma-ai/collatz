---
name: theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/evidence
desc: "Exact prime-field ranks of the literal carry equations for the fourteen stated residue moduli."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T18:21:39Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/evidence

[[theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/evidence/main.py|main.py]]: ...

***

[main.py](main.py) regenerates the integer carry matrix from the six
literal rules and checks its rank modulo 1009. It also constructs the
two base-constant and m state-potential columns, verifies that every
carry annihilates them, and checks their rank m+1. Required inputs are
the explicit rule table, modulus list and prime in the program.

Run the full check from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5353_weighted_residue_obstruction/evidence/main.py
```

Dependencies are NumPy and the shared tools.Checker, supplied by the
repository environment. Runtime is under two seconds. Matrix entries
are integer values, and the modular row operations are exact int64
operations whose absolute intermediate values are below 1009 squared.
Primality is checked by trial division through the square root. No
floating-point computation, solver, cached rank, or external input is
used. The same obligations run under python -O.

The finite computation proves the ranks only at the listed moduli. The
dimension argument over the reals, trace reduction and boundary
contradiction are written in the owning proof.
