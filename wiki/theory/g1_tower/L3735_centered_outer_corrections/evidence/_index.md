---
name: theory/g1_tower/L3735_centered_outer_corrections/evidence
desc: Exact signed and quinary periodic controls verify the complete shifted-factor Gram, including every terminal coefficient.
tags: []
sources: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T02:16:32Z
---

# theory/g1_tower/L3735_centered_outer_corrections/evidence

[[theory/g1_tower/L3735_centered_outer_corrections/_index|..]]

[[theory/g1_tower/L3735_centered_outer_corrections/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L3735_centered_outer_corrections/evidence/produce.py|produce.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g1_tower/L3735_centered_outer_corrections/evidence/main.py`.
The default and `--quick` agree. The checker uses exact integers and
rationals, the standard library and repository tools. It writes nothing,
takes less than ten seconds and 100 MiB, and fails under `-O` as well
as ordinary Python when an obligation fails.

The four sources are the signed fixed point 1, the ternary period-two
source 1, the signed period-three source 5, and the quinary period-seven
source 13. Each is tested at N=p,2p+1,10p+4. Direct coefficient
products independently check the periodic energy and lag-p Gram entry.
The general measurable projection, normalization and fixed-cut nesting
are established by the owning proof, not by these finite controls.

The optional numerical prototype is `produce.py`, backed by
`util/outer_fit.py`. Run it with `uv run --no-sync python -O
wiki/theory/g1_tower/L3735_centered_outer_corrections/evidence/produce.py 64 growing`
to sample the same source 2^60-1 at cuts 60,64,65,200 with 4,8,16
dilation directions and all time shifts one through eight. Omitting
`growing` runs the complete-return and periodic controls; `4 smoke`
instead runs two short factorization diagnostics. It uses NumPy and
the standard library, prints JSON, writes nothing, uses one BLAS thread
and less than 1 GiB, and normally completes in several minutes.

The prototype checks floating autocorrelation residuals and factor tails
and reports arithmetic and geometric energies with sample errors. It
does not certify Haar quadrature, rank stability or floating rounding,
and is not the evidence entry point. Its output is exploratory, not a
premise of the theorem or a cofinal estimate.
