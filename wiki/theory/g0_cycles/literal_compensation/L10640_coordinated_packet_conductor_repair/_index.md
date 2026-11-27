---
name: theory/g0_cycles/literal_compensation/L10640_coordinated_packet_conductor_repair
desc: "Three coordinated packet replacements repair a native conductor failure, while other admitted triples increase maximum."
tags: []
sources: []
id: L10640
statement: |
  Put u=12, v=122, P=uuvv, R=uvuv and w=P^21 u^16.
  Let D=2^384-3^242, N=N(w), and b=D/59. Then gcd(D,N)=59
  and b is a positive odd integer. The native source is a positive
  odd integer primitive cycle of period 242. Replacing every P
  by R lowers rational maximum but changes the unit-forcing
  conductor from D/59 to D, so it does not give an integer target
  at forcing b. No uniform replacement of P by one of the six
  permutations of u,u,v,v, with u unchanged, both admits an integer
  target and strictly lowers maximum. Replacing just the P packets
  at zero-based indices {0,2,10} or {0,5,9} gives a positive odd
  integer primitive target of period 242 and strictly smaller
  maximum. Among subsets of one, two and three P packets there
  are respectively 0,0,23 admitted choices, and exactly two of
  the admitted triples lower maximum. The admitted triple
  {1,3,11} strictly increases maximum. These are native fixtures,
  not ordinary unit-forcing cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10640_coordinated_packet_conductor_repair

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10640_coordinated_packet_conductor_repair/_proof|_proof]]: Complete author argument and exact scope for L10640.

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
