---
name: theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/evidence
desc: "actual excess classes and full guarded gains near a tight integer."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:09:29Z
---

# theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/evidence

[[theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/_index|..]]

[[theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6048_guarded_gain_neighborhoods/evidence/main.py
```

The complete endpoint-seven envelope, ten one-odd donors, unit donors in each of the first twelve excess classes, and 48 gaining pairs at k=1,...,12 are checked. The original endpoints are seven and the times 1, 10 and 58 of source 27. Every original and incoming binary word and full conductor is retained. Both control cycles and binary isolation of the original annulus are checked. The general infinite-class and measure statements are supplied by the written proof and L6045.

Default and quick modes run the same obligations, normally under ten
seconds and below 1 GiB. All comparisons are exact integer or rational
arithmetic. Checks remain active under optimized Python. No scratch
artifact or cached success is read. This is author evidence and adds
no independent verification tier.
