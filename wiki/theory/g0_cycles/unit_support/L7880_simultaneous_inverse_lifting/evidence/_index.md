---
name: theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/evidence
desc: |
  Exact supported seed searches, conditional full graphs, primitive loop witnesses, balance certificates and source-incidence checks.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:20:35Z
---

# theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/evidence

[[theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/_index|..]]

[[theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/evidence/main.py

The default run rebuilds every declared finite domain, ordinarily in a few
seconds. It uses exact integers, fractions and rational ranks in the
repository environment. All source fixtures and literal witnesses are
embedded in `util/`; no saved output or private file is a required input.
Generated JSON is written only to ignored `output/`. The same run with
`python -O` retains every obligation check and has been exercised. The
driver uses the shared `Checker` and returns nonzero for any failed
mathematical obligation, aggregate domain check or safety cap.

Coverage includes all supported seed residues below $10^{12}$ on the
specified control sources, order-based power seeds, two-jump and
source-promoted arc selectors, conditional complete unit-row graphs,
predecessor closures, every cyclic ordering of the five-row guard
counterexample, balanced atoms through length nine, every declared
exponent-word ordering and merged-word test, the sharp five-prime dual,
first descent for every odd start through 2083333, exact cyclic incidence
ranks, and six literal accepted-product balance pivots.

The conditional graph enumerator imports the retained fast Pell and local
valuation implementation by repository-relative path from
`L7876_signature_neighbor_budget/evidence/util/`, whose local interface
imports L7856's arithmetic. This is an implementation dependency and an
explicit conditional use of L7856's finite-index reduction. Neither the
finite-index theorem nor its separate ternary-label injection acquires
independent verification from this run. Counts through a height bound,
literal witnesses and the new elementary proofs are independent of those
completeness assertions.

The mathematical owners are
[[theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/_index|L7880 for inverse integrality]],
[[theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample/_index|L7881 for the primitive guard counterexample]],
[[theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/_index|L7882 for the minimum anchor and finite convergence premise]],
and [[theory/g0_cycles/unit_support/L7883_balanced_coset_mean/_index|L7883 for the incidence-mean law]].
The finite census scopes and their role in the open target are stated in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/support_graph_repairs|the support-graph analysis]].

Universal statements rest on the written arguments. In particular,
all-length exclusions are proved by the prime dual or minimum anchor,
not by extrapolating the length-nine balance census or the merged-word
searches. These are author checks, not independent review.
