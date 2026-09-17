---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger
desc: |
  The extended corner scan and radical-mass ledger: probe.py finds
  G_d = 1 for all d <= 100000 (reproducing the digest of the computed
  G_d sequence through d = 20000); aggregate_audit.py independently
  confirms via one gcd against the exact 2,084,082-bit product of all
  H_d, with a planted-conductor control. Exit 0 = green.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-09-05T01:00:21Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger/aggregate_audit.py|aggregate_audit.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger/deepening|deepening]]: The independent aggregate audit: one gcd against the exact
2,084,082-bit product of all H_d, with a planted-conductor control.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger/formulation|formulation]]: The exact ledger formulation: G_d and H_d through D = 100000, both
mass sums, digest reproduction, and the stated qualifiers.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger/probe.py|probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger/progress.jsonl|progress.jsonl]]: ...

***

The extended scan and its independent aggregate audit, each beside its
prose note (formulation and deepening). Committed logs and the
progress file are provenance only — re-run the engines; exit 0 is
green.

The two digests in `assets/` are digests of computed integers.
`gcd_mass_bounds.json` carries `prefix_20000_digest_expected` and
`prefix_20000_digest_reproduced`, the digest of the computed `G_d`
sequence for d <= 20000 as the succinct-identity scan reports it and as
this scan recomputes it. `aggregate_mass_bounds.json` carries
`product_H_sha256_big_endian`, the digest of the computed
2,084,082-bit product of all nontrivial `H_d` in big-endian bytes.
