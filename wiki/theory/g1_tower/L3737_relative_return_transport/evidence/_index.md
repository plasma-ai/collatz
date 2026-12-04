---
name: theory/g1_tower/L3737_relative_return_transport/evidence
desc: Exact quadratic-field Fourier coefficients and retained rational cosine trials certify the full source-3 return improvement; literal periodic products retain all terminal rows.
tags: []
sources: []
created: 2026-10-28T04:00:27Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3737_relative_return_transport/evidence

[[theory/g1_tower/L3737_relative_return_transport/_index|..]]

[[theory/g1_tower/L3737_relative_return_transport/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3737_relative_return_transport/evidence/main.py
```

The default and `--quick` checks agree. They reconstruct the source-3
prefix, the full finite numerator weights, and the needed Fourier
coefficients by exact arithmetic in Q(beta). They verify the one-cosine
certificate and the larger rational trial in `assets/rational_trial.json`,
then check complete polynomial products on four periodic controls.
The rational trial was selected by a floating linear solve and rounded
to dyadic rationals; replay trusts only those rational coefficients,
not the solve or any cached integral.

Runtime is under ten seconds with standard-library arithmetic and the
shared `tools` harness; the driver writes nothing. The continuum
normalization, variational inequality and cumulative scope are proved
in the owning proof, not inferred from these finite checks. This is
author evidence, not independent verification.

`assets/README.md` describes the files in `assets/`.
