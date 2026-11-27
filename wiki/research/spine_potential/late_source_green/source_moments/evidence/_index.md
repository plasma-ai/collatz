---
name: research/spine_potential/late_source_green/source_moments/evidence
desc: "Exact original-band signs, head-moment expansions, boundary and cycle controls, with separately scoped finite diagnostics."
tags: []
sources: []
created: 2026-10-29T00:04:10Z
updated: 2026-10-29T00:22:06Z
---

# research/spine_potential/late_source_green/source_moments/evidence

[[research/spine_potential/late_source_green/source_moments/_index|..]]

[[research/spine_potential/late_source_green/source_moments/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_moments/evidence/main.py
```

The entry point reconstructs both complete original-band adjoint witnesses,
including every negative contribution. It enumerates every original in
B_21 and B_22, replays their age-six survivors independently, and encloses
the three low-moment expansions by exact rational fortieth-root intervals.
All source indices, domains, powers and interval constants are explicit in
the helpers and mathematical arguments; no private artifact is an input.

The finite-core proof checks every integer 1,...,4095 for sampled entry
into 1. The full 1,2 cycle is paid analytically. Polynomial and geometric
boundary checks retain outgoing coefficients; the fixed controls include
13,20,27,31,63728127, all-odd sources through H=80 and ternary spikes.
Exact radical bounds certify the first-window constant, the guarded 13/20
failures and the native-five rate separation. Integer root brackets check
both power inequalities. All failure paths remain active under python -O.

The default floating diagnostics cover every original 2<=m<2^25, complete
half-heads, original-labelled reset chains, spike/bulk prices, and the q=7/4
and q=2 polynomial-age defects. Integer paths are exact; fractional powers
and these aggregate diagnostic sums are floating. They establish no
infinite-source or uniform estimate. The --quick option reduces only these
diagnostics to originals below 2^17; it retains the exact counterexamples.

The runtime is normally a few minutes, single threaded, with about 1.3 GiB
peak memory. The dependencies are the project environment, Python standard
library and cc. Output, binaries and regenerated tokens stay in ignored
output/. Cached success output warrants nothing. The argument pages supply
the infinite algebraic reasoning that a finite replay cannot certify.
