---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence
desc: "Rerunnable full-kernel checks and retained integral top lifts with exact dual phase certificates."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:01:14Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/boundary_fibers/evidence/main.py
```

The default checks k=3,4,5; `--quick` checks only k=3. The full command
normally takes under two minutes and less than 4 GiB. `python -O` retains
all obligations through the shared Checker. Dependencies are the repository
environment and python-flint. The program uses exact integers and rationals;
floating logarithms in diagnostics are not premises.

The input full bases remain at `../../evidence/assets/basis_3.json`
and the inherited short-space full-lattice assets
`full_basis_4.json`, `full_basis_5.json`. Their exact locations are resolved
by `util/attack_tests.py`. The full-pair bases are independently checked
against a fresh integer HNF kernel, including the low convolution component.
The Padé inputs are the committed `pade_reciprocal/evidence/assets/pencil_k.json`
files for k=3,4,5. No input comes from an external checkout or a run log.

`assets/top_fibers_k.json` retains the two complete integer output pairs,
their exact orthogonal cost components and full original-prefix margins.
`assets/fiber_dual_k.json` retains exact dual coordinates relative to the
deterministic full-metric kernel basis constructed in `retained_certificates`,
the rational lower certificates and their Gram denominators. The driver
rechecks those witnesses independently of dual LLL discovery. Diagnostics
and fresh constructions go only to ignored `output/`.

The checked clauses are: full kernel equality, modular row ranks, selected
and planted common residuals, nonzero collinear planted evaluations,
coefficient primitivity, complete cheap-budget comparisons, the opposite
constant control, leading lattice reconstruction, reversal, two fixed top
fibers, all contact coefficients, full norms, both evaluated crosses, both
offset signs, multiplier-five negative margins, adjugate pairings, full
orthogonal costs and intrinsic affine lower certificates. The tiny-phase
and inactive-mode examples in L11763 are checked with exact rationals.

Finite evidence proves neither cofinal source bounds nor actual positive
integer orbit acquisition. It gives no independent tier and certifies no
successive minimum or affine closest vector.
