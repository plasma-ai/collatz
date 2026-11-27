---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence
title: "Evidence for canonical boundaries and weighted cuts"
desc: "Recomputes complete periodic residue cycles, a finite parameter cover, exact lattice certificates at every precision and all ordinary controls."
tags: []
sources: []
created: 2026-10-27T14:56:13Z
updated: 2026-10-27T15:00:49Z
---

# Evidence for canonical boundaries and weighted cuts

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/main.py|main.py]]: ...

***

Run the full check in the prepared project environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/evidence/main.py
```

The default check is complete and has no quick mode. Expected runtime is
about five to ten minutes; the large every-precision certificate dominates.
The arithmetic is exact integer and Fraction arithmetic, with the project's
declared gmpy2 dependency providing exact large integers. Floating-point
ratios in diagnostics are not theorem checks. No network, PDF, private
path or cached success record is read.

## Checked obligations

- Rebuild the complete coefficient cycles for 23,223,233, including all
  parity progressions, the entire fifteen-row 233 table and every uniform
  exit. Check the six literal boundary fixtures and the C=940,n=213 fixture.
  The infinite 233 conclusion uses the proved stable-residue reduction in
  [[theory/g2_divergence/L4759_literal_233_boundary_exclusion/_index|L4759]].
- Check the canonical coefficient and boundary height inequalities of
  [[theory/g2_divergence/L4758_canonical_boundary_coefficient/_index|L4758]],
  the four uniform greedy-past exclusions and 6,767 parameter replays.
  Recompute the complete C=940,n=47+166j cover through n=10^18; fail
  on any unresolved leaf. Its maximum is 73 at n=913035873735388421.
- Compare the minor gcd and Hermite index in
  [[theory/g2_divergence/L4760_weighted_cut_lattice/_index|L4760]] on
  254 nonempty words, reconstruct reductions on the original fixed powers
  and periodic fixtures, test 7,569 primitive lifts, and compare 665 small
  weighted shortest-vector results against exhaustive enumeration.
- Verify the complete ordinary futures of both retained nonpowers, then
  certify the product inequality for every precision through 4,789 and
  163,227, respectively, with no coefficient cutoff. Recheck the retained
  nearby nonpower at every precision through 4,032. The proof translating
  exact weighted minima to all products is in
  [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/boundary_instruments/nonpower_products|the product-certificate argument]].
- Check 389 actual exact-power repetition decompositions, all 300 moving
  periodic-bank cases, the signed and quinary controls, 1,585 three-return
  determinants, 125,823 conditional-cylinder bounds, 992 rational-target
  separation tests and the 18-bit finite pd-cone census. The universal
  source theorem, measure argument and recurrence argument are on their
  owning pages; these finite checks do not establish those theorems.

## Inputs and provenance

`assets/near_power_nonpower.json` stores the exact positive integer U
found by fair binary word sampling with seed 4758 and an ordinary CRT
lift below 3^3020. The checker reads U and independently verifies the
ordinary source, its complete future, its real size and every claimed
precision. The seed is construction provenance, not a success criterion.

The other exact inputs are `terminal_bank/evidence/assets/weak_fake.json`
and `strong_fake.json` under the enclosing bounded-depth research folder.
The literal greedy replay comes from the parent joint-residue evidence;
the finite cover engine comes from its `phase_filters/evidence/util/`.
All paths are resolved relative to the programs. No duplicate success
logs or private scratch files are required.

The driver uses `Checker.finish()` and every failed obligation exits
nonzero, including with Python optimization. Disposable diagnostic JSON
is written only to ignored `output/`. The large certificate is marked
`evidence: full` so a quick corpus evidence run does not silently reduce
its scope. Passing awards no independent review tier, no exact-power
product saving and no unrestricted-H2 exclusion.
