---
name: theory/g0_cycles/L2651_selected_ideal_norm_barrier
desc: "The full rational norm can be divisible by the determinant while the designated integral ideal condition fails."
tags: []
sources: []
id: L2651
statement: |
  For K=8,A=13,D=1631, put O=Z[T]/(T^8-2), theta=T^13-3,
  and H=T^7+4T^6+T^5+2T^4+2T^3+2T^2+4T+1. The quotient by
  (theta) is Z/1631 with T mapping to 122. The absolute rational norm
  of H is 363713=1631*223, but H(122)=637 modulo 1631 and H is not
  in (theta). These coefficients are the canonical rank heights of
  the positive literal mechanical 3x+233 cycle with word
  (2,1,1,3,3,1,1,1) and states
  (4465,3407,5227,7957,3013,1159,1855,2899), with q=5 and M<8m.
  For the three least cycles in L2650's refutation, the corresponding
  norms are respectively 4858993698605, 3812082390571532747 and
  13892548093622103083166717726069993917, each exceeding its D.
status: proved
tier: 0
depends_on: [L2650]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:13:17Z
---

# theory/g0_cycles/L2651_selected_ideal_norm_barrier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2651_selected_ideal_norm_barrier/_proof|_proof]]: The full rational norm can be divisible by the determinant while the designated integral ideal condition fails. Argument and scope.

***

The counterexample retains a literal positive source and all norm
prime powers. It distinguishes the norm from admission in one
specified quotient ideal.

**Dependency roles.** [[theory/g0_cycles/L2650_mechanical_minimum_law/_index|L2650's refutation supplies the three globally least mechanical controls used to test a norm upper bound]].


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
