---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/evidence
title: Actual-carry transfer and supplier evidence
desc: Exact finite transition checks, fixed positive histories, source-height plateaus, all-length price comparisons and fully priced branching-component companions.
tags: []
sources: []
created: 2026-10-28T08:29:00Z
updated: 2026-10-28T08:29:00Z
---

# Actual-carry transfer and supplier evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/evidence/main.py|main.py]]: ...

***

This driver supplements the proof of
[[theory/g2_divergence/L4726_actual_carry_h2/_index|L4726]]
and checks the finite constructions and failures in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/_index|supplier argument]].
It uses Python integers and `fractions.Fraction`, with the repository
`Checker` and `evidence_parser`; it needs no private inputs or downloads.
All sources and witnesses are constructed deterministically by the helpers.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/carry_transfer/evidence/main.py
```

Expected runtime is under a few seconds, with modest memory use. There
is no reduced mode. The output is disposable `output/results.json`;
rerun the driver rather than trusting cached output. Every mathematical
obligation uses an explicit check that also runs under `python -O`.

The checked domains are:

- `util/graph.py` and `util/transfer.py`: exact carry transitions at
  C=5, S=1,...,8 (6138 edges, including 954 subunit and 1304 high-carry
  exponent-one tests), and all exponent-one high-carry paths at S=7,C=5
  (1287 paths, maximal length seven). The zero merge is represented
  by one absorbing edge; nonzero edges retain exact valuation guards.
- `util/transfer.py`: 16569 actual initial pairs, with original sources
  all odd n<512 and 1275,1407,10087,15039,21845,1644539,16324603;
  s=1,...,6 and all positive odd K<2^s. Every pair is continued to
  merge or its first nonnegative-carry guard failure, with a length
  cap that fails if reached. There are 1589 merges and 14980
  negative-carry boundaries. The two signed and quinary one-step
  counterexamples are checked on actual histories.
- `util/plateaus.py`: h=1,...,96 and s=1,...,6 in the source-paid
  plateau family, totaling 576 fixed pairs and 27360 odd steps. It
  also replays both literal branching circuits and their exact prices.
- `util/prices.py`: all 638 odd sources at most 1276, each to its
  first repeat, with every repeated cycle's price below one. Their
  first-visit prices are compared at the initial P>=1 prefixes of
  1,3,27,39,1275. The source-height reduction on the owning page makes
  this complete over all improving inverse lengths at these finite
  endpoints. Present-domination checks include a full final cycle.
- `util/supplier.py`: one least positive source for every word of
  lengths one through five over the two branching circuits, with
  the exact binary residue and n=-2 modulo 729. All 62 six-step
  useful tails and prescribed prefixes are replayed, then each
  coupling continues to merge or its first guard failure. The five
  merges, 46 negative-carry exits and 11 negative-excess exits are
  checked, including the literal 514176091 success and 59047
  failure. The phase obstruction is tested on all applicable odd
  sources below 4096. Finally, the nonmerging bound 2^a<3C is
  checked on 2542 edges at C in {2,3,5,8}, S=1,...,6.

These checks confer no independent tier. They do not assert an
infinite positive realization of a formal carry path, a reduction
from H2 to a finite language, or occurrence of a useful companion
on an arbitrary divergent-H2 source. The proof of L4726 is algebraic
and integer-sensitive; the finite graphs do not replace it.
