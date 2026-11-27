---
name: research/models_computation/firing_dependencies/evidence
desc: Exact finite witnesses and independently enumerated constructions for firing prefixes, native complements, failed transfers, and binary packet refinement.
tags: []
sources: []
created: 2026-10-27T09:29:21Z
updated: 2026-10-27T09:29:21Z
---

# research/models_computation/firing_dependencies/evidence

[[research/models_computation/firing_dependencies/_index|..]]

[[research/models_computation/firing_dependencies/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/firing_dependencies/evidence/main.py

The full run uses Python integer and Fraction arithmetic, the shared
tools.Checker harness, the local helper, and assets/fixtures.json.
It needs no network, PDF, private path, or optional dependency. Expected
runtime is about a minute or less on an ordinary workstation. There is no
quick mode. Failures return nonzero, including under Python optimization;
no theorem check depends on a bare assert.

## Exact coverage

The retained inputs are terminal \((2)\), the rational cycles through
\(19/5\) and \(5/7\), the positive production-five cycles through 13 and
17, the parity witness \((1,2,2)\), both negative controls through 5 and
17, and the explicit production-three threshold-10 control.

The driver checks actual input-labeled FIFO executions in two legal
orders and both orders of initial versus new chips. It compares breadth-first
legal-prefix enumeration with the bounded balance region, the raw balance
region with its translated pocket, and an independently constructed reverse
region and DAG height with the forward data. These region checks run at
unit input and at the two named rational return inputs. Literal return
denominators are checked through three times each first return input.

For the six small positive fixtures, every native cube vector and every
stable lattice fiber is constructed, with an independent unit-addition
transition map identifying the recurrent states. The native successor is
compared to the full sorted fiber, and every native complement is checked
before and after binary expansion. The threshold-10 control retains its
exact integer return, all native vectors, its entire b-fiber, and an actual
legal execution through all thirteen first-half chunk endpoints.

The fixed witnesses test both schedule-gluing failures, their central
dependency circuit, failure of the high-site recurrence supplier, and the
two monotonicity counterexamples. Two-color projection and full binary
expansion are checked under the literal inputs \(1,d\); the nondyadic
control checks the one-bit identity only. The two-site counts through 600
check the stated finite period observations and the failure of the simpler
return-period claim.

## Standing and limitations

These computations retain witnesses and test constructions; they do not
prove a universal cycle exclusion or award an independent tier.
The general statements have author-recorded proofs in
[[theory/models_computation/cyclic_firings/L5770_cyclic_legal_prefixes/_index|L5770
for prefix regions]],
[[theory/models_computation/cyclic_firings/L5771_primitive_firing_odometer/_index|L5771
for primitive odometers]], and
[[theory/models_computation/cyclic_firings/L5772_native_cube_successor/_index|L5772
for native coordinates and stable-fiber successors]].
The [[research/models_computation/firing_dependencies/_index|owning sketch]]
and [[research/models_computation/firing_dependencies/transfers|transfer analysis]]
state the exact remaining gap. The fixture search that found threshold 10
need not be replayed: its exact accepted witness is retained as input.
