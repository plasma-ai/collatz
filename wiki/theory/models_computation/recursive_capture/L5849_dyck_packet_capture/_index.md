---
name: theory/models_computation/recursive_capture/L5849_dyck_packet_capture
desc: "An arbitrary-length Dyck capture family refutes coarse slope and negative-companion avoidance invariants."
tags: []
sources: []
id: L5849
statement: |
  On nonnegative integers define S by o(x)=(3x+1)/2 for odd x,
  u(x)=3x/4 for x=0 mod 4, and p(x)=(x-2)/4 for x=2 mod 4.
  Inverse letters are P(x)=4x+2, U(x)=4x/3 when 3 divides x,
  and V(x)=(2x-1)/3 when x=2 mod 3. Words are chronological;
  affine evaluations outside literal guards use these same formulas.
  Let a>=5, g=u^3(ou)^3, H0=P V^2 P U P V U^2,
  F_a=o^3(ou)^a g and G_a=H0 V^(2a+3), in chronological order.
  For every positive integer q satisfying q=43*8^(-a-1) mod 27
  and q*9^(a+1)=-37 mod 2^15, put n=(8^(a+1)*q-43)/27.
  F_a is literal at n and G_a is a guarded inverse word from F_a(n)
  to m=(27*n+43)/2^a-1, with 0<=m<n. Every prefix of F_a has
  at least as many o as u, slope at least one, and value at -3
  at most -3. If a>=6 and n=45 mod 81, the same m is smaller than
  t=(64*n-45)/81, whose literal oouu stem reaches n. The latter
  assertion is false at a=5. Also, for r>=1 and a>=r+5, any positive
  s with s*9^r-3 in the literal F_a cylinder gives a capture below
  the unchanged earlier original s*8^r-3 after its r initial packets.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5849_dyck_packet_capture

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5849_dyck_packet_capture/_proof|_proof]]: Exact argument and scope for L5849.

[[theory/models_computation/recursive_capture/L5849_dyck_packet_capture/evidence/_index|evidence/]]: Executable author checks for L5849.

***

The [proof](_proof.md) records the exact hypotheses, integer guards
and scope of this result. Standing is author-recorded, tier 0.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/recursive_capture/L5849_dyck_packet_capture/evidence/main.py
```

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|The recursive-capture sketch states how this result is used and what remains open]].

## Roadmap

The stated result has no remaining author proof gap. Universal
coverage and outer termination are separate open obligations.
