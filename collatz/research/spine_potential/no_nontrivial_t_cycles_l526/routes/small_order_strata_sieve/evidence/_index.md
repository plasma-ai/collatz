---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence
desc: |
  Evidence for the small-order strata sieve: the succinct-identity
  scan (script, proof rationale in the docstring, d <= 20000 corner
  output) and the known-prime anchor computation.
tags: []
sources: []
created: 2026-07-31T06:34:56Z
updated: 2026-09-17T02:51:59Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger/_index|bcz_gcd_mass_ledger/]]: The extended corner scan and radical-mass ledger: probe.py finds
G_d = 1 for all d <= 100000 (reproducing the digest of the computed
G_d sequence through d = 20000); aggregate_audit.py independently
confirms via one gcd against the exact 2,084,082-bit product of all
H_d, with a planted-conductor control. Exit 0 = green.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bilinear_gcd_strip/_index|bilinear_gcd_strip/]]: The bilinear plus-minus gcd identity probe: exact identity checks
over exhaustive (c, e) boxes at five cells plus the twin, the
planted corrupted-H control, and the |D| <= 10000 determinant-strip
corollary regenerated from the committed corner scan.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/mann_cj_dz_trichotomy_transport/_index|mann_cj_dz_trichotomy_transport/]]: The trichotomy-skeleton probe: exhausts all 106,854 residual
supports at d in {6,18,28}, checks every exact rational relation
space equals the span of contained signed prime polygons, and
certifies the rank over Q (Hadamard 216 < 1000003). Exit 0 = green.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/resultant_trichotomy_check/_index|resultant_trichotomy_check/]]: Exact resultant confirmation that the per-stratum trichotomy's third
branch is forced. probe.py computes Sylvester resultants of Phi_d
against relation polynomials at d in {6, 18, 28}, verifies the
prime-divisibility iff common-factor-over-F_p law for every p <= 97
on nondegenerate controls, and exhibits the cyclotomic-degenerate
branch (Phi_d | R != 0, resultant zero, no certificate) on the
recorded witness. Exit 0 from this location; a fresh run ends PROBE_OK.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/succinct_identity/_index|succinct_identity/]]: The succinct-identity scan: succinct_gcd_identity.py proves and
checks gcd(Delta, cleared(g^d-1)) = gcd(Delta, 2^d-1, 3^d-1) at six
toy cells (d <= 30) then scans the actual corner, finding G_d = 1
for all d <= 20000; known_prime_anchor.py computes
ord_17218217(g) = 17218216 = p - 1, the inhabited large-order
anchor.

***

Re-run the scripts to reproduce; committed outputs carry no
evidentiary weight (verify by re-running).
