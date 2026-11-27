---
name: theory/g1_tower/L3725_source_fibre_residual_corrections/evidence
desc: Retained exact coefficients replay both complete norms, all Gram residuals, minimum intervals, source quotients and nested return balances without an optimizer.
tags: []
sources: []
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# theory/g1_tower/L3725_source_fibre_residual_corrections/evidence

[[theory/g1_tower/L3725_source_fibre_residual_corrections/_index|..]]

[[theory/g1_tower/L3725_source_fibre_residual_corrections/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3725_source_fibre_residual_corrections/evidence/main.py
```

Allow ten minutes, one thread and 4 GiB. Default and `--quick` have
identical coverage. No optimizer, floating norm, private input or
stored success output is used. The driver writes no files.
`tools.Checker` checks remain active under `python -O`.

The exact coefficient assets contain dyadic numerators and their
denominators, ordinary sources and cuts, and the integer timed
relations used to add both paths. The basis recipe is deterministic:
begin with 1, append sorted new formal gradient monomials at each
cut, and quotient by actual (time, rational-character) fibres in
first-occurrence order. Circuit spaces retain all previous paths,
then the full current fibre space, then both paths of each retained
integer vector in its given order. Both endpoint vertices are kept
in the formal space. Zero-sum gradient fibres are not deleted.

The driver reconstructs all product rows and computes integer row
sums, each squared norm, every finite-space gradient, and the
rational minimum enclosure from the truncated inverse bound. It
recomputes signed specialization costs, source-advantage intervals,
and old-trial boundary costs in each enlarged space. Products
through time 2129 are included. Seven full residual repairs are
reconstructed and their two repaired products multiplied directly.

The complete domain consists of ternary sources 9 at cuts 11,14;
27 at cuts 20,40,60; 65535 at cuts 23,40; signed source 5 at
cuts 12,24; and quinary source 13 at cuts 14,28. Both-path circuit
spaces are replayed on sources 9 and 27. Both periodic controls
retain p=1-s^period and verify complete energy 24 for h=Qp.

The polynomial helpers come from the sibling
[residual moment evidence](../../L3724_residual_block_moments/evidence/_index.md).
The [proof](../_proof.md) supplies the general error bound; finite
replay certifies only the stated witnesses and does not supply the
missing cofinal H1 estimate.
