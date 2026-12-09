---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bilinear_gcd_strip
desc: |
  The bilinear plus-minus gcd identity probe: exact identity checks
  over exhaustive (c, e) boxes at five cells plus the twin, the
  planted corrupted-H control, and the |D| <= 10000 determinant-strip
  corollary regenerated from the committed corner scan.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bilinear_gcd_strip

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bilinear_gcd_strip/formulation|formulation]]: Formulation fixed before probing: the bilinear plus-minus gcd
identity with the gcd(A,K) = 1 qualifier and control protocol.

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bilinear_gcd_strip/probe.py|probe.py]]: ...

***

One probe run against a formulation fixed before probing, per the
experiment discipline: the bilinear identity checks, the planted
corrupted-H control, and the determinant-strip corollary. In
`assets/bilinear_gcd_census.json`, the `scan_sha256` field repeats the
digest of the computed corner G_d sequence from the succinct-identity
scan output; it pins no file. The committed log is provenance only —
re-run the probe.

`probe.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
