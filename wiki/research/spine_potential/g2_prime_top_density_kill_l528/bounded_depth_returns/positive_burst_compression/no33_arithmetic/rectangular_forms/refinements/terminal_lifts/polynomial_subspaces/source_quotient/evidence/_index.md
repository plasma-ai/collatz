---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/evidence
title: "Exact source-quotient and positive-partition evidence"
desc: "Replayable integer witnesses and rational calculations check finite failures, repairs, quotient prices and motif products."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:56:15Z
---

# Exact source-quotient and positive-partition evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/evidence/main.py|main.py]]: ...

***

Run the complete author check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/evidence/main.py
```

The entry point uses Python integers, exact python-flint integers,
rationals and polynomials, with one native thread and `tools.Checker`.
Every failure propagates to a nonzero exit, also under optimized Python.
There are no external or private-path inputs. Expected full runtime is
about twenty minutes with memory below 4 GiB. The `--quick` option skips
only the six quotient recomputations at orders 24 and 36; all large
retained vector witnesses still run. It explicitly reports reduced scope and takes about ten minutes. The entry point is marked `# evidence: full` so the repository-wide quick evidence sweep does not start this longer package.

The 39 JSON inputs contain actual binary words, integer vectors or full
rational shifts, with computed fields rechecked rather than trusted.
The deterministic words are Thue-Morse, least-period-ten $1010010101$,
and one fixed binary sequence generated from the recorded seed 1709.
The prefix permutations use seed 41012. All input words themselves are
retained, so these seeds are convenience specifications, not custody pins.
Witnesses were obtained by exact kernel and saturation calculations;
verification checks their equations, independence, saturation, source
pairs, complete gcds and heights directly instead of replaying a slow
discovery search.

The full finite domain comprises:

- All 87376 consecutive head determinants at orders 2 through 8, including their full degree-drop and leading-coefficient spectra.
- All 4672 local words of lengths $3n$ for $n=2,3,4$, twenty exact
  spaced-cofactor matrices at orders 2, 3, 6 and 9, and exact area-price
  inequalities at orders 2, 3, 6, 12, 24, 36 and 100.
- Twelve full saturated source quotients for three fixed words at
  orders 6, 12, 24 and 36. The metric, image ideals and exact Gauss
  inequalities are recomputed; LLL output alone is not a shortest-vector
  certificate.
- Three coprime paid vectors failing both local tests, their explicit
  companions, fifteen fully primitive even-column pairs, and four joint
  companion kernels including the failed one-column repair.
- 67 independent abstract three-integral minimum cases, with 11 needing
  the second Gauss vector; 102 genuine prefix changes; and the rational
  prefix relaxation defeated by an exact safe-line certificate. Greedy
  digit reconstruction rejects that relaxed scalar as an actual word.
- Both motif maps, 510 actual finite parity prefixes and their odd-endpoint lifts, 18724 contiguous
  partitions and 67928 arbitrary partitions, checking every retained
  primitive core and the full projective gcd on odd-endpoint positive realizers. Literal signed/quinary cycles, two nonunit determinant
  leading coefficients and bounded-schedule diagnostic cases also run.

The uniform statements are the prose proofs of L4493-L4496. These tests
neither prove L4497 nor exclude an infinite GE source. A finite positive
parity realizer, a formal word, and one fixed positive ordinary source
remain distinct objects. No independent verification tier is asserted.
