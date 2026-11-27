---
name: theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence
desc: "Exact actual-source inverse maxima, full-conductor joins, run-family tests, and scoped lower-bound counterexamples."
tags: []
sources: []
created: 2026-10-26T10:34:14Z
updated: 2026-10-26T10:34:14Z
---

# theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence

[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|..]]

[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6008_inverse_clock_calculus/evidence/main.py
~~~

Both default and --quick modes run the same complete finite checks.
The dependencies are the Python standard library and the repository's
tools harness. Arithmetic is integer or rational. Runtime is normally
below one minute, with no large memory requirement. Any exhausted
10,000-step orbit guard fails the check.

The program verifies the inverse-clock maxima on the first 59 edges from
27 by completing the candidate-source orbits. The bound
\(c y\leq x\) excludes larger sources and positive-cycle contraction
excludes improvements on later visits. Thus these particular endpoint
maxima cover every inverse length. The candidate sources for the backbone
are \(1,\ldots,29\); for all side endpoints they are \(1,\ldots,9232\).
The retained proof, not this finite calculation, establishes L6008.

The remaining checks support the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/fresh_side_clocks|fresh-side research argument]]:
the full incoming-head failure at 19 and its count-changing repair;
the 39-symbol exact join; fifteen periodic physical-height controls;
the guarded early-head family; the conditional 115/57 model calculation;
the 3x-1 cycle; and the finite 3,000-step 5x+1 test from 7.
They make no infinite-divergence claim for that control.

The asset unequal_join_witnesses.json contains 39 explicit pairs of finite
integer trajectories, selected as tests of a proposed one-odd-run supplier.
Each row contains only its two sources, lengths, and odd counts.
The checker reconstructs the endpoint, both complete parity words, and
the strict clock gain independently. It exhausts the whole one-run
family within the actual source-height bound for each endpoint.
These inputs warrant the displayed finite failures; their selection is
not a density estimate, a completeness theorem for all joins, or a
claim of minimum witness length.

Disposable detailed output goes to ignored output/. No cached success
is an input to the check.
