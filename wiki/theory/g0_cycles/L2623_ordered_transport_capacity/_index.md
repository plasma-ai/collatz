---
name: theory/g0_cycles/L2623_ordered_transport_capacity
desc: Transported CRT cylinders have an exact greedy ordered-feasibility test, and overlapping cylinders give divisible row defects with explicit size bounds.
tags: []
sources: []
id: L2623
statement: |
  For a primitive positive exponent word with K>=2 distinct
  literal rational unit-cycle values y_i>1 and rho=3^K/2^E<1,
  choose a homogeneous record phase and use H=K/[3(1-rho)].
  With the transported intervals and two-sided CRT classes defined
  in the proof, the rank-greedy representatives are coordinatewise
  least among all ordered assignments. Such an assignment exists
  if and only if each greedy value is below its upper endpoint.
  Failure therefore excludes an ordinary integer realization.
  For common positive depths f,h, every selected row defect is
  divisible by its source cylinder modulus and obeys the proof's
  strict transported size bound. For an integer B>=2, intersecting
  at a phase all windows f,h>=1, f+h<=B is exactly the cylinder f=h=B-1.
status: proved
tier: 0
lean: Collatz.L2623.claim
depends_on: []
created: 2026-10-28T04:46:39Z
updated: 2026-11-23T20:33:20Z
---

# theory/g0_cycles/L2623_ordered_transport_capacity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2623_ordered_transport_capacity/_proof|_proof]]: Greedy rank-ordered representatives exactly decide transported cylinder feasibility and give a sound nonlinear exclusion functional.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L2623.claim`, exists in the Lean corpus and passes the
axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent review is
claimed, so the tier stays as recorded.

The [proof](_proof.md) gives the conventions, argument and scope.

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|ordered-capacity sketch]]
states the full route, controls and exact remaining gap. Its
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/_index|evidence entry point]]
reconstructs the finite instances with exact arithmetic.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/main.py
```

Read the proof as well: the finite checks do not replace its universal deductions.

## Roadmap

The construction, necessity, exact feasibility test and overlap lemma are proved. The uniform strict sign is the open supplier L2625; success of the test does not imply literal shared-row closure.
