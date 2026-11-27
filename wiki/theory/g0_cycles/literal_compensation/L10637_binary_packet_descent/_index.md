---
name: theory/g0_cycles/literal_compensation/L10637_binary_packet_descent
desc: "Four actual phases and two binary packets give complete ordinary descent, with coprime unbounded rational families."
tags: []
sources: []
id: L10637
statement: |
  Let b>0 be odd, P=2211, Q=22112, P'=2121, Q'=12122,
  with strings denoting exponent words for x -> (3x+b)/2^e.
  If the full original primitive word of a positive odd integer
  3x+b cycle cyclically concatenates P and Q, replacing these
  packets by P' and Q' gives a positive odd integer literal closed
  cycle of the same presented counts and strictly smaller maximum.
  The boundary chart is (697x-1305b)/1024, represented by the four
  actual prefix phases with weights (2861,-489,2940,-3264)/2048.
  For b=1 the target is nontrivial and has smaller original rank
  (primitive odd period, maximum). This source grammar contains
  primitive positive rational unit-forcing cycles with coprime
  counts and arbitrarily large minimum.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10637_binary_packet_descent

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10637_binary_packet_descent/_proof|_proof]]: Complete author argument and exact scope for L10637.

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
