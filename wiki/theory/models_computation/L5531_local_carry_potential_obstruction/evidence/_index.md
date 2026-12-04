---
name: theory/models_computation/L5531_local_carry_potential_obstruction/evidence
desc: "Exact solver-free verification of five rational carry-potential infeasibility certificates."
tags: []
sources: []
created: 2026-10-26T21:06:12Z
updated: 2026-12-04T04:00:12Z
---

# theory/models_computation/L5531_local_carry_potential_obstruction/evidence

[[theory/models_computation/L5531_local_carry_potential_obstruction/_index|..]]

[[theory/models_computation/L5531_local_carry_potential_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/models_computation/L5531_local_carry_potential_obstruction/evidence/main.py
```

The entry point regenerates each least overlap-closed language and
checks each retained inequality against the precise system in the
[proof](../_proof.md). It sums the positive rational weights, checks
that every variable cancels, and checks that the right side is exactly
one. Therefore each system would imply \(0\ge1\). No LP solver
or floating-point calculation is used. The same obligations run under
`python -O`.

The result concerns only the five finite local-potential systems in
L5531. The checker does not establish exact reachability of the local
language or exclude arbitrary global carry invariants.

`assets/README.md` describes the files in `assets/`.
