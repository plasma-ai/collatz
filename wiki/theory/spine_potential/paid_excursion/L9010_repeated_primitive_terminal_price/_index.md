---
name: theory/spine_potential/paid_excursion/L9010_repeated_primitive_terminal_price
desc: "Positive terminal divisibility pays repeated blocks of primitive words."
tags: []
sources: []
id: L9010
statement: |
  Let V be a concatenation of r>=1 primitive words of L9003 and let
  T_V(n)=(P n+B)/Q, P=3^o and Q=2^k. If an actual positive
  integer orbit follows V exactly s>=2 times and ends at z, then
  P^s divides the positive integer (P-Q)z+B and
  z>(5/6)P^(s-1)>=(5/6)3^(r(s-1)). Consequently
  (sqrt(3))^(rs)<(6/5)(z+1) and (8/5)^(rs)<=z+1.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:43:22Z
---

# theory/spine_potential/paid_excursion/L9010_repeated_primitive_terminal_price

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9010_repeated_primitive_terminal_price/_proof|_proof]]: Proof of L9010.

***

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies live primitive factors]].
The proof is self-contained; L8997 is the related source-side toll,
not an additional premise. A sufficiently long repeated suffix would
pay the rank endpoint, but [[theory/spine_potential/paid_excursion/L9011_primitive_repetition_avoidance_control/_index|the primitive-letter control]]
shows why symbolic growth alone does not force such suffixes.

## Verification

Author-recorded proof, with the dependencies stated below; no independent
verification tier or whole-target conclusion beyond the stated implication
is asserted. Read [the argument](_proof.md). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]] retains its open integer-height supplier.
