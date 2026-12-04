---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/evidence
title: Exact evidence for moving exit banks
desc: |
  Reconstruct fixed-residue power classes, positive pd completions, saturated full content and charged precision witnesses.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for moving exit banks

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/evidence/main.py
```

The same command with `python -O` retains every check. The entry point
uses the shared Checker; all helpers raise explicit failures. No cached
success report is read. Output goes only into ignored `output/`.
The calculations use integer, rational and exact polynomial arithmetic,
one thread and less than 4 GiB. No enormous modular-exponent witness is
expanded into an integer power, and long certified zero tails are proved
by their exact formula rather than simulated.

## Inputs and complete checks

- `assets/lattice_cases.json` gives all 160 source, extra-zero-count and
  bank-index inputs, on sources 28,704,77032,63728128,2^60, with r=0..3.
  Each actual source history is reconstructed with a 20000-step ceiling
  and stops at its certified positive cycle. The retained cases are
  replayed in full. Saturated integer bases, all maximal-minor identities,
  image indices and coordinate ideals are recomputed. Tracked Smith
  matrices check 800 individual full contents, including nonprimitive
  coefficient vectors.
- `assets/double_cases.json` gives 196 ordinary-source three-exit banks.
  The same five sources and
  66779320296846983051085941327477637937 are used. The complete raw
  initial and shifted forms are recomputed; all initial zero shifts,
  full dyadic content and 73 unique-minimum precision formulas are checked.
  The all-zero positive cycle and signed cycle are separate negative
  controls. Five quinary sources check the changed branch correction and
  the actual shifted lattice z=1 modulo three.
- `assets/precision_frontiers.json` retains 45 concrete witnesses on
  r=1,2,3 and starting exit indices 0,1,2. It stores weights and exact
  claimed coordinates, never a trusted success flag. The replay rebuilds
  each old minor budget, tests all zero constraints and both nonzero
  guards, recomputes full content, primitive coordinates, price and Q,
  and solves the exact minimum-price problem at the witness precision,
  last feasible precision and first infeasible precision. Nested
  congruence lattices exclude every higher raw precision at that budget.
  These witnesses improve the old minor vector but do not certify a
  maximum Q among all budgeted vectors.
- Separate exhaustive original-coordinate boxes check 18 price minima
  at sources28,704, r=1,2,3 and three required precisions each. Their
  enclosing bounds come from the raw-coordinate prices and two-by-two
  minors, independently of the convex breakpoint enumeration.
- All 45 specified-value progressions h*2^N are tested completely within
  their stated small-factor scope and contain no affordable member.
  A known source28 Bezout lift at its own exact budget is a positive
  optimizer control. The full precision-congruence witnesses permit
  other odd values and are not excluded by these negative tests.
- `util/power_classes.py` checks the symbolic source28 huge exponent,
  its exact modular classes, the complete 564-element source566 orbit
  and m_*=47, 92 quinary residual rows and the signed vanishing form.
- `util/pd_residuals.py` proves the full positive completions and pd tails
  for r=3,4 of L4331. `util/patterns.py` does the same for m=1,2 of
  the arbitrary-width common-zero family, and derives the exact residual
  polynomial pair, nonzero resultant and numerical content at three
  actual positive lifts. These sources vary and are convergent controls.
- `util/three_exit_prices.py` exhausts the same original budget 2^65
  at the two neighbouring source77032 banks. The exact optimum rises
  while q rises; both preceding anchors satisfy the global pd inequality
  through their certified cycle tails.

The proof pages carry the universal arguments. This finite evidence
does not establish DIV+H2 occurrence, a useful asymptotic height law,
independent verification or Lean standing. See [the sketch](../_index.md)
and [the failure scopes](../scope.md).

`assets/README.md` and `util/README.md` describe the files in those
folders.
