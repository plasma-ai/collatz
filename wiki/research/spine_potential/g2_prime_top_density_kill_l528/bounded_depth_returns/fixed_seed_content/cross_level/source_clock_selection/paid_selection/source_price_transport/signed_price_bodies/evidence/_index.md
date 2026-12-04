---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence
title: Exact signed-price-body evidence
desc: |
  Portable exact checks of all new rows, contents, full-return lattices, finite envelopes and full-pd conductor controls.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact signed-price-body evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root using `uv run --no-sync python`;
the same complete run is valid under `python -O`. There is no reduced
default run. The driver uses the shared Checker pass/fail protocol;
any failed mathematical check or exhausted finite cycle search exits
nonzero. All comparisons of mathematical quantities use exact integers
or Fraction, with python-flint for unimodular kernel/HNF checks.
No network access is needed. Expected runtime is minutes, with a
four-GiB ceiling sufficient for the declared finite computations.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/finite_witnesses|finite-witness page states the domains, complete rows and scope]].
The driver runs fifteen mathematical groups and reconstructs every
asset row. `util/common.py` holds literal prefix and exact finite LP
primitives; `util/interfaces.py` holds original/local normalization,
feasible generators, corrected envelopes, local boxes and tail checks;
`util/banks.py` holds least scalars, complete return lattices, CRT
families and paid transitions. `assets/rows.json` retains exact
witnesses, not success flags. Generated output goes only in ignored
`output/` and is not required to rerun any check.

The evidence supports
[[theory/g2_divergence/L10268_earliest_odd_root_image/_index|the earliest and complete-return images]],
[[theory/g2_divergence/L10269_changing_paid_tail_envelope/_index|the finite endpoint geometry]],
[[theory/g2_divergence/L10270_complete_local_signed_price/_index|the complete local normalization]], and
[[theory/g2_divergence/L10271_fullpd_conductor_price_barrier/_index|the conductor and price counterexample family]].
Their infinite or limiting statements are established by the linked
author proofs, not by extending a scan. This entry point awards no
independent verification tier and does not test L528 itself.

`assets/README.md` and `util/README.md` describe the files in those
folders.
