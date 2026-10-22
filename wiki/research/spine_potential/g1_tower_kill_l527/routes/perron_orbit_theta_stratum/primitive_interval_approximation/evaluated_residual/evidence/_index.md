---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence
title: Evaluated comparison evidence
desc: |
  Exact finite controls for discrepancy valuation, a generated
  colliding row, the necessary separation hypothesis, rational
  continuation models and literal parity-seed separation.
tags: []
sources: []
created: 2026-10-20T20:19:31Z
updated: 2026-10-20T20:19:31Z
---

# Evaluated comparison evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for
[[theory/g1_tower/L757_first_discrepancy_collision/_index|L757]],
[[theory/g1_tower/L758_small_model_literal_exit/_index|L758]],
[[theory/g1_tower/L759_denominator_exit_certificate/_index|L759]]
and
[[theory/g1_tower/L760_shifted_wrong_sign_control/_index|L760]].
The universal conclusions are proved in their proof pages.
These computations check specific identities and boundaries,
and supply the exact finite large-depth input to L760.

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/evidence/main.py
```

The default and `--quick` executions have the same fixed domain.
The computation uses exact integer and rational arithmetic and
reads no witness files or cached output. All mathematical check
code and finite inputs are in `main.py`. It uses `Checker` and
`evidence_parser` from the repository's `tools` package, including
that package's normal initialization, and `python-flint` for exact
polynomial resultants and large integers. Their dependencies are
provided by the repository environment specified in `uv.lock`;
the other direct imports are from the Python standard library.
It writes nothing.
The large-depth leg takes several seconds.

## What the checks can decide

The collision case constructs one order-32 row of degree at
most 20 for a specified binary prefix at d=64. Its first
three bits are 0,1,0; the remaining 28 bits are the low bits
of the integer `0x9E3779B97F4A7C15`. Exact linear equations
require its quotient at q to equal 1/(1-q-q^2). The checker
recomputes formal contact and actual equality without relying
on the nullspace routine's declaration of success. It checks
the transferred valuation and a height lower bound exceeding
D^8, the longer-window height allowance in this finite case.
This is one explicit collision and its price, not a census
or a uniform lower bound derived from sampling.

A geometric model with a delayed binary change tests the
common valuation floor: its first discrepancy has valuation
at least a, yet the separated-floor version of L757 applies.
A nonzero Dz-x pulse tests the strict boundary where separation
fails. The checker requires the false unseparated height
prediction to fail, not merely the pulse to evaluate to zero.

The fixed continuation models are (1+z)/(1-2z^2), the
Fibonacci function, the proper degree-five function

```text
(1-9z+16z^2-10z^3+30z^4)/
(1-10z+24z^2-16z^3+16z^4-16z^5).
```

and its tail transform `(G-1)/z`. Their tested first binary
failures are respectively absent, 3, 10 and 9.
The degree-five model is the supplied proper wrong-sign control.
The new tail transform supplies L760. Its actual d=1990028
sign, preceding-run congruence and nonintegrality are checked
with exact homogeneous evaluations. No old sign or recurrence
census is renewed.

The denominator leg reconstructs the unique proper
degree-(15,16) row for the same 32-term prefix. It checks
its primitive normalization and order of contact, the
primality of Q(0)=34473617, its exact resultant, and the
polynomial gcd modulo that prime. The gcd is the monomial z.
The proof of L759 then removes the entire odd resultant
factor from the evaluated cancellation bound. Direct
homogeneous evaluation at d=64 independently checks the
absence of a common factor outside 2 and 3 and the stated
denominator lower bound.

Finally two finite parity prefixes with a first change in
one-run depth test exact seed separation at that parity
position. The infinite conclusion uses the proof that every
later term has strictly larger 2-adic valuation.

Each leg can fail: formal contact, evaluated equality, the
valuation or height boundary, a model's first failure index,
or the first-position seed valuation is compared with its
specified mathematical target. Finite success supplies no
classification of all collapsed pairs and no independent tier.
