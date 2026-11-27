---
name: theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction
desc: "A compatible high binary cut with value-preserving resets cannot remove a primitive half-period exchange."
tags: []
sources: []
id: L7901
statement: |
  Let a positive ordinary 3x+d cycle, d positive and odd, have
  primitive odd period 2t, normalized coupled rows P,Q, heights
  ell,r,H, and word alpha. Write sp(A,B;b) for the high bits of A
  and low b bits of B. Consider a t-step protocol which at each
  row represents R as sp(A,B;b), where (A,B) is (P,Q) or (Q,P),
  b>H and b>=alpha. The two complete multiplication carries
  floor((3*(A mod 2^b)+d*low(A))/2^b) and
  floor((3*(B mod 2^b)+d*low(B))/2^b) must agree. Transport uses
  sp(A_next,B_next;b-alpha), and before the next transport any
  cut or orientation reset must preserve the represented integer.
  No such protocol can close with R_t=R_0 as an ordinary literal
  forcing-d target. In particular it cannot construct a smaller
  positive unit target from a unit source.
status: proved
tier: 0
depends_on: [L2100]
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T09:25:43Z
---

# theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction/_proof|_proof]]: Opposite one-cut descriptions meet only at a donor, forcing any closed reset protocol onto the original cycle.

***

The [proof](_proof.md) rules out one precise correction protocol.
It does not rule out several interacting cuts, corrections at the
lowest occupied bit, or changes to bits shared by the source rows.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 supplies the normalized source exchange and ordinary source rows]].

**Standing.** Author-recorded proof, tier 0. This is an obstruction
to an operation, not a refutation of ordinary literal rectification.

**How to verify.** The proof is bitwise and algebraic. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|retained checks]]
include the splice correction, equal-carry counterexample and
all pairs of distinct donors from 1 through 64 with cuts 0 through 7.

## Roadmap

The stated protocol is excluded.
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/binary_repairs|The broader binary repair]]
allows simultaneous changes of forcing and carries; its global closure is open.
