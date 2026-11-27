---
name: theory/g0_cycles/literal_compensation/L10638_asynchronous_binary_buffers
desc: "An asynchronous entry, exponent-two loop and exit give arbitrary-length binary source descent."
tags: []
sources: []
id: L10638
statement: |
  For odd b>0 put U=11221211, V=12112311121,
  E_n=U(2)^(n+4), F_n=V(2)^n(3) for n>=0, where powers denote
  word repetition. If the full original primitive word of a
  positive odd integer 3x+b cycle cyclically concatenates E_n
  packets, replacing every E_n by F_n gives a positive odd integer
  literal closed cycle with the same presented counts and strictly
  smaller maximum. The boundary chart is (125x-71b)/108, the
  interior chart is (125x+3b)/128, and four actual entry phases
  represent the boundary chart with weights (331,27,210,-352)/216.
  For b=1 the target is nontrivial and has smaller original rank.
  The grammar contains primitive positive rational unit-forcing
  cycles with coprime counts and arbitrarily large minimum.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10638_asynchronous_binary_buffers

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10638_asynchronous_binary_buffers/_proof|_proof]]: Complete author argument and exact scope for L10638.

***

The [complete argument](_proof.md) proves this statement at author
standing. No independent review or formal verification is recorded.

The [[research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/_index|exact evidence]] replays the affine identities,
complete literal fixtures, controls and finite claims used here. Run from
the repository root with
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/binary_returns/evidence/main.py`.

## Roadmap

This statement has no open clause. The [[research/g0_cycles/higher_support_literal_descent/binary_returns/_index|ordinary-source
selection and coverage problem]] remains open; this claim does not prove
L526 or supply a target from every hypothetical ordinary source.
