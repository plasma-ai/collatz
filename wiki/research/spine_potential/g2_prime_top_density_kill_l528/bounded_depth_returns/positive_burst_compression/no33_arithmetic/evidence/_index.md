---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/evidence
title: "Exact evidence for accelerated arithmetic separation"
desc: "Finite author checks retain complete orbit guards, full primitive heights, singular systems and counterexamples."
tags: []
sources: []
created: 2026-10-27T20:58:32Z
updated: 2026-10-27T21:05:44Z
---

# Exact evidence for accelerated arithmetic separation

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/evidence/main.py
```

The implementation uses exact integers and rational numbers, with the
repository's SymPy dependency only for the small polynomial-gcd tests.
Default execution checks the accelerated map and its converse on finite
positive sources; exact complete native control cycles; unequal Gaussian
forms for multipliers 3 and 5; same-original sparse ramp windows and their
terminal anchor; all small-order local patterns; the retained Thue--Morse
crossover; binary splitting, weighted-kernel determinants, polynomial common content,
and the negative
minor. Inputs in `assets/cases.json` are mathematical specifications and
expected exact values, replayed from scratch, not cached success output.

`--quick` omits large crossover degrees and uses only M=128 in the local
pattern exhaustion; it explicitly reports this reduced domain. The full
check is single threaded and takes a few minutes on a typical workstation.
It exits nonzero on any failed obligation, including under `python -O`.
Disposable output belongs only in the ignored `output/` directory.

The finite ordinary sources in different rows are different integers; they
are not an infinite witness. No finite sweep proves L4465 or L528 or the
asymptotic lemmas. The proofs remain author-recorded, with no independent
verification or formalization claimed.
