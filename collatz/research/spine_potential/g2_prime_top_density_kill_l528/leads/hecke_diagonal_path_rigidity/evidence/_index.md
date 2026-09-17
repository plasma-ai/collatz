---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence
desc: |
  Exact finite first probe of word entropy, bounded-depth returns, drift, and
  the moving-lattice interpretation, with a firing mutation for every leg;
  plus the receiver-dichotomy, left/right-separation, and thick-phase
  drivers certifying the four-convention kill, and the module-consistency
  check tying the right bullet's lattice to the `Z[1/2]` declaration.
tags: []
sources: []
created: 2026-07-31T07:15:00Z
updated: 2026-09-17T09:33:17Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/left_right_separation.py|left_right_separation.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/module_consistency.py|module_consistency.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/receiver_dichotomy_probe.py|receiver_dichotomy_probe.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/thick_phase_length.py|thick_phase_length.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/verify/_index|verify/]]: The extension from the cycle reported at 61bdc604 plus the preserved
disjoint verifier and candidate DICHOTOMY verdict from the cycle at pin
078a0492.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/wave7_repair_guard.py|wave7_repair_guard.py]]: ...

***

Run from the repository root:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/main.py
```

The default output directory is beside the driver.  A verifier can instead
pass its own output directory as the first positional argument.  A successful
run prints `FAILURES 0`.  The finite scalar legs print `PASS` on the named
proxy family; the structural lattice leg prints
`KILL LATTICE_QUOTIENT_COLLAPSE`.  That is an obstruction-confirming successful
run, not evidence for G1 or for any divergent orbit.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/receiver_dichotomy_probe.py|receiver_dichotomy_probe.py]]: Exact stdlib
check of every checkable claim in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/receiver_dichotomy|receiver_dichotomy]]:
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

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/left_right_separation.py|left_right_separation.py]]: exhibits, for each
required seed, two times with equal a_k whose left cosets agree (Theorem A's
erasure, with an exact decision procedure for upper-triangular membership in
PGL2(Z[1/2])) while the right/lattice cosets differ, and verifies the
shadow-increment identity exactly (6881 checks; success ends
`RESULT LEFT_RIGHT_SEPARATION_PASS`).

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/hecke_diagonal_path_rigidity/evidence/thick_phase_length.py|thick_phase_length.py]]: finite demonstration of the last
time with m^R >= 1/2 — exact sup-norm lambda_1, squared rational
comparisons — on seven terminating seeds. Its seven checks certify only
that each displayed thick time precedes termination; they do not test a
uniform asymptotic bound and say nothing about a divergent orbit. Success
ends `RESULT THICK_PHASE_DEMONSTRATION_ONLY`.

Run each from the repository root with `python3 <path>`; all are
stdlib-only and exact (integers and `fractions.Fraction`; floats only in
display strings).
