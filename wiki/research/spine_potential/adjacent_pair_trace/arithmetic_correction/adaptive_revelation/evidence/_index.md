---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/evidence
desc: "Exact asynchronous telescopes, adaptive reference enclosures, complete census replay, and two cycle controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:43:06Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/evidence

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/evidence/main.py`.

Both modes check exact signed telescopes with different cut times,
zero-length revelation, a killed cut, and first-descent censorship
after a later return above the threshold. They compare the correctly
weighted fair stopping tree with the actual cuts. A grid of 288 cases
compares the sufficient/necessary prefix-product enclosures with
direct rational branch recursion for 3x+1, 3x-1 and 5x+1.

The N=16,t=6,H=55 test recomputes all original trajectories, the two
cut heights and remaining horizons, and both rational mass bounds.
The 115/57 test replays every inherited row, computes every new cut
class including its killed members, and proves each individual
reference value exact by matching lower and upper enclosures. The
original fixture and guarded C source remain at
`wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/literal_survival/assets/`.
The checker resolves those inputs by repository path, without private
files or hash pins.

Full mode compiles that C source into this owner's ignored `output/`
and reruns the complete annulus, comparing every row with the fixture.
Quick mode omits that step and explicitly does not establish census
completeness. Both modes replay the two exact control cycles and
check the elementary moment inequalities used in their proofs.

Arithmetic is integral or rational; no numerical square root decides
a bound. Dependencies are the Python standard library and shared
tools harness, plus a compiler supporting `__uint128_t` for full
mode. Runtime is normally seconds to a minute. Passing establishes
the stated finite checks, not an independent tier, an all-horizon
arithmetic bound, or the infinite-horizon decay theorem. The latter
has the separate analytic proof in L7000.
