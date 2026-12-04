---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/evidence
title: "Evidence for physical returns and exact arithmetic limits"
desc: "Fixed word certificates, complete bounded graphs and seed domains, all rotation-pair defects, a complete stated translation range, and native controls recomputed with exact arithmetic."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:47:16Z
---

# Evidence for physical returns and exact arithmetic limits

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/physical_returns/evidence/main.py --details

The default runs every leg; there is no reduced-coverage quick mode.
Required inputs are the exact words and integer constants embedded
in `util/checks.py`. Arithmetic uses Python integers and Fraction.
The repository `tools.Checker` records leg failures and the entry
point returns its exit status. All mathematical guards remain active
under `python -O`. No local state or discovery log is an input.

The checked clauses are:

- The nonproportional cofactor identity and unrestricted-coefficient
  counterexample supporting L9600's hypothesis boundary.
- Every source and target phase in L9601, both full-divisor identities,
  its 73 maximum-anchor trials and all 17 odd-phase trial domains.
- The entire graphs on labels 1,...,4161 at offset 5 and 1,...,52173
  at offset 71, with exact complete cycle lists.
- All 2080 common-flank rotation pairs of L9603, the exact minimum
  defect and phase extrema, plus L9602's gcd identity on fixed witnesses.
- Every one of the 43550 stated scale-one, one-cut translated starts
  for 65 shortcut steps with the strict source cap; this scope does
  not include other cuts, types, scales or windings.
- The terminal unit and four specified native 3x-1/5x+1 pure-return
  controls, coefficient-lattice failure, source-coalescing inverse
  lift and local rebasing checks.

The general transfer and finite-decision arguments are the written
proofs, not extrapolations from this evidence. The complete finite
graphs and specified pair or seed counts are computational results.
No leg asserts arbitrary ordinary-unit seed nonemptiness or raises
verification standing. The code produces no files or cached success
artifacts. Expected runtime is a few seconds on a contemporary host.
