---
name: research/models_computation/t7_prefix_mod16_anchor/coefficient_two/evidence
desc: Exact coefficient-2 CNF, variable map, and sufficient checked DRAT certificate.
tags: []
sources: []
created: 2026-10-24T10:48:53Z
updated: 2026-10-24T10:48:53Z
---

# research/models_computation/t7_prefix_mod16_anchor/coefficient_two/evidence

[[research/models_computation/t7_prefix_mod16_anchor/coefficient_two/_index|..]]

[[research/models_computation/t7_prefix_mod16_anchor/coefficient_two/evidence/main.py|main.py]]: ...

***

`assets/anchor.cnf` is the actual 53,137-variable, 278,641-clause input;
`assets/anchor.json` records its complete rules, entry variables and side
conditions. `assets/anchor.drat` is the 243,760,199-byte trimmed DRAT
certificate, sufficient to replay unsatisfiability against that input without
repeating the SAT search. The CNF and certificate use Git LFS.

The bound-specific generator in `util/` imports the same arithmetic, rule
and matrix modules as the parent instance. Full `main.py` checks input
regeneration and shared calibrations, gates and controls, then invokes an
existing DRAT-trim executable on the actual retained CNF and proof. It
requires both exit 0 and `s VERIFIED`. `--quick` omits proof replay and makes
no satisfiability claim. Regenerated products and checker logs belong in
`output/` and supply no cached acceptance. The parent page gives exact rerun
commands, resource limits and mathematical scope.
