---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/evidence
title: Exact evidence for balanced excursion certificates
desc: Integer and rational checks of complete prefix forms, gcds, mismatch precision, pd anchors,
  minima and the specified surplus bounds.
tags: []
sources: []
created: '2026-10-26T05:52:49Z'
updated: 2026-10-26T05:55:32Z
---

# Exact evidence for balanced excursion certificates

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/evidence/main.py
```

The full deterministic run takes under ten seconds on a typical
workstation, uses only integers and fractions, and needs the repository
Python environment. It has no reduced mode. The shared Checker records
all obligations and fails with a nonzero exit, including under python -O.
All inputs are explicit stage formulas and ranges in the retained code;
no cached output or private file is read. Disposable results are written
to ignored output/calibrations.json.

The driver checks four finite domains:

- Sixteen stages of the k=1 ordinary-minimum construction and the k=2
  envelope construction, including finite pd inequalities and exact
  affine values. Separate positive integer prefix realizers at lengths
  40,85,190,456 check every literal parity. Those are different seeds;
  the checks do not assert anything about their infinite tails.
- Sixty-four stages each of k=1,2,4 for the shallow-period forms,
  including complete gcd nine, first-mismatch precision at the first
  eight cuts, and the strict bound 16 for the k=4 bank.
- Sixty-four stages for constant k=1,2,3,4, a mixed 1,2,3,4 schedule
  and an eventually-three schedule, plus sixteen stages of increasing
  multiplicities, for both primitive period banks. Full prefix heights
  and complete gcds are computed; exact nonzero valuations are checked
  at the first eight stages of each schedule.
- Ninety-six stages of the linearly growing perturbed-depth comparison
  and 256 of the slow-depth congruence-balanced construction. The latter
  checks complete contents 1,3,9 and all three strict bounds below 16.
  Exact valuations are checked at the first eight stages. Elementary
  rational rotation and stage-constant inequalities are also checked;
  these are calibration inputs, not a general-H2 theorem.

The infinite statements of L4900, L4901 and L4902 have separate written
proofs. The finite driver does not turn its samples into asymptotic
statements. The coefficient formulas, actual finite integer lifts, and
residue valuations provide distinct checks of the arithmetic identities.
No independent examination or formal verification is claimed.
