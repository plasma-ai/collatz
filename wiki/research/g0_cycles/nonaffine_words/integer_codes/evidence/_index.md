---
name: research/g0_cycles/nonaffine_words/integer_codes/evidence
desc: "Exact replay of bounded graph completeness, delayed codes, seven weighted returns, residue controls and basin witnesses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:38:48Z
---

# research/g0_cycles/nonaffine_words/integer_codes/evidence

[[research/g0_cycles/nonaffine_words/integer_codes/_index|..]]

[[research/g0_cycles/nonaffine_words/integer_codes/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/integer_codes/evidence/main.py
```

Default and `--quick` both run the full deterministic check. Runtime is
normally a few seconds or less. Dependencies are Python's standard library,
`tools.Checker`, `tools.evidence_parser`, and the adjacent `util/` modules.
All arithmetic is exact integers and fractions. Every mathematical guard
raises on failure even under `python -O`; a failed check exits nonzero.
Disposable results go only to ignored `output/` and are never read as inputs.

`assets/inputs.json` retains the exact source exponent word, native forcing,
control seeds, and seven weighted-return parameter quadruples. The seven
quadruples were selected by finite exploration of this source's weighted
means. They are witness inputs, not a completeness claim about that search.
The checker reconstructs their trajectories rather than trusting reported
transient words or saved cycles. No private data or earlier output is needed.

The full check covers these distinct obligations:

- The prime and order certificates, literal primitive source, and the entire
  forcing-13 graph on positive odd integers below 11715. Every target rotation
  is checked for monotone exponents and pairwise nonexpansion, as required by
  [[theory/g0_cycles/L2810_prime_monotone_image_obstruction/_index|L2810's finite reduction]].
- The exact minimum-delay witness, 328-state and protected 480-state
  prefix-filter machines, every signed control row, all native source edges,
  and the global-commutation failure at 1. Integer samples are evaluated
  through their complete eventual tails. The universal positivity and finite
  extension argument is written in
  [[theory/g0_cycles/L2809_delayed_integer_cycle_compiler/_index|L2809]].
- All seven actual weighted transients, full native and normalized conductor
  checks, primitive period and original rank, target-to-seed reversal, the
  source-arc inverse and every recovered source valuation. Their finite codes
  include all 50 identity controls. This is witness replay, not the previous
  million-parameter weighted search.
- The modulo-9 integer inverse branches and failed quadratic repair used
  alongside [[theory/g0_cycles/L2808_global_odd_commutant_rigidity/_index|L2808's universal written proof]],
  exponent-relabel conductor controls, and the two source-only forcing controls.
- Every one of the 2520 mixed-residue classes for 0<=a<=5,0<=b<=3, with
  literal paths to (4^t-1)/3 and then 1. The largest constructed witness has
  12876 bits. [[theory/g0_cycles/L2811_basin_mixed_residue_density/_index|L2811's proof]]
  supplies all a,b, not extrapolation from this finite range.
- The 159 primitive positive rational necklaces with length at most 5 and
  exponent total at most 10, their phase-set matches modulo 3,9,27 against
  the four specified sources, and the explicit 23/37 match. These are the
  declared finite past-residue controls only.

The expected outcome is `ALL CHECKS PASS`. None of these checks supplies a
nontrivial smaller target from every ordinary source, independently reviews
the author proofs, or changes the standing of L526.
