---
name: theory/models_computation/L9925_linear_window_blindness
title: "A linear binary window cannot be uniformly invisible"
desc: "Uniform approximate blindness to a linear binary window, even with the actual reset-machine state fixed, is incompatible with natural weighted core descent."
tags: []
sources: []
id: "L9925"
statement: "Fix beta in (0,1), an integer c0>=0, a finite integer centre set A and delta(h)<=beta*h/2 eventually. Let F be natural-valued on odd positive ternary units. Suppose F(m_prime)<=F(m)+delta(h) whenever sufficiently large height-h units m,m_prime differ only in binary positions [c0,c0+ceil(beta*h)), have equal v2(m+a) for all a in A, and have equal q(2m) for the L9883 machine. Then F fails F(m)>=F(U(m))+w(m) at odd-unit sources of unbounded binary height. The same conclusion holds without the q-equality condition."
status: "proved"
tier: 0
depends_on: ["L9883"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# A linear binary window cannot be uniformly invisible

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9925_linear_window_blindness/_proof|_proof]]: Uniform approximate blindness to a linear binary window, even with the actual reset-machine state fixed, is incompatible with natural weighted core descent.

***

**Statement.** Fix beta in (0,1), an integer c0>=0, a finite integer centre set A and delta(h)<=beta*h/2 eventually. Let F be natural-valued on odd positive ternary units. Suppose F(m_prime)<=F(m)+delta(h) whenever sufficiently large height-h units m,m_prime differ only in binary positions [c0,c0+ceil(beta*h)), have equal v2(m+a) for all a in A, and have equal q(2m) for the L9883 machine. Then F fails F(m)>=F(U(m))+w(m) at odd-unit sources of unbounded binary height. The same conclusion holds without the q-equality condition.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have not received independent examination or Lean verification.
The stated scopes do not assert a solution of the Collatz conjecture.

**Dependency roles.** [[theory/models_computation/L9883_local_feature_circulation/_index|L9883 supplies the exact terminal machine and its eight-digit reset property]].

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence/main.py
```

The evidence uses exact integers and rational arithmetic and retains its
checks under `python -O`. Finite first tests are not an all-input certificate.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/finite_windows/_index|research sketch preserves the distinct all-input construction gap]].
