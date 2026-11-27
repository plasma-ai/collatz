---
name: theory/g0_cycles/L2654_full_window_endpoint_modulus
desc: "A window endpoint congruence uses the full target determinant, even when the carry criterion cancels forcing factors."
tags: []
sources: []
id: L2654
statement: |
  Let positive odd integer states of a literal 3x+b source satisfy
  3x_i+b=2^e_i*x_(i+1), with b>0 odd. Take a window of t rows
  from X to Y, source exponent sum N. Keep its first t-1 exponents
  and replace its last exponent by k>=1, making a word w of sum n.
  Let R=rho_w(3), D'=2^n-3^t>0 and E'=D'/gcd(D',b). Then
  bR=2^N*Y-3^t*X, and positive literal target closure is equivalent
  to D' dividing bR, to E' dividing R, and to
  X=2^(N-n)*Y modulo the full D'. The endpoint modulus cannot in
  general be replaced by E'.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:13:17Z
---

# theory/g0_cycles/L2654_full_window_endpoint_modulus

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2654_full_window_endpoint_modulus/_proof|_proof]]: A window endpoint congruence uses the full target determinant, even when the carry criterion cancels forcing factors. Argument and scope.

***

Cancellation of forcing belongs in the carry criterion. Repeating
that cancellation in an endpoint identity which already contains
bR discards target prime-power information.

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
