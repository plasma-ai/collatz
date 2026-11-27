---
name: theory/g0_cycles/L2629_literal_path_gluing
desc: Literal forward and inverse paths admit ordered residue gluing under explicit first-collision and capacity conditions, with two full-height multiplier-five witnesses.
tags: []
sources: []
id: L2629
statement: |
  Let m be 3 or 5 and join a literal positive odd m*x+1 forward path
  of N rows from n to a literal inverse path of L rows from n, with
  K=N+L and contracting full coefficient rho. Use the path functions,
  first-collision hypotheses, transported intervals, joint classes,
  and one-seam integer targets defined in the proof. Suppose the
  rational closing cycle has values greater than one and phase zero
  is a homogeneous record. Put H=K/[m(1-rho)], B=ceil(log2 H)+2,
  t=B-1 and require N,L>=t. If both anchor source coordinates lie in
  [1,H) and either the proof's nearest-residue radius inequalities or
  its common-interval block inequalities hold, there is a full-depth
  ordered integer assignment fixing all but the 2t-1 seam vertices;
  every nonliteral row lies between N-t and N+t-1. A nonzero closing
  displacement of magnitude below one guarantees a noninteger
  rational source. Both prescribed multiplier-five constructions in
  the proof have K=1239,E=2877,B=14, unique record phase zero and
  feasible nearest assignments with respectively 24 and 25 nonliteral
  rows. No multiplier-three existence assertion is included.
status: proved
tier: 0
depends_on: [L2623]
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:24:56Z
---

# theory/g0_cycles/L2629_literal_path_gluing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2629_literal_path_gluing/_proof|_proof]]: First-collision rank order, explicit residue rounding, inverse exponent completion and finite carry stability preserve literal anchors around one free seam.

***

**Standing.** Author-recorded conditional proof and exact finite witnesses,
tier 0. No independent review or formal verification is claimed. The
[proof](_proof.md) includes inverse exponent completion and fixed-coefficient
stability lemmas used to construct the witnesses.

**Dependency role.** [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623 supplies the joint-cylinder formulation]];
its same elementary formulas with 3 replaced by 5 are used for the controls.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/gluing|construction tests]]
give the exact failed implications and the missing multiplier-three input.
These are noninteger rational sources with feasible necessary constraints;
their nonzero row defects show that the selected integers are not cycles.

## How to verify

Read the conditional proof. From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/main.py
```

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/record_zones/evidence/_index|evidence]]
reconstructs both words and assignments from literal path recipes, then
checks them by separate arithmetic without the cylinder implementation.
This is a second author computation, not independent verification.

## Roadmap

The conditional construction and the two multiplier-five witnesses are proved.
A multiplier-three supplier for its height, rank and capacity hypotheses
remains open. An unrestricted converse from an ordinary large excursion to
failure of L2625 is not established.
