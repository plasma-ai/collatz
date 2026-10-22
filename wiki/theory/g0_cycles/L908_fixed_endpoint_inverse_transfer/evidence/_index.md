---
name: theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/evidence
desc: |
  Exact bounded controls compare direct compact endpoint slices with
  independently enumerated literal inverse paths and original word
  weights. Mutation checks detect a missing completion factor.
tags: []
sources: []
created: 2026-10-21T10:13:59Z
updated: 2026-10-21T10:13:59Z
---

# theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/evidence

[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|..]]

[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/evidence/main.py`.
Default and `--quick` are identical, take seconds, and write no files.
Optimized Python runs the same checks; success does not depend on
`assert`.

The entry point calls `inverse_transfer_checks` from
`wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/util/compact_phase_checks.py`.
That declared helper and `tools.Checker` are its only dependencies
beyond the standard library. All finite checks use integers or
`Fraction`.

For all positive conductor cells through length eight with `K/A>1/2`,
every suffix weight and every endpoint in `[1,A]`, a direct literal
suffix enumeration is compared with a separate recursion over admissible
inverse exponents. The checks compare the exact tilted weights, the
original binomial bound, and the direct phase slice at radii `1,1/2,1/8`.
They retain even endpoints and singleton prefix fibers. Removing the
factor `(1-p)^(-v2(y))` changes a nonzero control.

Every enumerated inverse path is checked by forward integer iteration
and against the positive path length inequality. These finite controls
check the transfer mechanism. The universal density comparison and
conditional strict exponent are proved in the prose; no strict inverse
estimate or cycle exclusion is inferred from the tests.
