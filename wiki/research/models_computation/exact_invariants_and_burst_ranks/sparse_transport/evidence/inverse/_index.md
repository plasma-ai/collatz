---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse
title: "Exact inverse transport evidence"
desc: "Runnable whole-class inverse searches, literal merger inputs, excursion payment checks, separate forward oracles and original-source controls."
tags: []
sources: []
created: 2026-10-26T19:35:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact inverse transport evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/main.py|main.py]]: ...

***

This evidence supports the finite scopes of
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/inverse_constructor|the guarded inverse constructor]]
and the author-recorded arguments in L5159--L5163. It is not independent
verification, a convergence proof, or a bound on residual positive energy.

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/inverse/main.py

The full default run takes approximately ten seconds on a recent workstation;
allow several minutes on a slower machine. All arithmetic is integer or
`fractions.Fraction`; dependencies are the repository environment and local
files. No network, Lean build, private input, or cached success is required.
It writes nothing. `--quick` omits the seven large binary-class searches and
the two coupled fractional searches; all other checks still run. A cap
exhaustion or failed obligation exits nonzero, also under `python -O`.

The exact inputs are [corners.json](assets/corners.json), seven original
states with frozen actual roots, and [mergers.json](assets/mergers.json),
three literal smaller-source words. These inputs were obtained by the
constructor. Each root and word is independently replayed from its integer
source; no recorded verdict is consumed. The class negatives and coverage
counts are recomputed by exhausting the guarded constructor.

The checked clauses are:

- 132 literal reserve instances, 213859 reverse nodes through length20;
  this finite check supports, but does not prove, the all-clock argument.
- Full incoming enumeration against 342 direct source states of height
  below1024 and their194 targets.
- 336 single-source inverse searches compared with a separate enumeration
  of every smaller positive forward source (282 positive cases).
- 138 symbolic progression searches with219 small forward-source
  comparisons (181 positive cases). Finite exceptions below a tail
  threshold are explicitly excluded from negative-oracle assertions.
- Literal W and ladder witnesses at sources19,55,1459, complete fixed-cut
  classifications, and four slope-matched affine ladder identities with
  positive unit lifts.
- 2820 coupled excursion examples, 219 contracting examples with s<d,
  sixteen modular exponent lifts, the sparse source919, both payment
  counterexamples, and the s=0 complement.
- Four original labels, including labels that physically coalesce,
  six occupation horizons through64, and rejection of a repeated reset
  after the original record has already fallen.
- Full incoming-fiber exclusions along the four stated excursion chains,
  with all halving tails under the proved height bound.
- In full mode, seven complete binary unit-class exclusions at q<=b,
  and the coupled progression with E=8,12. Coverage is exactly3/81
  and559/6561, with no finite exceptions and with the least source
  uncovered. This is a finite guard census, not a density estimate.
- Native quotient replay of the stated 3x-1 and5x+1 cycles, their
  quadratic positive-source energies, and the simple ray's linear energy.

`util/search.py` is the literal first-crossing search. `util/guards.py`
keeps the parameter residue, exact affine value and every new ternary
digit. It can stop a successful branch at an infinite tail, leaving its
finite exceptions explicitly unresolved. The retained large tests have
threshold zero, so their negative complements have no such holes.
A `complete` field means the search was not node-capped; it is not by
itself a negative verdict when a finite exception is listed.

`assets/README.md` describes the files in `assets/`.
