---
name: theory/models_computation/annular_gluing/L5728_terminal_padding
title: "Terminal valuation padding gives infinite source certificates"
desc: "Any specified finite literal orbit to 1 yields an infinite arithmetic family with a sound coarse P16 certificate after enough terminal valuation-two letters."
tags: []
sources: []
id: L5728
statement: "Let y>1 be a positive odd integer reaching 1 after d>=1 odd steps with cumulative valuation D. Put r=6d+1, t=d+r and A=D+2r. For every integer K>=A+1 and every positive integer z, m=y+2^K z has exactly that d-letter prefix followed by r valuation-two letters, satisfies S^t(m)=1+3^t 2^(K-A)z, and has an allowed strict P16 rank drop at t, certified by both coarse guards in the proof."
status: proved
tier: 0
depends_on: [L5721]
created: 2026-10-27T13:02:34Z
updated: 2026-12-09T08:08:24Z
---

# Terminal valuation padding gives infinite source certificates

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5728_terminal_padding/_proof|_proof]]: Any specified finite literal orbit to 1 yields an infinite arithmetic family with a sound coarse P16 certificate after enough terminal valuation-two letters.

[[theory/models_computation/annular_gluing/L5728_terminal_padding/evidence/_index|evidence/]]: Deterministic exact replay of the declared finite inputs, without a uniform-coverage or independent-verification claim.

***

The [proof](_proof.md) uses the specified finite orbit of \(y\)
and the literal identity \(3\cdot1+1=4\). It gives an infinite
family, conditional only on that finite orbit.

**Dependency role.**
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|L5721 supplies the sound horizon-envelope rank bound]].
The two coarse guards and their use here are derived explicitly.

**Standing.** Author-recorded proof, tier 0. The large padding exponent
is not guaranteed for an arbitrary smaller residue of a deep source.
This theorem supplies no universal coverage of the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/deep|remaining deep sources]].
It leaves the uniform arithmetic source-height transfer open.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5728_terminal_padding/evidence/main.py
```

The [evidence specification](evidence/_index.md) distinguishes finite checks from the general argument.

## Roadmap

The stated terminal-padding P16 certificate family is closed at author standing (tier 0; no independent review or Lean formalization). Achieving uniform arithmetic source-height transfer and coverage of [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/deep|the remaining deep sources]] remains open.
