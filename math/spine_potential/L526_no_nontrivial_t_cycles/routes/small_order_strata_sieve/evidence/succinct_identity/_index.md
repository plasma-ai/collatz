---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/succinct_identity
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
updated: 2026-07-31T06:34:56Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/succinct_identity

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/succinct_identity/known_prime_anchor.py|known_prime_anchor.py]]: Exact order computation at the known corner divisor p = 17218217:
ord_p(g) = p - 1 (p - 1 = 2^3 * 53 * 40609).

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/succinct_identity/succinct_gcd_identity.py|succinct_gcd_identity.py]]: The identity check (six toy cells, d <= 30, against direct
huge-integer gcds) and the O(d)-bit corner scan to the
command-line bound.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/succinct_identity/succinct_gcd_identity_output_20000.json|succinct_gcd_identity_output_20000.json]]: Recorded output of the d <= 20000 corner scan (11,925 nontrivial
H_d, max 328 bits, G_d = 1 throughout); re-run the script to
verify — committed outputs carry no evidentiary weight.

***

Re-run the scripts to reproduce; the recorded JSON is provenance
only (verify by re-running).
