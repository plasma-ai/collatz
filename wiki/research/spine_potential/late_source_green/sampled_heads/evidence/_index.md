---
name: research/spine_potential/late_source_green/sampled_heads/evidence
desc: "Re-runnable exact sampled-head witnesses, labelled boundaries and explicitly finite complete-future diagnostics."
tags: []
sources: []
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:41:00Z
---

# research/spine_potential/late_source_green/sampled_heads/evidence

[[research/spine_potential/late_source_green/sampled_heads/_index|..]]

[[research/spine_potential/late_source_green/sampled_heads/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/sampled_heads/evidence/main.py
```

The default runs the complete retained domain. `--quick` runs all exact
Python witnesses and lower-core entry checks, but reduces the C diagnostic
bands and originals to 2^14. The [[research/spine_potential/late_source_green/sampled_heads/diagnostics|diagnostic account]] states
the full sources, horizons and limits. Exact witnesses are literal inputs
in util/, not cached successes. No input is read from private working state.

Dependencies are Python's standard library, the shared tools harness and a
C compiler available as cc. The full run is single threaded, uses roughly
300 MiB for the largest array, and normally takes a few minutes. Binaries
and all output are disposable under ignored output/. Every invocation
rebuilds and replays the diagnostics. No installation is needed.

Integer and rational checks remain active under python -O. Every overflow,
exhausted orbit guard, failed compilation or failed obligation gives a
nonzero exit. Floating powers are diagnostic, not interval certificates.
No finite domain proves a full-source conditional law, late-head bound,
or L529; no independent verification tier is asserted.
