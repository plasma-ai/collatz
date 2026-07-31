---
name: spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/evidence
desc: |
  Exact stdlib-only support for the doubled-pair candidate: main.py
  covers the W_D spine (five-way seed collapse at 1536 bits,
  positionwise H1 inventory, exact deficit and DIV* data, formal Pade
  and denominator/valuation checks, the integer height certificate,
  and four rebuilt mutation controls); widened.py covers the
  W_{D,g}/P1/K legs (general-gap seed identity, P1's exact remainder
  valuations, the multiplicity threshold).
tags: []
sources: []
created: 2026-07-31T21:55:48Z
updated: 2026-07-31T21:55:48Z
---

# spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/evidence

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/_index|..]]

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/evidence/main.py|main.py]]: ...

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/evidence/widened.py|widened.py]]: ...

***

Both drivers are deterministic, stdlib-only, take their JSON report
destination as an argument (default `output/report.json` beside themselves),
and exit nonzero if any check fails.  The acceptance runs use Python
arbitrary-precision integers and no floating point.

`main.py` (16 checks) verifies:

1. canonical carry residue = direct L601 per-one series = telescoped per-zero
   series = original two-value collapse = one-value Mahler collapse, at 1536
   bits for `D in {1,2,3,5,8,13}`;
2. the exact eventual pd inventory positionwise and
   `Q=4D2^m-4` on a parameter grid;
3. the exact `delta_hat` and `delta` trends, the `19/12` certificate, and
   density-one DIV* margins, plus the fixed-theta quotient obstruction;
4. `BH-A=32x^9+O(x^10)`, the functional equation, the exact cleared
   denominator exponent, and the predicted 2-adic remainder valuations;
5. `3^11<2^18` in integer arithmetic;
6. rebuilt mutations for deletion of the `+1`, the wrong pair coefficient,
   the wrong modulus, and an off-schedule pair shift, each naming the predicate
   it makes fail.

`widened.py` (13 checks) verifies the `W_{D,g}` package: the general-gap seed
identity against direct summation, THEOREM W's collapse and membership
formulas on a `(D,g)` grid, LEMMA P1's remainder support and exact
valuations `3g+5D2^n` at every `t >= 1`, the `4>3` certificate, PROPOSITION
K's `3^k>2^{k+1}` threshold, and rebuilt mutation controls naming their
failing predicates.

The finite checks do not prove the quantified irrationality statements; the
derivation supplies those proofs.  Run from the door directory:

    python leads/doubling_ladder_mahler_class/evidence/main.py \
           leads/doubling_ladder_mahler_class/evidence/output/report.json
    python leads/doubling_ladder_mahler_class/evidence/widened.py \
           leads/doubling_ladder_mahler_class/evidence/output/widened_report.json
