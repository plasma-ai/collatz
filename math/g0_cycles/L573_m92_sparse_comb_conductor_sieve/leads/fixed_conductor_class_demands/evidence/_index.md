---
name: g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/evidence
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
updated: 2026-07-30T09:48:33Z
---

# g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/evidence

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/_index|..]]

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/evidence/class_instrument_and_family.py|class_instrument_and_family.py]]: The instrument's exact interface (prefix pair, forced residue, class
invariance through k = 12) and the 2^28-word seam-shift family:
saturation of Z/p, the 12 zero-residue completions, and the five kill
tests, all exit-determining. Run with --output-dir into scratch.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/evidence/conductor_factors.py|conductor_factors.py]]: The two-modexp divisibility sieve over every prime below the given
limit (run at 2e7 in seconds, 2e8 in minutes): hit list [17218217],
valuations {17218217: 1}.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/evidence/independent_verify.py|independent_verify.py]]: Independent-formula verifier (normalized q = 2/3 derivation, no
imports from the driver): 14/14 checks against the driver's output.

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/evidence/out/_index|out/]]: Convenience record of the conductor sieve's most recent run (zero
evidentiary weight; re-run conductor_factors.py to regenerate).

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/leads/fixed_conductor_class_demands/evidence/xfree_identity_check.py|xfree_identity_check.py]]: The identity b_A - S = 2^A - 3^K on all words through A = 14 and the
exhaustive closing-orbit scan (both signs): every closing word
satisfies b_A == 0 (mod d) for every d | Delta — 0 violations.

***

Run order: `xfree_identity_check.py` (no arguments);
`class_instrument_and_family.py --output-dir <scratch>`;
`independent_verify.py --instrument-output <scratch> --output-dir
<scratch2>`; `conductor_factors.py 20000000`. All stdlib-only, exact
integers; printed verdict lines decide, never exit codes alone.
