---
name: theory/models_computation/L5826_two_center_capture_obstruction
desc: "A terminal-count invariant excludes every full -1 or maximal -3-cycle reset at an actual positive packet member."
tags: []
sources: []
id: L5826
statement: |
  Use the fixed dyadic reference -3 and the literal index map S. A full
  -1 reset consists of an arbitrary actual forward prefix, a guarded shadow
  head ending at -1 within its ternary reserve, and a V tail consuming all
  remaining reserve. A maximal -3-cycle reset instead has a head ending at
  -3 and consumes floor(K/2) UV pairs, where K is the remaining reserve;
  a head ending at -4 followed by V is included. Neither reset type can
  produce an endpoint 0<=m<n for n=393213=12*8^5-3, at any forward
  prefix or head length. Nevertheless S^12(393213)=265719 and
  U(265719)=354292<393213. Both reset types also fail at n=13.
status: proved
tier: 0
depends_on: [L5821, L5825]
created: 2026-10-27T12:45:00Z
updated: 2026-10-27T13:12:19Z
---

# theory/models_computation/L5826_two_center_capture_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5826_two_center_capture_obstruction/_proof|_proof]]: Necessary endpoint shapes and terminal-count identities reduce the all-depth reset obstruction to complete finite orbit checks.

[[theory/models_computation/L5826_two_center_capture_obstruction/evidence/_index|evidence/]]: Complete terminal-count tables and literal ordinary capture at the two-center obstruction.

***

This is an all-depth obstruction for two specified production classes,
not a failure of unrestricted capture. The
[[theory/models_computation/L5821_center_reset_obstruction/_index|terminal-count method for full -1 resets]]
extends to the zero-charge cycle supplied by
[[theory/models_computation/L5825_cycle_shadow_capture/_index|the cycle-head transfer]].
Ordinary smaller endpoints and actual reserve crossings remain available.

## Standing and evidence

Author-recorded proof, tier 0. No independent review or formal verification
is claimed. Run the retained exact checks from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5826_two_center_capture_obstruction/evidence/main.py
```

## Roadmap

The stated local result has no remaining author proof gap. The
[[research/basin_section_rigidity/stateful_descent/shadow_grammar/_index|recursive capture sketch]]
still lacks universal forward-meeting selection and an outer termination measure.
