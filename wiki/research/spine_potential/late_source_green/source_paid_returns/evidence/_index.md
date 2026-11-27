---
name: research/spine_potential/late_source_green/source_paid_returns/evidence
desc: "Portable exact source, clock, guard and counterexample checks with explicitly finite conditional-moment and return-mass diagnostics."
tags: []
sources: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# research/spine_potential/late_source_green/source_paid_returns/evidence

[[research/spine_potential/late_source_green/source_paid_returns/_index|..]]

[[research/spine_potential/late_source_green/source_paid_returns/evidence/main.py|main.py]]: ...

***

This evidence supports the author arguments in
[[research/spine_potential/late_source_green/source_paid_returns/_index|the source-paid return construction]].
It neither proves a uniform supplier nor provides independent review.
From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

The same entry point also works with Python's `-O` flag. All mathematical
failures are explicit; none relies on removable assertions. The standard
library and the shared `tools` package are the only dependencies. The run is
single threaded, normally finishes within a few minutes and uses less than
2 GiB. Default and `--quick` have the same stated scope. Disposable JSON and
logs are written only under ignored `output/` and are never accepted as a
cached success witness.

## Exact obligations

`util/moment_checks.py` reconstructs all complete B12 heads, preserves both
future guards and the flat-set orbit-ratio test, and encloses the original
multiplier energy by eightieth-root integer arithmetic. It checks the
quadratic and quartic counterexamples separately from the existing
[[research/spine_potential/late_source_green/finite_horizon/evidence/_index|orbit-ratio evidence]].
It also checks the 81809 exit/rebound, moving families through H=256,
the reachable local-induction witnesses, integer exponent certificates,
30 surviving-head telescope instances, and 360 periodic-block cases up
to 176 parity bits. All inputs are explicit integers in the driver.

`util/image_transfer.py` compares the exact two-lift recurrence with every
direct trajectory for H=1 through 12. It then computes rational conditional
likelihood moments on complete B8 through B18, including the exact H8,o5
counterexample to the unit bound. It does not extrapolate the finite range.

`util/source_structure.py` checks the B12 ordinary-survival collision
cells through four windows, exact binomial upper-tail sums at
H=64,256,1024,4096, canonical-prefix likelihood prices, and the moving
complete-even-resolvent counterexample at n=3,4,6,8,12,16. The latter
uses fifth-root rational enclosures with an explicit infinite-tail upper
bound. Its general unboundedness is proved analytically on L10876.

`util/quarter_renewal.py` checks 4108 original-source atomic prices at
each original's own 28-window clock; 10968 finite prefix-or-renewal checks at
2742 roots; 21936 phase-boundary identities; and exact canonical-root
predecessors at 683 targets. Quarter-radical arithmetic is represented
exactly, with common powers checked rationally. The horizon-increasing
example m=4102 and the distinct-input carry bounds are retained.

`util/even_returns.py` checks 5461 actual even-return conjugations and
all exact inverse guards at 1024 targets, with direct predecessors bounded
at 8192. It checks the CRT cells on B4,B8,B12, the moving all-odd
profile family through n=129, exact fourth-root enclosures for the B7,
g11 noncontraction witness, native cycle multipliers, and finite
distinct-return coercivity on the full retained panel.

The common panel includes 13,20,27,31,81809,63728127 and all-odd
sources 2^(H+1)-1 through H=320 at the specified exponents. Clocks
and terminal boundaries are actual. A finite calculation stops at its
declared boundary; it does not declare the uncomputed future zero.

## Finite diagnostics and their limits

`util/joint_likelihood.py` follows every source in B8 through B16 for
28 un-killed actual windows. Original valuations and all integer paths are
exact; the aggregate fractional source weights use floating arithmetic.
The same scope includes the retained panel and mixed valuation originals
2^u3^v-1 at the explicitly listed u,v. These observations are first
tests of L10869, not a uniform estimate.

`util/even_returns.py` follows complete even bands B1 through B14 for
128 actual returns, retaining both unweighted and weighted partial source
masses. These fractional sums are floating diagnostics. Original sources
above 32766 remain omitted and unpaid at later ages. A passing finite
C=4 exponential diagnostic or a nonincreasing partial mass cannot upper
bound the complete source norm in L10872.

`util/survival_languages.py` computes exact ordinary and sampled first
half-exit counts on B8 through B12 as distinct populations. It also
enumerates all prefixes of one through eight blocks for each of the
three aligned languages, preserving a positive maximizing original at
each depth. A safety cap causes failure if reached. These small first
tests imply no uniform survivor rate or no-small-representative theorem.

The finite input domains, witnesses and all required arithmetic are in
the retained code. No script reads a commit, scratch directory, private
record or cached output as a premise. The analytical arguments remain
essential for each infinite claim.
