---
name: theory/models_computation/pair_trace/L6036_projective_head_transport/evidence
desc: "Exact full-conductor tests of complete projective transport, long incoming heads, horizon shifts, a unit escape ray and both control maps."
tags: []
sources: []
created: 2026-10-27T15:22:09Z
updated: 2026-10-27T15:22:09Z
---

# theory/models_computation/pair_trace/L6036_projective_head_transport/evidence

[[theory/models_computation/pair_trace/L6036_projective_head_transport/_index|..]]

[[theory/models_computation/pair_trace/L6036_projective_head_transport/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6036_projective_head_transport/evidence/main.py
```

The default and `--quick` run the same full check, normally under one
minute and below 1 GiB. Only Python and the repository `tools` package
are required. Arithmetic is exact. Every failed obligation is a
nonzero exit, including under `-O`.

`util/arithmetic.py` checks literal words and every inverse guard.
`util/transport.py` checks twelve complete-head append operations,
including 27, 31, 1567, the 46-to-23 repair, both long witnesses
from L6035 and positive five-map prefixes. It reads those witnesses
from `L6035_required_excursion_height/evidence/assets/guarded_sources.json`
in the same pair-trace claim directory. The witnesses are calibration
inputs; their general construction theorem is not a proof premise here.

The tests verify stationary old states, unchanged full projective
maxima, uniform changes of completion level and the sharpened donor
bound. They retain the absolute-cap counterexample, replay eighty
unit inverse blocks with the entire conductor, and check the reversed
minus-map sign on a literal edge. The finite replay does not prove
an infinite ray; its geometric proof is on the owning proof page.
Neither the computation nor the theorem forces a new integer donor.
