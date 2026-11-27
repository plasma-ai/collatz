---
name: theory/g0_cycles/L2625_height_budget_ordered_exclusion
desc: Open sufficient exclusion by ordered transported cylinders at a depth determined by the homogeneous record-height bound.
tags: []
sources: []
id: L2625
statement: |
  For every primitive positive exponent word with K>=2 distinct
  positive rational literal unit-cycle values y_i>1 and
  rho=3^K/2^E<1, put H=K/[3(1-rho)] and B=ceil(log2 H)+2.
  There is a homogeneous record phase such that, after rotation to it,
  the L2623 transported cylinders with f=h=B-1 at every phase
  admit no ordered integer assignment.
status: open
depends_on: [L2623]
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T09:45:22Z
---

# theory/g0_cycles/L2625_height_budget_ordered_exclusion

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open; no verification tier is claimed.

The assertion would exclude every nontrivial positive integer cycle:
such a cycle gives a feasible assignment at every record phase by L2623.
Its stated rational domain may be stronger than needed. Neither equivalence
to the target nor strictly weaker keystone status is established.

The depth is determined by $H$, not by assuming a noninteger denominator.
The fixed-depth shadows of L2624 do not refute it. Eleven retained hard
words and 75 additional bridge words fail even the balanced-depth test;
these finite tests do not establish the universal statement.

[[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 separates two remaining cases]]
at the chosen record rotation. If every row is size-forced, feasibility
is exactly integrality of the rational cycle. Otherwise feasibility supplies
a literal ordinary prefix with gain above $4H^{\log_2 3}$.
[[theory/g0_cycles/L10315_shifted_gain_record_bounds/_index|L10315 gives the exact shifted-window criterion]]
and a later literal prefix with gain above $6H^{2\log_2 3-1}$.
No uniform exclusion of either case is proved. Rejecting only words already assumed
noninteger would leave the integer case untreated.

[[theory/g0_cycles/L2629_literal_path_gluing/_index|L2629 constructs full-height ordered shadows under explicit hypotheses]].
Its two multiplier-five examples have a unique record phase, but do not
refute this multiplier-three assertion. A multiplier-three construction
must satisfy the same height, collision and capacity conditions and must
address every record rotation in this statement's quantifier.

**Dependency roles.** [[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623 defines the exact ordered feasibility test and proves its necessity for an integer cycle]].

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/_index|ordered-capacity sketch]]
states the full route, controls and exact remaining gap. Its
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/_index|evidence entry point]]
reconstructs the finite instances with exact arithmetic.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/evidence/main.py
```

This checks the retained tests, not the open assertion.

## Roadmap

Prove this strictness assertion, or construct an exact counterword preserving a single integer assignment, all joint windows and the actual rank order. If the rational domain is too broad, a repair must state the additional necessary ordinary-source hypothesis.
