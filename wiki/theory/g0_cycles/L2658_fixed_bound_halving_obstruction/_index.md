---
name: theory/g0_cycles/L2658_fixed_bound_halving_obstruction
desc: "Every fixed local halving-correction bound fails on some finite positive ordinary integer orbit segment."
tags: []
sources: []
id: L2658
statement: |
  For every pair of integers C>=0 and N>=1 there are L>=1, positive
  integer lifts Z_0,...,Z_L with Z_0>N, and a schedule v_0,...,v_(L-1)
  in {1,2}, such that nu_2(Z_i)<=2 and
  2^v_i*Z_(i+1)=3Z_i+2^nu_2(Z_i). Their odd parts form one actual
  positive ordinary Collatz orbit segment. There is no integer sequence
  delta_0,...,delta_L with |delta_i|<=C for which
  Y_i=(Z_i+delta_i)/2 are positive integers of valuation at most two
  satisfying all the same-schedule ordinary cofactor rows. The source
  segment is not required to be periodic or globally canonical.
status: proved
tier: 0
lean: Collatz.L2658.claim
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/g0_cycles/L2658_fixed_bound_halving_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2658_fixed_bound_halving_obstruction/_proof|_proof]]: Ordered exact cofactor returns, literal coordinated corrections, and a finite graph reduction to ordinary orbit witnesses.

***

**Standing.** Author-recorded mathematics by Plasma AI, tier 0. No
independent review is claimed. The complete argument is in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L2658.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its proof shadows the period-two control (11/7, 10/7) of
the ordinary cofactor map with schedule (2, 2) in place of the
period-23 control of the written proof. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded. The [[research/g0_cycles/trace_integrality/cofactor_descent/_index|cofactor descent argument]]
states the implication toward ordinary cycle exclusion and its remaining gaps.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/cofactor_descent/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/cofactor_descent/evidence/_index|evidence contract]] separates finite checks
from the written infinite reductions. No ordinary cycle exclusion is
inferred from a finite sample or from a changed-forcing control.

## Roadmap

The stated result is complete at author standing. The ordinary periodic
supplier and the far/all-gcd cases remain open in the linked research.
