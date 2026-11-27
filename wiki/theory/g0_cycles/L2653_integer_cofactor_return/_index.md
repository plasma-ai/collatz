---
name: theory/g0_cycles/L2653_integer_cofactor_return
desc: "A complete finite integer-return procedure retains actual valuations, full closure and monotone partial rows."
tags: []
sources: []
id: L2653
statement: |
  Fix positive coprime integers K,A with 3^K<2^A<4^K. Set t=A-K and
  v_i=1+floor(((it mod K)+t)/K). Let B be the positive rational
  periodic solution of 2^v_i*B_(i+1)=3B_i+1. Every periodic integer
  return with h_i=nu_2(Z_i)<=2 and exact rows
  2^v_i*Z_(i+1)=3Z_i+2^h_i lies in
  ceil(B_i)<=Z_i<=floor(4B_i), and decodes to a nonfixed positive
  ordinary cycle by x_i=Z_i/2^h_i and e_i=v_i-h_i+h_(i+1).
  Forward and threshold-inverse propagation on the exact partial
  integer rows, as defined in the proof, terminates and decides
  whether this finite box contains a return. Every ordinary cycle
  with M<8m is included by its canonical lifts. In the 816 coprime
  cells with 2<=K<=80 and 3^K<2^A<4^K, and in (306,485), there
  is no return in the corresponding boxes. This is not an assertion
  of nonreturn for all K,A.
status: proved
tier: 0
depends_on: [L2643]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:13:17Z
---

# theory/g0_cycles/L2653_integer_cofactor_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2653_integer_cofactor_return/_proof|_proof]]: A complete finite integer-return procedure retains actual valuations, full closure and monotone partial rows. Argument and scope.

***

The integer input is retained at every row. No rational target is
declared integral after solving an amplitude equation.

**Dependency roles.** [[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_index|L2643 supplies the mechanical schedule and height bound for including every ordinary near-cell source]].
The finite decision theorem itself uses only the explicit integer
maps and the component bounds proved below.

**Standing.** Author-recorded mathematics by Plasma AI, tier 0;
no independent review or Lean warrant. Read [_proof.md](_proof.md)
and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/_index|evidence contract specifies the exact inputs and complete finite checks]].

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/trace_integrality/ordinary_cofactor/_index|ordinary-source sketch keeps target selection and uniform return exclusion open]].
