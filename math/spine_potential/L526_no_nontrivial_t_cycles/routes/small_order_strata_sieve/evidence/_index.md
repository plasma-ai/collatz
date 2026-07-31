---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence
desc: |
  Evidence for the small-order strata sieve: the succinct-identity
  scan (script, proof rationale in the docstring, d <= 20000 corner
  output) and the known-prime anchor computation.
tags: []
sources: []
created: 2026-07-31T06:34:56Z
updated: 2026-07-31T06:39:55Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/small_order_strata_sieve/evidence/succinct_identity/_index|succinct_identity/]]: The succinct-identity scan: succinct_gcd_identity.py proves and
checks gcd(Delta, cleared(g^d-1)) = gcd(Delta, 2^d-1, 3^d-1) at six
toy cells (d <= 30) then scans the actual corner, finding G_d = 1
for all d <= 20000; known_prime_anchor.py computes
ord_17218217(g) = 17218216 = p - 1, the inhabited large-order
anchor.

***

Re-run the scripts to reproduce; committed outputs carry no
evidentiary weight (verify by re-running).
