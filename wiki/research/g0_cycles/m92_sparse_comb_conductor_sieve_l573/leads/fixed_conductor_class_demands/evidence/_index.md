---
name: research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/evidence
desc: |
  Four runnable legs: the x-free identity scan (all 32766 words
  A <= 14, 51 closing orbits both signs, 0 divisor violations), the
  instrument + 2^28-word saturation family driver (24/24 checks; all
  17218217 residues attained, 12 zero-hits), its independent-formula
  verifier (14/14, normalized-q derivation, no imports from the
  driver), and the conductor sieve (p = 17218217 the only prime
  divisor of Delta below the limit; v_p = 1).
tags: []
sources: []
created: 2026-07-30T10:05:00Z
updated: 2026-12-09T06:58:27Z
---

# research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/evidence

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/_index|..]]

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/evidence/class_instrument_and_family.py|class_instrument_and_family.py]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/evidence/conductor_factors.py|conductor_factors.py]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/evidence/independent_verify.py|independent_verify.py]]: ...

[[research/g0_cycles/m92_sparse_comb_conductor_sieve_l573/leads/fixed_conductor_class_demands/evidence/xfree_identity_check.py|xfree_identity_check.py]]: ...

***

Run order: `xfree_identity_check.py` (no arguments);
`class_instrument_and_family.py --output-dir <scratch>`;
`independent_verify.py --instrument-output <scratch> --output-dir
<scratch2>`; `conductor_factors.py 20000000`. All stdlib-only, exact
integers; printed verdict lines decide, never exit codes alone.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
