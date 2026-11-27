---
name: theory/g1_tower/L3746_reference_cost_and_outer/evidence
desc: Exact rational source matrices, finite feedback realizers and an algebraic full-tail selector certificate check the stated pointwise witnesses; optional boundary sampling is exploratory.
tags: []
sources: []
created: 2026-10-28T13:08:06Z
updated: 2026-10-28T13:08:06Z
---

# theory/g1_tower/L3746_reference_cost_and_outer/evidence

[[theory/g1_tower/L3746_reference_cost_and_outer/_index|..]]

[[theory/g1_tower/L3746_reference_cost_and_outer/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g1_tower/L3746_reference_cost_and_outer/evidence/main.py`.
Default and `--quick` have the same finite coverage. The driver uses the
installed SymPy and shared tools packages, writes no files, and takes a few
seconds on one core with a one-GiB memory ceiling.

Direct rational matrices check the source-3 same-cut/innovation discrepancy
and the reference block update, including signed and quinary controls. Exact
feedback inversion checks every one of eighteen sign choices, the harmonic
increment inequality, the retained word and its positive integer realizer.
The source-5 calculation uses rational interval arithmetic in the basis
1,omega: it isolates the factor constant, checks the outer condition and
evaluates the analytically summed infinite tails. All required constants are
literal inputs in the driver and its local interval helper. Checks use the
shared Checker and remain active under Python optimization.

The infinite feedback bound, formal-word H1 embedding, general outer identity
and Taylor convergence are mathematical proofs on the owning pages; no finite
run claims to verify them exhaustively. There is no independent review, Haar
certificate, or H1 upper bound in this evidence.

The optional `util/boundary_probe.py` evaluates the explicit complete energy
on fixed finite sources with deterministic random phases. It writes only
ignored `output/`. Its sample means and standard errors are exploratory;
neither its output nor successful execution proves a Haar inequality.
