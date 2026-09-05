---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/succinct_identity
desc: |
  The succinct-identity scan: succinct_gcd_identity.py proves and
  checks gcd(Delta, cleared(g^d-1)) = gcd(Delta, 2^d-1, 3^d-1) at six
  toy cells (d <= 30) then scans the actual corner, finding G_d = 1
  for all d <= 20000; known_prime_anchor.py computes
  ord_17218217(g) = 17218216 = p - 1, the inhabited large-order
  anchor.
tags: []
sources: []
created: 2026-07-31T06:34:56Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/succinct_identity

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/succinct_identity/known_prime_anchor.py|known_prime_anchor.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/succinct_identity/succinct_gcd_identity.py|succinct_gcd_identity.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/succinct_identity/succinct_gcd_identity_output_20000.json|succinct_gcd_identity_output_20000.json]]: ...

***

Re-run the scripts to reproduce; the recorded JSON is provenance
only (verify by re-running).
