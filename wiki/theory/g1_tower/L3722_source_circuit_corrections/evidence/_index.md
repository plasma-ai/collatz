---
name: theory/g1_tower/L3722_source_circuit_corrections/evidence
desc: Primitive four-point circuit enumeration, complete sparse overlap checks, exact normal equations and continuant evaluation retain both norms of the long original-source bidisk witness.
tags: []
sources: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# theory/g1_tower/L3722_source_circuit_corrections/evidence

[[theory/g1_tower/L3722_source_circuit_corrections/_index|..]]

[[theory/g1_tower/L3722_source_circuit_corrections/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3722_source_circuit_corrections/evidence/main.py
```

Allow one minute, one thread and 2 GiB. Default and `--quick` have
identical finite coverage. Exact integer and rational arithmetic uses
L3721's affine/Gram helpers and L3717's checked Bareiss solver, resolved
relative to these files. `tools.Checker` keeps all obligations active
under `python -O`. Nothing is written.

`assets/circuits.json` retains original sources, parameters and primitive
kernel vectors, plus exact energies for the bounded-size corrections.
The sources are 65535,27,9,123 and the positive signed/quinary cycle
controls. Every four-column primitive kernel is enumerated in each
stated prefix, with universal and source-specific relations distinguished.
This census makes no minimum claim about arbitrary-support circuits.

The driver reconstructs the monomial walks, checks full overlaps, and
solves the complete sparse Gram. Small cases also use a dense exact
solve. The odd 397-cycle has an expanded product and independently
checked continuant formula for its energy and multiplier norm.

The even 10978-cycle is reconstructed from times (2,4,6,22) and
coefficients (7537,-10978,2929,512) at source 65535,N=23. Full
sparse incidence verifies its actual unit cycle and both affine
reference arms. Integer continuants then evaluate the exact energy,
its derivative giving the full multiplier norm, and the product norm.
Rational cross multiplication checks the positive gain's decimal
decade. The driver retains the normalized coefficient formula and
checks spatial nonnegativity and complete terminal times.

These are finite author checks. They do not establish the all-late H1
source condition, a cofinal bound, or an independent verification tier.
