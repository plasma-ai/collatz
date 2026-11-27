---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/evidence
title: "Evidence for signed return relations"
desc: "One deterministic exact entry point checks ordered histories, full primitive content, window lattices and control maps; all generated output is disposable."
tags: []
sources: []
created: 2026-10-26T07:15:24Z
updated: 2026-10-26T07:20:23Z
---

# Evidence for signed return relations

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/evidence/main.py
```

The same command with `python -O` retains every mathematical check.
The driver normally takes under two minutes in one process, using Python
integers and fractions, python-flint's exact HNF/LLL, and the shared
`tools.Checker`. It reports nine mathematical groups and returns a nonzero
exit status on any failed obligation. Lattice routines propose vectors;
integer identities, membership, contents and literal histories check them.
Floating logarithms describe surplus values and are not used as premises
in the infinite proofs. Memory remains below a 4 GiB ceiling in the tested
run. No network, Lean build or external executable input is required.

The [finite scope](../finite_tests.md) names the exact parameters and
limitations. The shared driver supports L4150--L4154 and the conditional
[supply argument](../supply.md). It does not verify an H2 supplier or L528.

`assets/fixtures.json` holds nine ordinary integer histories on the three
maps. `assets/lifts.json` holds three explicitly bounded modular seed
residues, not full infinite histories. `assets/lift_a_8876.json` holds the
complete Z_a seed checked against the computed R_a original-prefix replay. The checker
recomputes their claimed depths and values; their labels are descriptive,
not a mathematical premise. All other test inputs are deterministic recipes
in `util/`. No cached success report is an input.

The driver regenerates temporary JSON under ignored `output/`. The retained
assets and source code suffice after deleting that output directory.
The written proofs carry the infinite statements and the exact failures;
finite samples carry only the bounded assertions explicitly stated for them.
