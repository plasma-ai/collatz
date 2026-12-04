---
name: research/spine_potential/reachable_pair_potential/boundary_counts/evidence
desc: "Exact inverse-block, original-source incidence, finite first-exit and growing-forest checks, with explicit control maps."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:36:06Z
---

# research/spine_potential/reachable_pair_potential/boundary_counts/evidence

[[research/spine_potential/reachable_pair_potential/boundary_counts/_index|..]]

[[research/spine_potential/reachable_pair_potential/boundary_counts/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/boundary_counts/evidence/main.py
```

The default recomputes the complete depth-12 ternary table; direct inverse
trees through depth seven; original-source return and first-exit censuses
at N=2^k for k=10,12,16,18,20,22; the growing forest through 2^20-1;
every-boundary direct pair audits through 255 for four maps; sparse
counterexample trees for h=1,...,14; and exact physical-path controls.
Allow a few minutes and less than 4 GiB. Integer and rational comparisons
carry every checked obligation; displayed logarithms are diagnostics.

The optional --quick retains the entire inverse-block theorem certificate,
all path controls, direct audits and sparse families. It reduces the
return and first-exit grids to k=10,12 and the growing-boundary census to
2^12-1. It does not check the larger reported finite observations.

The return census aborts on an unresolved return or a top-window cycle;
it never treats a truncated orbit as a completed count. The first-exit
forest needs no oracle or external height cutoff. These finite checks
do not prove any asymptotic incidence or charge bound, the imported
predecessor theorem, or L529. All failures exit nonzero under python -O.
No saved success output is read as evidence.
