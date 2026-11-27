---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence
title: "Replay the exact coefficient-profile evidence"
desc: "Complete polynomial, prefix, native-content, rank and selected-module checks; finite evidence only."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:22:16Z
---

# Replay the exact coefficient-profile evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/main.py
```

The default is the complete check, using one FLINT thread and normally a few
minutes under a 4 GiB memory ceiling. Python, python-flint and `tools.Checker`
come from the repository environment. `python -O` retains every mathematical
guard. There is no reduced quick mode and no output file. A nonzero exit means
some required obligation failed.

The checker reconstructs the explicit periodic rows from their small integer
parameters, evaluates with the actual homogenization, and computes the complete
original prefix independently in integer and rational implementations. It checks
every polynomial equation, successful full modular point ranks, original-pair
ranks, exact native divisions and strict integer prices. Full pair gcd gains
are separate finite observations and are not used by the uniform theorem.

The files under `assets/` are mathematical inputs, not success receipts:

- `profile_body_rows.json` contains ten actual integral families, full prefixes,
  interval bounds, degrees and heights. Each literal row is checked independently
  of the sparse kernel discovery routine. The two Thue--Morse rank cutoffs are
  reconstructed from all coefficient equations.
- `alternating_boundary.json` contains the actual order-seven lowest pair,
  its constant ambient vector, and the degree-22 repair. Exact coefficient
  dimensions and the degree-31/32 depth boundary are recomputed.
- `center_replacements.json`, `period_three_replacements.json`, and
  `period_four_replacements.json` contain the actual changed-span families.
  Their full equations, prices and ranks are replayed; the asserted largest
  reduced degrees are checked by the exact endpoint coefficient dimensions.

The unchanged center fixture is read from
`ghost_recovery/evidence/assets/center_six.json` relative to the parent account.
That owner's complete entry point is also rerun, including its primitive
dimension-66 body, dimension-60 intersection and all six quotient equations.
The new native-content calculation never substitutes a different coefficient row.

The periodic grids comprise 24 period-two cases, 48 period-three cases, six
undivided period-four failures, twelve main native profile cases and 42 cross-phase
cases. Controls include the order-one rank boundary, expensive lifts at
$K=8,2^{64}$, paid zero-pair families, and every specified positive signed-three
and quinary cycle. All checks use exact integers, rationals or finite fields;
floating logarithms only propose strict floors subsequently checked exactly.

**Verification record.** Author-recorded arithmetic and proof checks only.
This entry point checks the specified finite inputs and construction identities.
The infinite arguments for L9974--L9982 are on their proof pages. No successful
finite check supplies the open all-word coefficient-height or image-span theorem,
independent verification tier, or conclusion of L528. No external theorem is
introduced by the evidence code.
