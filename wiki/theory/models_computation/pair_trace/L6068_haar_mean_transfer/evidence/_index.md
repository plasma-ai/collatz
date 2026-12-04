---
name: theory/models_computation/pair_trace/L6068_haar_mean_transfer/evidence
desc: "Exact executable checks and scope for L6068."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:11:19Z
---

# theory/models_computation/pair_trace/L6068_haar_mean_transfer/evidence

[[theory/models_computation/pair_trace/L6068_haar_mean_transfer/_index|..]]

[[theory/models_computation/pair_trace/L6068_haar_mean_transfer/evidence/main.py|main.py]]: ...

***

Run from the repository root:
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6068_haar_mean_transfer/evidence/main.py`.
Full and quick modes coincide; expected runtime is under one minute and
memory below 1 GiB. Required inputs are the explicit finite parameters
and witnesses in the checker, not private files or cached outputs.
The checker uses integers and fractions for every decisive comparison;
decimal displays are diagnostics. It writes disposable output only under
ignored `output/`. Failed obligations raise exceptions under `python -O`.
No independent verification or infinite-range conclusion is claimed by
the finite calculation; see the owning mathematical argument.

Coverage: B=4616, depths0 through128, common denominator10000,
even numerator3535 and odd numerator18371. The script verifies both
rational weight comparisons, the algebraic Haar-mean upper bound30,
and the exact integer sum exceeding37 times B times10000^128.
All edges are positive integer edges inside the declared cutoff.
