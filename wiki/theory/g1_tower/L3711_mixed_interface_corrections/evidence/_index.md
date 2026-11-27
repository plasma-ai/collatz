---
name: theory/g1_tower/L3711_mixed_interface_corrections/evidence
desc: Exact finite polynomial replay for mixed depth interfaces, character markings, source equations and signed and quinary controls.
tags: []
sources: []
created: 2026-10-27T02:54:52Z
updated: 2026-10-27T02:54:52Z
---

# theory/g1_tower/L3711_mixed_interface_corrections/evidence

[[theory/g1_tower/L3711_mixed_interface_corrections/_index|..]]

[[theory/g1_tower/L3711_mixed_interface_corrections/evidence/main.py|main.py]]: ...

***

This is author-supplied finite evidence. It checks 40 retained Krylov
prefixes and nine separate-interface constructions. Required seeds,
parameters, exact energies, support sizes and final degrees live in
`assets/finite_cases.json`. The polynomial routines reconstruct each full
product and compare its coefficient-square sum with the exact rational
Gram expression. Parameter characters use rational monomial arguments;
no factorization, floating phases or Haar quadrature is used.

Additional finite checks cover 8,184 affine words of lengths one through
ten for the four pairs (a,c)=(3,1),(3,-1),(5,1),(5,-1); 362 nonzero
depth-boundary prefixes; 1,536 dyadic source equations; the explicit
formal-tape discounted-max formula; Hilbert determinants through size ten;
and periodic signed and quinary multipliers. The proof, rather than these
finite ranges, supports each infinite statement.

The entry point also supports the conventions and controls on
[[theory/g1_tower/L3710_depth_multiplier_criterion/_index|the depth criterion]],
[[theory/g1_tower/L3712_shared_character_consumers/_index|the character criteria]],
and [[theory/g1_tower/L3713_mellin_haar_energy_separation/_index|the measure comparison]].
It does not check a uniform H1 energy estimate or award independent standing.

Run from the repository root in the prepared environment:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3711_mixed_interface_corrections/evidence/main.py
```

Dependencies are the repository's Python environment and SymPy. Use one
BLAS thread and a 4 GiB memory ceiling. A full replay takes a few minutes;
`--quick` explicitly selects smaller prefixes and first-level interface
witnesses. Obligations use the shared Checker and remain active under
`python -O`. All failures return nonzero; the driver writes no output
files. Stored exact values are witnesses to recompute, not success logs.
