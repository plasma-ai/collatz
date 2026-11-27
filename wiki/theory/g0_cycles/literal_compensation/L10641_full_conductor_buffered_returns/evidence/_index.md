---
name: theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/evidence
desc: "Exact return certificates, native targets, safe-menu witnesses and complete finite common-chart and admission checks."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:11:52Z
---

# theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/evidence

[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_index|..]]

[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/evidence/main.py
```

This is the full default check. It needs Python with the repository's
`tools` package and a C++17 compiler supporting 128-bit integers
(`c++`, supplied by Clang or GCC). It installs nothing and uses no
external solver, network input, private scratch input or cached
success verdict. `--output PATH` chooses where to put the regenerated
census bounds, candidates and executable; the default is the ignored
`output/` directory beside the entry point. All theorem checks remain
active under Python optimization and failures produce a nonzero exit.

## What is checked

`util/returns.py` recomputes the finite affine identities and every
endpoint inequality used by the two unbounded proofs, the four-run
construction, all 33 retained positive two-buffer certificates, and
the three selected fixed-$j$ families. The unbounded conclusion
comes from the entry/loop/exit proof, not a finite run-length sample.
It checks the separate ordinary contractive bound and the exact
failure of its next proposed multiplier.

`util/exact.py` rebuilds every retained source and target at the
original forcing, checks all odd integer phases and incident
equations including the seam, and compares the complete maxima and
original primitive word periods. The multifactor witnesses include
$G=5^2\cdot29\cdot59\cdot73$ and $G=5\cdot59\cdot193$.

`util/menus.py` reconstructs the 23 admitted triples on the specified
242-step source and identifies exactly the two lower ones. It
exhausts all $P/R$ subsets on three sources with $G=59\cdot709561$.
It regenerates all safe menus from actual source phases, rechecks
the four stated complete menu counts, and verifies eight retained
positive repairs. A positive witness replaces its discovery search;
no count from a sampled search is a claimed exhaustive result.

`util/census.py` generates the exact source-floor coefficient bounds,
compiles `util/chart_census.cpp`, and reruns the complete
198825737-coefficient one-buffer census. Python then redecodes every
literal candidate and checks the ray inequalities. A separate
3978000-pair enumeration at $j=1$ cross-checks the candidate set.
The 126 phase-shift cases are checked as rotations of complete
source words. The census concerns the stated universal native
common-chart class; it does not exclude an ordinary-only or
source-dependent selector.

`util/limits.py` checks the nonliteral cross-images, the need for a
second buffer, all-cut first tests outside the proved grammars, and
the positive-minus, multiplier-five, negative-plus and ordinary-base
controls. Native offset controls are also reconstructed unchanged.

`util/wider.py` preserves the failed repairs outside the packetwise
class: 52 explicitly successful native242 charts applied to whole
sources at all P-following cuts, all 3071 specified convex weights
at those cuts, and every allowed variable-residue seed below the
original maximum. The latter follows the forced full trajectory,
even allowing changes to intermediate packet counts.

## Inputs and standing

The seven files under `assets/` contain exact rational certificates,
original source words and complete target words. Every essential
number is recalculated from them or from the explicitly displayed
packet words. They are ordinary text inputs, not success logs.

Current verification record: author execution of this full entry
point, including optimized Python, with all eleven checks passing.
This is author-recorded tier 0 evidence for
[[theory/g0_cycles/literal_compensation/L10641_full_conductor_buffered_returns/_index|the precisely scoped buffered-return claim]]
and for the finite statements in the
[[research/g0_cycles/higher_support_literal_descent/full_conductor_selection/_index|selection and failure analysis]].
It supplies no independent whole-statement review, no ordinary
selector theorem and no arbitrary-source coverage theorem.
