---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/evidence
title: Exact guarded-source and lattice evidence
desc: Reconstructs fixed powers, guarded cylinders, positive gain witnesses, switch heights, simultaneous lattices, primitive positive pairs and the signed and quinary controls.
tags: []
sources: []
created: 2026-10-28T10:26:06Z
updated: 2026-10-28T10:26:06Z
---

# Exact guarded-source and lattice evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/source_lattice/evidence/main.py
```

The full deterministic check normally takes under ten seconds and
has no quick subset. Python integers and fractions carry obligations;
floating logarithms only display diagnostics. Failure exits nonzero,
including under Python optimization. Disposable results go to
`output/results.json` and are not evidence inputs.

The [owning analysis](../_index.md) links L4784 and L4785's proofs.
The finite checks do not prove those universal conclusions or any
boundary exclusion, full-joint count or H2 bridge.

`util/arithmetic.py` checks terminal congruences and their converse
on 30,600 finite cases, the four rejected power extensions, the
overshoot and deposit examples, reduced switch heights through
nine macros, positive lattice gain witnesses, and a single fixed
power through eight cuts of code 01101001 for each alphabet.
Those gain witnesses are lower bounds rather than optimized maxima.

`util/lattice.py` checks N=122420,5334230,121428230 through two
actual macro cuts each, and exact positive-pair heights on smaller
original powers N=3590,50390,84230. Large powers remain linear
symbolic expressions in their original 3^(N+o-h); modular reduction
does not change N. The critical arithmetic precision tests do not
assert literal words at those precisions. The norm and polynomial
examples check their stated valuation limits. The abstract
boundary-incidence example is labelled non-orbital.

The periodic fixture constructor is the retained
`joint_residue_transfer/evidence/util/cuts.py`, relative to the
surrounding `power_separation/` directory. The nonpower assets are
`bounded_depth_returns/terminal_bank/evidence/assets/weak_fake.json`
and `strong_fake.json`. These are existing corpus inputs; no private
working files are required. The seven periodic roots and their literal
first-boundary guards are recomputed. Both nonpowers retain their U
and first 128 accepted blocks. The signed cycle uses z=x-1 and the
quinary prefix uses z=3x+1, with no universal control exclusion.
