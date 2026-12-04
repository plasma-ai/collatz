---
name: research/spine_potential/late_source_green/class_coarsening/evidence
desc: "Portable exact interval, cycle, signed-support and original-atom certificates; diagnostics remain separate."
tags: []
sources: []
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# research/spine_potential/late_source_green/class_coarsening/evidence

[[research/spine_potential/late_source_green/class_coarsening/_index|..]]

[[research/spine_potential/late_source_green/class_coarsening/evidence/main.py|main.py]]: ...

[[research/spine_potential/late_source_green/class_coarsening/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

The entry point uses the repository Checker, exits nonzero on any
failed obligation, and keeps checks active under Python -O. It uses
integer and rational arithmetic with verified fourth-root enclosures.
The helpers are sequential, single threaded and require below 2 GiB.
`--quick` checks the same exact domain. All outputs are disposable under
ignored `output/`; no cached output or numerical solver result is read.

| Helper | Exact scope |
|---|---|
| geometry.py | Symbolic residual prefixes, half-open endpoint 27 to 31, shifted interval inclusions, complete base through 1024, ancestry for roots 1,27,31,63728127 through depth 16, all projections in B_2 through B_12, the 21 residues at depth 20, and guarded backward-source identities. General assertions use the retained proofs. |
| capped_witness.py | Every active M at N=615,m=20; full geometric baseline, positive capped excess, zero heavy part, native minus cycle and native five homogeneous moment. |
| exact_terminal.py | The h=12 assigned-tail witness, actual pools at N=615,1229/2,1024, every prefix through 256, full terminal phases, free-cone limits, and all 45 exact polynomial coefficients for each paid-cycle triangle. |
| paid_certificate.py | Every finite base original through 1024, every half-integer endpoint and right limit for 1<=N<=512, analytic charge bounds reduced to their ten-term check, exact rational class budgets, and both stated signed-support packets. |
| retained_atom_prices.py | Full flat prices at fixed sources 13,20,27,31,63728127,319804831 and moving all-odd K=4,10,20,40, with arbitrary-precision integer paths. |

The exact rational allowances live directly in `paid_certificate.py`:
(626,288,176,96,69,60,20,6)/1000 and
(567,332,163,113,71,25,8,7)/1000. They were selected from floating
bounds and rounded upward. Selection is not a premise: all support
inequalities are reconstructed with exact enclosures. Their totals are
1341/1000 and 643/500. No external input file is required.

The optional `produce.py --probe NAME` runs one of `finite_clocks`,
`ancestry_probe`, `tail_cone`, `joint_tail`, or `paid_band_probe`.
These scripts preserve the finite discovery tests, use installed numpy
or scipy where needed, and award no proof standing. Optimization is
single threaded. The original full-Green diagnostic below 2^25 is
retained separately as `assets/heavy_atoms.cpp`; it is not part of the
exact check. A C++17 compiler can build it into ignored output:

```sh
c++ -O2 -std=c++17 wiki/research/spine_potential/late_source_green/class_coarsening/evidence/assets/heavy_atoms.cpp -o wiki/research/spine_potential/late_source_green/class_coarsening/evidence/output/heavy_atoms
wiki/research/spine_potential/late_source_green/class_coarsening/evidence/output/heavy_atoms 25
```

That program has checked integer orbit arithmetic but floating Green
sums. Its shifted-coarsening sweep omits M>10 and is only a partial
positive sum, not an upper bound on all active classes. No result from
it is used by the exact entry point. The proofs, not extrapolation from
any finite table, establish the universal algebraic statements.
