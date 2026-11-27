---
name: theory/g0_cycles/literal_compensation/L10639_isolated_one_packet_descent
desc: "A global source maximum proves isolated-one packet descent; a count or phase guard supplies ordinary admission."
tags: []
sources: []
id: L10639
statement: |
  Put u=12, v=122, P=uuvv, R=uvuv. For b>0, replacing P
  by R and keeping u in any full positive rational cyclic source
  word over the packets {P,u} gives an exact positive closed target
  with the same counts and strictly smaller maximum. Its boundary
  chart is T_b(x)=(499x+135b)/472. For a positive odd integer source
  with odd b, the target is integral if and only if 59 divides
  x+5b at a packet boundary. This is automatic when 59 does not
  divide D=2^A-3^K. Writing s for the number of P packets and
  t for the total number of u letters, K=2t+6s and A=3t+10s;
  59 divides D exactly when 58 divides t. Thus every odd-gcd
  original total in this source language, including every coprime
  total, admits the integer target. For b=1 an admitted target is
  nontrivial and lowers the original primitive rank. When 59 does
  not divide D, the actual source return gives a dyadic four-phase
  law for this target. The grammar has primitive positive rational
  unit-forcing cycles with coprime counts and unbounded minimum.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10639_isolated_one_packet_descent

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10639_isolated_one_packet_descent/_proof|_proof]]: Complete author argument and exact scope for L10639.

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
