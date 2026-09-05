---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/verify
desc: |
  The four verify legs adopted from the sealed
  independent pass: dyadic summation, Chernoff census constants, the
  structurally disjoint reverse-lift reproduction, and the 3n-1 twin
  control. Each directory holds check.py plus a convenience output and
  an executed failing input.
tags: []
sources: []
created: 2026-07-30T05:49:23Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/verify

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/verify/b1_bound_summation/_index|b1_bound_summation/]]: Exact dyadic summation of the window
bound GT(6): every pre-threshold block paid explicitly, partial
segment plus exact closed tail reconstructing the full tail, integer
majorant ceiling. Failing inputs on the delta2 constant and the
threshold are executed in negative_control.txt.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/verify/b2_chernoff/_index|b2_chernoff/]]: The exceptional-census constants: the
binomial-tail Chernoff certificate and exponent bookkeeping giving
g(k) <= 3 k^(199/200) for k >= 2^29, exact arithmetic at every swept
depth. The failing input removes the certified 1/20 upper-tail
displacement.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/verify/d1_reverse_lift/_index|d1_reverse_lift/]]: The structurally disjoint reproduction:
reverse parity-word lifts (never forward affine carriers) reproduce
the word/residue census counts and the floor-translation cover, with
an independently verified ceiling-mutation witness. The failing input
breaks the parity split of the two lifts.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/garcia_tal_floor_import/evidence/verify/r5_twin/_index|r5_twin/]]: The 3n-1 twin control: the same census machinery
on the minus side shows the arithmetic sparsity theorem is sign-twin
safe — the import's sign is spent downstream in the cell semantics,
not in the window bound. The failing input is rejected by argument
validation.

***

***

The four legs were authored inside the sealed independent pass and are
adopted whole; `evidence/main.py` one level up runs them with their pinned
arguments and requires each verdict line.
