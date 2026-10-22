---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evaluated_denominator_selection/evidence
title: Exact evidence for evaluated denominator selection
desc: |
  A qualified literal G2 window checks the same-row divisor, corrected
  higher jets, a paid higher-contact counterexample to raw jets, root
  corrections and the complete primitive tangent carrier.
tags: []
sources: []
created: 2026-10-21T20:34:53Z
updated: 2026-10-21T20:34:53Z
---

# Exact evidence for evaluated denominator selection

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evaluated_denominator_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evaluated_denominator_selection/evidence/main.py|main.py]]: ...

***

This entry point supports the [finite account](../finite_test.md)
and the [elementary derivation](../algebra.md). These are author
checks by Plasma AI, with no independent verification tier.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evaluated_denominator_selection/evidence/main.py
```

The expected runtime is about a minute. `--quick` uses the same
finite domain and coverage. The checker writes no output files,
uses no network, and does not depend on private input or cached
success. Every mathematical assertion remains active under `-O`.

## Exact inputs and arithmetic

The sole data input is the already-public literal sign and polynomial
witness
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/c_local_removal/evidence/assets/removal.json.gz`.
Its seven sign words, r=891, prime 5, jump 1781, both order-basis
rows and determinant scalar are consumed explicitly. The checker
reconstructs the signs and periodic rational model and verifies
the row equations, rather than treating stored verdicts as evidence.

The shared qualification helper is
`wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/evidence/util/primitive.py`.
It is imported from that original public location. It supplies the
signed maximal-run scan, difference-complexity profile, independent
recurrence consistency ranks and full/untrapped window ranks.
The remaining dependencies are Python's standard library,
`python-flint` with one thread, and `tools.Checker` and
`tools.evidence_parser`. No copied private entry point is executed.

All calculations use integers, exact rational arithmetic or arithmetic
in F_5. A small rational evaluation checks the homogenization against
an independent `Fraction` calculation at exact and padded degrees.
A deliberately corrupted original row must be rejected.

## Coverage and failure conditions

The entry point checks all original coefficient equations through
contact 2674, actual whole-row degrees and each asserted denominator
height. It replays the actual jump, both same-prime ranks, and all
1786943 maximal signed runs needed for the low-score bound. Two
explicit short original rows witness evaluated rank two of the
complete bounded family; the family itself is not enumerated.

The remaining checks cover the three literal multiplicities 1,2,3;
the unequal-degree normalization; the naive second-derivative excess
factor 27 at contact 2674 and at the paid higher contact 3118;
both explicitly priced root repairs; and all tangent jets for the
primitive carrier, whose certificate is the exact reduced denominator.
Every candidate divisor is tested against the denominator reduced
directly from the rational polynomial value.

A changed input, failed qualification, wrong homogeneous degree,
nonintegral quotient, missed contact equation, excess coefficient
price, false valid-divisor claim, missing naive failure or incorrect
carrier gcd fails the check. It reports eleven grouped obligations;
their scope is the finite construction above, not an exhaustive
classification of contact pairs.

No finite outcome proves unbounded eligible occurrence, supplies
source-uniform integer heights, realizes a positive infinite orbit,
identifies real and 2-adic infinite sums, or resolves L528. The
algebraic proof and its explicit missing source hypotheses are retained
separately so those limits do not depend on a successful execution.
