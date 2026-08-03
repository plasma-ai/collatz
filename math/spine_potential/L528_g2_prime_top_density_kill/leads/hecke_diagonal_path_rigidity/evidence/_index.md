---
name: spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence
desc: |
  Exact finite first probe of word entropy, bounded-depth returns, drift, and
  the moving-lattice interpretation, with a firing mutation for every leg;
  plus the receiver-dichotomy, left/right-separation, and thick-phase
  drivers certifying the four-convention kill, and the module-consistency
  check tying the right bullet's lattice to the `Z[1/2]` declaration.
tags: []
sources: []
created: 2026-07-31T07:15:00Z
updated: 2026-08-01T02:48:22Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/left_right_separation.py|left_right_separation.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/main.py|main.py]]: Deterministic stdlib exact-arithmetic driver.  It
fixes the seed family and kill conditions in its header, checks the shortcut
affine identity at every prefix, writes exact JSON plus a human report to an
output directory, and runs five mutation controls in system temporary
directories.

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/module_consistency.py|module_consistency.py]]: Residue-level proof that the "`3 ∉ S`, right" bullet's congruence lattice is `g_k·Z[1/2]²` (four seeds, depths to 8, covolume `3^{a_k}` by count); the constant-`Z[1/6]`-module mutation must exit nonzero.

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/probe_output/_index|probe_output/]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/receiver_dichotomy_probe.py|receiver_dichotomy_probe.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/thick_phase_length.py|thick_phase_length.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/verify/_index|verify/]]: Wave-7 extension plus preserved Wave 5 disjoint verifier and candidate DICHOTOMY verdict.

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/wave7_repair_guard.py|wave7_repair_guard.py]]: Exact repaired-face module guard; reads both statement surfaces, proves the `R_6` constancy/`R_2` nonunit witness, and catches `--pretend-r6-is-contentful`.

***

Run from the repository root:

```sh
python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/main.py
```

The default output directory is beside the driver.  A verifier can instead
pass its own output directory as the first positional argument.  A successful
run prints `FAILURES 0`.  The finite scalar legs print `PASS` on the named
proxy family; the structural lattice leg prints
`KILL LATTICE_QUOTIENT_COLLAPSE`.  That is an obstruction-confirming successful
run, not evidence for G1 or for any divergent orbit.

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/receiver_dichotomy_probe.py|receiver_dichotomy_probe.py]]: Exact stdlib
check of every checkable claim in
[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/receiver_dichotomy|receiver_dichotomy]]:
GL2(Z[1/6]) membership and coset collapse at S = {inf,2,3}, the unipotent
factorization and erasure for every S containing 2, the exact
m^L = 3^{-a_k/2} law, the moving-lattice congruence form, exact sup-norm
lambda_1 by Lagrange-Gauss reduction with a certified completeness bound,
Theorem C's integrality bound, the exact shadow-increment identity, and the
Gronwall bound on the five required seeds. Prints named checks and
CHECKS/FAILURES; success ends
`RESULT KILL_RECORDED_RECEIVER_ALL_FOUR_CONVENTIONS` (21260 checks). Four
mutation controls must fail loudly (`PLUS_ONE_TO_MINUS_ONE`,
`DROP_3_BREAKS_COLLAPSE`, `MR_GE_HALF_FALSE`,
`NON_2_INTEGER_UNIPOTENT_REJECTED`).

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/left_right_separation.py|left_right_separation.py]]: exhibits, for each
required seed, two times with equal a_k whose left cosets agree (Theorem A's
erasure, with an exact decision procedure for upper-triangular membership in
PGL2(Z[1/2])) while the right/lattice cosets differ, and verifies the
shadow-increment identity exactly (6881 checks; success ends
`RESULT LEFT_RIGHT_SEPARATION_PASS`).

[[spine_potential/L528_g2_prime_top_density_kill/leads/hecke_diagonal_path_rigidity/evidence/thick_phase_length.py|thick_phase_length.py]]: finite demonstration of the last
time with m^R >= 1/2 — exact sup-norm lambda_1, squared rational
comparisons — on seven terminating seeds. Its seven checks certify only
that each displayed thick time precedes termination; they do not test a
uniform asymptotic bound and say nothing about a divergent orbit. Success
ends `RESULT THICK_PHASE_DEMONSTRATION_ONLY`.

Run each from the repository root with `python3 <path>`; all are
stdlib-only and exact (integers and `fractions.Fraction`; floats only in
display strings).
