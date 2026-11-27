---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence
desc: Rerunnable exact evidence for bank transport, paid families, declared finite conductor searches and all-clock smaller-source controls.
tags: []
sources: []
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:22:25Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/evidence/main.py
```

The default runs every check, including the two largest smaller-source
inductions and the fixed-source primitive-candidate table. Expected
runtime is several seconds to a minute on a development machine,
with modest memory. No compiler, network, Lean build, external data
or private scratch is needed. It uses Python integers and Fraction,
the prepared tools package, and the adjacent retained source-cell
search in `multiwindow_transport/source_cells/evidence/main.py`.
The `--quick` option explicitly omits the two largest source
inductions and the primitive-candidate table. It is reduced coverage.

The checks replay the exact progressions and affine identities,
compare complete bank transport against independent integer-value
enumeration on the stated finite domain, compare pure and mixed
clock-gain classes at excess thirteen, and run the native signed and
quinary controls. The two large all-clock controls settle every
source below 114687 and 1952871 inductively, without storing an
orbit union or imposing a donor-clock cutoff. An unresolved trace
aborts with nonzero exit. All required checks remain active under
`python -O` through Checker; bare assertions carry no obligations.

The source-cell search stops at a first clock gain only to compute
the union of admitted classes. It is not a complete paid-source
optimizer. The primitive-candidate search has an explicit total
odd bound and the complete induced even bound, with no height or
intermediate-price cutoff. Neither search extrapolates absence to
larger odd counts. The all-clock inductions are separate.

The displayed proofs supply the infinite identities, price
obstruction, conditioning law and divergent-source finiteness.
The finite evidence does not certify an H1 realization, a cofinal
head supplier, or independent verification of any claim.
