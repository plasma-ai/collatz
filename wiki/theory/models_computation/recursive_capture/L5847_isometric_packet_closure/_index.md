---
name: theory/models_computation/recursive_capture/L5847_isometric_packet_closure
desc: "A synchronized inverse-packet family has dense paying guards with irrational omitted closure points."
tags: []
sources: []
id: L5847
statement: |
  For S with literal branches o(x)=(3x+1)/2, u(x)=3x/4,
  p(x)=(x-2)/4 and inverse branches P=4x+2, U=4x/3, V=(2x-1)/3,
  let W_s=o^(4s+1)p^s, s>=0, in chronological order.
  Put phi(k)=-(2+4^(-k))/3 on Z_3. This is a bijective isometry.
  The complete inverse guard of P^s V^(4s+1) is
  C_s=phi(s)+3^(4s+1) Z_3. On positive integers in C_s the endpoint
  is a positive integer smaller than the input. The union C of these
  guards is open and dense, but its normalized Haar measure is at most
  27/80. Its complement has uncountably many irrational points, all
  closure points of C. The binary coordinate is unrestricted, so
  such omitted points can have any aperiodic binary itinerary.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5847_isometric_packet_closure

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5847_isometric_packet_closure/_proof|_proof]]: Exact argument and scope for L5847.

[[theory/models_computation/recursive_capture/L5847_isometric_packet_closure/evidence/_index|evidence/]]: Executable author checks for L5847.

***

The [proof](_proof.md) records the exact hypotheses, integer guards
and scope of this result. Standing is author-recorded, tier 0.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/recursive_capture/L5847_isometric_packet_closure/evidence/main.py
```

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|The recursive-capture sketch states how this result is used and what remains open]].

## Roadmap

The stated result has no remaining author proof gap. Universal
coverage and outer termination are separate open obligations.
