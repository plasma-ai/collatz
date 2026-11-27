---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence
title: "Exact paired-carry evidence"
desc: "Literal positive prefixes, low-weight counting, full primitive filters, source deflation and the fixed distinct-window zero-evaluation witness."
tags: []
sources: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:30:38Z
---

# Exact paired-carry evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/main.py|main.py]]: ...

***

The deterministic entry point is `main.py`. It uses Python integers,
exact fractions and the repository's Checker. From the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/main.py
~~~

The full check normally finishes within a few seconds in one process.
There is no reduced mode. Mathematical failures produce a nonzero exit
under ordinary Python and Python -O. Output JSON is disposable and is
written only below the ignored `output/` directory.

## Coverage

The propagation group replays 508 literal positive prefixes, verifies
whole affine pullbacks and the high-weight escape, checks exact finite
multiset bounds, and tests a formal aperiodic bounded-carry control.
The deflation group examines 2064 polynomial/word cases, including 224
constant-column relations, four iterated positive repetitions, and five
large-height exceptions. Moving filters are constructed through degree
128 and replayed on all 1022 words of lengths one through nine.

The exact accepted witness in `assets/zero_line.json` is checked by
direct integer arithmetic: all six constant columns, thirteen distinct
windows, source coefficient, entire primitive pair and precision, failure
of weighted dominance, and the complete shortcut orbit to 1. It was
found by integer-kernel reduction on finite positive lifts; that discovery
search is not a verification premise. No cached success or private path
is read.

The infinite low-weight theorem, general deflation theorem and filter
classification rest on their written proofs. No finite sample proves
L528, a uniform supplier, or an infinite positive integer realization.
