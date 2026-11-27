---
name: research/spine_potential/late_source_green/transported_seed/evidence
desc: "Exact source certificates, finite boundary inventories and complete incoming-price enclosures for the transported construction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T16:50:37Z
---

# research/spine_potential/late_source_green/transported_seed/evidence

[[research/spine_potential/late_source_green/transported_seed/_index|..]]

[[research/spine_potential/late_source_green/transported_seed/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/late_source_green/transported_seed/evidence/main.py

The entry point runs both required helpers and propagates every failed
obligation through tools.Checker, including under optimized Python. Exact
inputs and finite domains are retained in util/seed.py and util/section.py.
Only disposable transcripts are written to ignored output/. The dependency
is the prepared repository Python environment. A full run takes under one
minute on a workstation, uses one thread and fits under 1 GiB.

The exact checks include the exponent certificates and valuation residue
counts through K=12; endpoint brackets; 72 finite original-price boundary
inventories; sources 13,20,27,31,703,63728127,193750432677795965819;
binary/ternary controls through exponent 131; the four-source witness
1705,2044,2046,2047; and every source in [16,32) for the survivor
counterexample. Original prices, unfinished heads and cycle tails remain.

The incoming-price checks enumerate guarded birth depths below 64 and
enclose every omitted depth by the binomial-geometric tail in
[[theory/spine_potential/L8966_section_power_profile_comparison/_refutation|the profile refutation]].
All decisive comparison signs use rational fourth-root intervals.
Selected one- and two-return rows, the finite core, and the two-witness
exclusion of every real power are checked. The section/source identity is
tested on 1043 inputs; full-support construction on nineteen selected
endpoints; and moving all-odd births at exponents
1,2,3,5,7,15,35,67,99,129,131. Small exact births 145->31,
1601->127 and 436395->32767 retain their actual source times.

Floating Fourier summaries, sampled residue-balance ratios and moments after
two information-window transports are diagnostics, neither complete-ancestry
enclosures nor uniform all-horizon estimates. The analytic proofs carry
universal claims. This is author evidence, not independent review.
