---
name: theory/g1_tower/L3738_growing_dilation_averages/evidence
desc: Exact rational Fourier convolutions check the correlation identity, long-chain counterexample and growing-width repair, while integer bounds verify the explicit paid tail on actual graph prefixes.
tags: []
sources: []
created: 2026-10-28T04:00:27Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3738_growing_dilation_averages/evidence

[[theory/g1_tower/L3738_growing_dilation_averages/_index|..]]

[[theory/g1_tower/L3738_growing_dilation_averages/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L3738_growing_dilation_averages/evidence/produce.py|produce.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3738_growing_dilation_averages/evidence/main.py
```

Default and `--quick` agree. The checks expand the finite Fourier sums
over exact rational coefficients, including signed non-chain examples,
and verify the stated long-chain norms and growing-width bound. They
also recompute the explicit integer width and tail inequalities for
prefixes of the fixed sources 3,15,65535,13719698702457. The large
symbolic widths are not numerically expanded. The finite checks do
not substitute for the all-function L2 approximation proof.

Runtime is under ten seconds with standard-library arithmetic and the
shared `tools` harness; the driver writes nothing. This is author
evidence, not independent verification.

The optional diagnostic command is:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3738_growing_dilation_averages/evidence/produce.py
```

It uses NumPy, takes about a minute, and writes only under ignored
`output/`. It tests full-source boundary updates at finite root grids
and an independent random finite circle, checking every forcing term
and the centered-log recurrence. Its numerical integrals are not Haar
certificates or asymptotic evidence. The integer orbit and phase
reductions are computed before conversion to floating point. The
default is the full recorded test; `--quick` restricts to source 3.

`util/README.md` describes the files in `util/`.
