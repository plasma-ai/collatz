---
name: theory/models_computation/recursive_capture/L5859_fixed_companion_obstruction
desc: "A completed-orbit invariant excludes every smaller common minus-three companion join from the index 61."
tags: []
sources: []
id: L5859
statement: |
  For the literal S-index map, no nonnegative integer m<61 and finite literal
  forward words F,G satisfy both F(61)=G(m) and F(-3)=G(-3), where the second
  equality evaluates the same affine words rationally. More generally, for
  explicitly completed nonnegative S orbits define I(x)=b-2a on a path to zero,
  with a=#o+#u and b=#o+2#u+2#p. Write x+3=w*2^L*3^K with gcd(w,6)=1. Two such
  originals n,m have a common future with the same -3 companion if and only if
  their w and I(x)-L-2K agree. The index 61 nevertheless descends through
  61,92,69,104,78,19.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# theory/models_computation/recursive_capture/L5859_fixed_companion_obstruction

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5859_fixed_companion_obstruction/_proof|_proof]]: Exact author argument and scope for L5859.

[[theory/models_computation/recursive_capture/L5859_fixed_companion_obstruction/evidence/_index|evidence/]]: Executable author checks for L5859.

***

The [proof](_proof.md) gives the complete argument at author-recorded tier 0.
No independent verification or formal proof is claimed.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|packet-interface construction]] explains
how this result changes the available grammar productions and where coverage
remains open. The [[theory/models_computation/recursive_capture/L5859_fixed_companion_obstruction/evidence/_index|evidence page]] states
the exact finite checks; their success does not replace the infinite argument.

## Roadmap

The stated author proof is complete. Universal original-preserving capture
and the rank across actual forward exits remain open.
