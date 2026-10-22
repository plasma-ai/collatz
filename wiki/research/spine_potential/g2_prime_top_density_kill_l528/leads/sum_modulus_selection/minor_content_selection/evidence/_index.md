---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evidence
desc: |
  Exact tests of a modular prefix with no rational lift and a short
  two-boundary closed space at actual signed low-collision jumps.
  Checks boundary completion, the whole integral projection operator,
  literal qualifications and corruption controls.
tags: []
sources: []
created: 2026-10-21T02:58:17Z
updated: 2026-10-21T02:58:17Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evidence/main.py|main.py]]: ...

***

This entry point checks the finite assertions in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/prefix_lifting_and_shift_completion|the
prefix-lifting and shift-completion argument]]. It uses exact integer
and prime-field arithmetic, one python-flint thread, and no floating
rank or height decisions. Its checks are author evidence only.

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/evidence/main.py
```

The full run takes about five seconds. It remains active under python -O.
The optional --quick run checks the small boundary controls and the
r=570 input, and explicitly omits the r=12287 qualification and
projection. It is not a full replay.

## Exact public inputs and implementation dependencies

No new sign word is generated for either qualifying test. Both consume
the following retained literal inputs:

- `primitive_order_basis/evidence/assets/qualifying_pg.json.gz`, beside
  the parent sum-modulus lead, supplies all1711 signs and the exact
  integer polynomial pairs at order1711.
- The file
  `wiki/theory/g2_divergence/L803_actual_jump_height_separation/evidence/assets/window.json`
  supplies all36862 signs, the literal channels, the first-failure
  location and the original finite qualification certificates.

The runtime closure is explicit. The first input uses the unchanged
`primitive_order_basis/evidence/util/primitive.py` functions for direct
recurrence ranks, window ranks, a complete signed scan and polynomial
basis identity checking. The large input uses L803's unchanged
`literal_checks` and `first_failure` functions, with the elementary
polynomial, rank, qualification and signed-scan functions in
`L799_minor_content_height_separation/evidence/util/arithmetic.py`.
The entry point also uses the shared Checker/evidence_parser and the
pinned python-flint package. It does not run L803's primitive quotient
reconstruction or consume the retained large coefficient as a new
all-witness certificate.

## Coverage

The r=570 test separately checks recurrence existence and minimality
at lengths1139 and1140 over5, giving orders569 and571; the original
window and its all-ones augmentation have ranks570 and571 over5.
The complete scan checks731867 maximal runs of both signs and the
strict integer bound14035<25*570. The exact comparison
243^250>2^1981 justifies the logarithmic enclosure. The retained
integer polynomial pairs satisfy their complete convolution equations,
primitive contents, degree conditions and nonzero module determinant.

Only after those qualifications does the new comparison test the
570-by569 order569 recurrence system on1139 differences. Over5
its coefficient and augmented ranks are569,569. Over23 they are
569,570. The augmented matrix is square, so this is a certificate
of rational inconsistency, not an inference from an arbitrary modular
rank drop.

The r=12287 test replays L803's complete literal qualifications,
including the earlier independent rank certificates, its long exact
prefix and first unit failure, the new actual jump and triangular
same-prime rank certificate, and the complete signed scan of
339700160 maximal runs. It then checks every coefficient of the
integer triangular inverse identity, whose inverse has1-norm384.
This supplies the entire projection family at height3074 and the
sum-zero family at height6148 by the argument's exact operator
identity. All coefficients and every original kernel equation of
the three explicitly used projection columns are also checked.
The two differences at columns4 and24574 have boundary values
(0,4) and(2,2), with determinant-8. The kernel sum image is2Z:
parity forces even sums, and the checked projection has sum2.

Fifteen deterministic small full-rank sign windows, three at each
r from4 through8, compare the boundary circuits with exact dense
nullspaces. Separate periodic controls exercise boundary ranks0 and1;
these are implementation controls, not qualifying counterexamples.
The checks verify boundary-kernel dimensions, independence, every
shifted kernel equation, a successful completion and the precise
12rH^3 bound. Changing the triangular inverse or a projection
coefficient is detected by its actual integer identity.

## Limits

The general completion, minimal-shift-growth, exact-prefix and
evaluation-image-content arguments are proved in prose. The finite
checks do not replace those proofs. They give no unbounded source
selection, no new all-witness height lower bound and no independent
verification. In particular the two-boundary control already has a
short full kernel: it refutes extraction from closure alone, not an
inverse implication that also consumes genuine height failure.
