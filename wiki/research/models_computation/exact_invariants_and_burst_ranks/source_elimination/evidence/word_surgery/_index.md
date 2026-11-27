---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery
title: Exact native word-surgery evidence
desc: Complete finite source searches, symbolic guarded quarter absorption, template progression certificates and literal control paths, with optimization-safe checks.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:39:47Z
---

# Exact native word-surgery evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/main.py|main.py]]: ...

***

This evidence supports the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/word_surgery|word-surgery construction and its bounded failures]]
and the exact finite arithmetic in
[[theory/models_computation/source_elimination/L8722_guarded_quarter_return_absorption/_index|the guarded quarter-return theorem]].
It confers no independent tier. Every input range, word and exact fixture
is specified in the mathematical account and the named helper modules.

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/main.py
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/word_surgery/main.py
```

The default runs every check. It uses exact integers and rational numbers,
with no network, solver or Lean dependency. Expect approximately one minute
per run, depending on hardware. A failure returns nonzero, including under
Python optimization. Component JSON and logs are regenerated in ignored
`output/`; none is read as a cached success.

## Mathematical coverage

- Three-even-run enumeration uses rank-derived exponent bounds, and the
  arbitrary inverse tree keeps both native siblings through each stated
  charged clock. The full initial odd-only prefix is decoded by its
  ternary valuation; it is not charged to that clock.
- Local edit checks retain complete incoming valuations, original rank,
  positive integrality and literal parity. Adjacent normal-form and
  height panels are finite; universal two-edit redundancy is not claimed.
- Negative-five and rational-center checks verify uniform linear price
  certificates for every successful template over its whole admissible
  progression. Their input ranges are finite and do not select a template
  for every positive original.
- Quarter checks reconstruct all native guards and 72 exact coefficient
  rows, including the minimum 3^17/2^35. The written proof converts this
  finite table into the all-i>=14 assertion. Finite code checks support,
  but do not replace, the arbitrary finite-code induction.
- Binary-cylinder compilers enumerate direct absorption through 11 and
  absorption/first return through 15, preserving a disjoint partition.
  Both length 22 expanding blocks are checked to be first returns.
- Separate arithmetic implementations check the same word identities,
  original price window, earlier unequal-clock meetings and natural
  3x-1 opposite-guard mirror. These are author-level cross-checks.

The code uses the shared `tools.Checker` interface and explicit internal
failures. Large search counts are scoped by exact inputs, not treated as
evidence of a universal occurrence or termination assertion.
