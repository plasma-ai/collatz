---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/evidence
title: "Gap-trade and donor evidence"
desc: "Exact positive words, complete convergent histories, all-future donor exclusions, all-length periodic-factor budgets, and recurrence controls for L8407–L8409."
tags: []
sources: []
created: 2026-10-28T07:40:00Z
updated: 2026-10-28T08:07:32Z
---

# Gap-trade and donor evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/evidence/main.py|main.py]]: ...

***

The owner is the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/_index|source-descent argument with exact gap and occurrence limits]].
This is author evidence for L8407–L8409. It supplies no independent review,
no proof of L528, and no sample of a divergent positive original.

## Inputs and coverage

`assets/fixtures.json` retains exact accepted inputs from finite gap and
inverse-word searches: three signed quarter-price word pairs, the source
$703$ multiple-gap witness, the three complete cycle-factor target domains,
five positive bank entries, and five power-of-two terminal exponents for
the ordinary density counterfamily. The words and values are the inputs;
no discovery log or cached success is used. The checker recomputes every
ordinary path and endpoint from these integers.

The full run checks the following obligations.

- Literal positive inverses and the period deletion identity at odd indices
  $0,1,2$ for $3x+1$, $3x-1$, and $5x+1$, including nonzero prefix deposits
  and a terminal zero gap. The source $703$ tests a multiple-gap move when
  no individual gap reaches its period.
- All three $34$-to-$32$ signed words, original multiplier floors, endpoint
  identities, complete trajectories to $1$, exact full initial depth, aligned
  clock/count offsets, and the absence of each specified inverse word from
  its entire later future.
- For source $15818159871$, every target $0,\ldots,34$ and pre-cycle
  endpoint through $218$: direct guarded inverse enumeration and a separate
  valuation-based selector agree and give no event. The only expanding
  odd-start tail words, $1$ and $101$, are checked as well. The proof on
  the owner page excludes all other donors meeting the infinite cycle tail.
- All inverse factors of the negative cycle $-5,-7,-10$ at every target
  before the first multiplier floor loss for sources $27,31,15818159871$.
  Each factor loop stops at its exact ternary valuation quota, which the
  proof shows exhausts every length. It does not use a fixed word-length
  cutoff for this exclusion.
- The positive bank words and the complete avoidance automaton for
  $\{110\}$, with its exact rational potential. The maximum contacts of
  $1110$ with the specified periodic palette are recomputed over every
  phase. Five ordinary completions reach their declared powers of two.
- Rational phases from $1$, $110$, $1110$, $11110111000$, and additionally
  $10$ for multiplier five, at targets $1,\ldots,200$ and the two hard
  fixture values, through factor length $60$. Exact integrality, positive
  replay and height inequalities are checked. The positive $3x-1$ cycle
  tests twenty inverse laps. These finite phase samples support the
  elementary written proof; they do not establish its infinite conclusion.

The bounded discovery searches themselves are not required evidence. In
particular, no claim here depends on a purported exhaustive bound for all
signed or zero-deletion words. The all-length exclusions are exactly the
stated cycle-factor exclusions.

## Reproduction

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/evidence/main.py
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/evidence/main.py
```

The implementation uses the standard library, exact integer and Fraction
arithmetic, and the repository's `Checker` and `evidence_parser`.
Full and `--quick` runs have identical coverage. It writes no files and
resolves its input relative to the entry point. Failures exit nonzero,
including under optimized Python. Expected runtime is under two minutes
with memory below one GiB. A successful run prints `ALL CHECKS PASS`;
the count is diagnostic rather than mathematical warrant.

## Limits

The clock/count theorem, forced recurrence, finite-bank finiteness and
reference-height horizon are written proofs. The program does not replace
their quantifiers with finite samples. The cycle-tail and valuation-budget
arguments are the explicit bridges for the two unbounded finite certificates.
All standing remains author-recorded, tier 0.
