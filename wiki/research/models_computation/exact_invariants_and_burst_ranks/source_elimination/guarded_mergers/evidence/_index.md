---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence
title: "Exact evidence for guarded original-price mergers"
desc: "Portable exact native-word, return, numerical-defect and complete virtual power-bank checks with retained witnesses and explicit unbounded reductions."
tags: []
sources: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# Exact evidence for guarded original-price mergers

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/main.py
```

The default runs every group. An optional `--group` selects `merger`,
`returns`, `numerical`, or `powers`; it makes no claim to the omitted
clauses. Dependencies are Python's standard library and the repository's
installed `tools` package. Arithmetic is exact integers. Expected full
runtime is under ten seconds on a comparable host, with memory below
1 GiB. Every failed obligation exits nonzero, including under Python -O.
The shared Checker records each complete group; internal obligations use
explicit exceptions, never bare assertions.

| Group | Complete computational input to the written proofs |
| --- | --- |
| merger | The exact original prefix; both finite base-anchor paths; the two 3942-letter lifts; both 3417-letter words and their affine identity; the common binary cylinder; original p<n and full clocks; final native four-letter cell and its two control failures. |
| returns | 640 native parameter cases, 38 guarded contractions and nine samples of the proved expansion family; whole native words, maximal contraction count and unchanged-entry comparisons. The algebraic proof, not these samples, supplies all h and u. |
| numerical | Complete ordinary paths of (7,8) and (126,127), every earlier equal-slope adjacent return, the permanent odd-count defects after merger, the small word-constant checks and exact inequalities supporting the unbounded scale proof, and the native x=7 modulo 128 descent clause. |
| powers | All 526 positive base-anchor paths and their common-clock virtual endpoints; the full negative integer control path; all exceptional lower indices h=0..9 and the h>=10 invariant-interval inequality. The written denominator and interval arguments give all lower indices and all future clocks. |

`assets/merger_words.json` is the retained exact native-word witness. The
checker independently regenerates its words and constants from the stated
ordinary parameter and compares every retained field. It does not read
cached success or output files. All disposable JSON goes to ignored
`output/` and can be deleted without changing the result. No private
worktree, node path, external network source or Lean installation is used.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/_index|research sketch states the scope of each of the five claims and the universal gap]].
The claims remain author-recorded; successful checks are not independent
verification or a proof of Collatz.
