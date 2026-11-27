---
name: theory/g0_cycles/L2682_fixed_active_core_weights
desc: "Two ordinary literal macro paths rule out fixed positive weights for the active prime-to-six center at both switch types."
tags: []
sources: []
id: L2682
statement: |
  Put A(Y)=(3^12*Y+607537)/2^17, B(Y)=(3^10*Y+70025)/2^16,
  W(Y)=(6487Y-70025)/288 and Z(Y)=(400369Y+607537)/288.
  For positive rational z put core(z)=z/(2^v_2(z)*3^v_3(z)).
  There exist positive real c_A,c_B such that on every ordinary
  positive literal BA path with all three W,Z pairs positive integers,
  c_A*core(Z(B(Y)))<=c_B*core(W(Y)), and on every such AB path,
  c_B*core(W(A(Y)))<=c_A*core(Z(Y)). Literal A and B mean the
  two paired words and the endpoint exchange stated in the refutation.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T09:28:50Z
updated: 2026-10-27T09:28:50Z
---

# theory/g0_cycles/L2682_fixed_active_core_weights

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2682_fixed_active_core_weights/_refutation|_refutation]]: Exact physical macro words and two ordinary paths give incompatible inequalities for any fixed active-center weights.

***

The [refutation](_refutation.md) multiplies two necessary weight inequalities
whose exact unweighted ratio product exceeds one. Every physical step of
both finite paths is an ordinary unit step.

**Standing.** Author-recorded refutation, tier 0. This is an obstruction to
fixed two-state weights on local switches. It does not exclude a potential
using more context, or a constraint using ordinary global closure.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

## Roadmap

The fixed-weight repair is refuted. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/reset_compensation|shared integral core equations]]
remain available for a genuinely cyclic argument; coverage of arbitrary
sources by this macro alphabet is a separate open obligation.
