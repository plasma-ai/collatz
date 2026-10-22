---
name: theory/g1_tower/L838_ordered_reset_ancestry_preservation
desc: |
  Complete positive integer reset grids preserve every live union
  origin and transport the forced low block into the next unit bit.
  Conservative colored mass has an exact multiplicative transport,
  so neither origin extinction nor normalized mass loss supplies
  a finite carry-consumption budget.
tags: []
sources: []
id: L838
statement: |
  Let d,g,D>=1 and let m,m' be positive odd integers satisfying
  2^(D+g)m'=3^d m+2^g-1. Form the complete finite binary grid:
  d rows of multiplication by three as m+2m, followed by literal
  addition of 2^g-1 and deletion of the lowest D+g output digits.
  Every row is extended by zero input digits and fully flushed.
  In each cell use s_j=b_j+b_(j-1)+c_j for multiplication, or
  s_j=b_j+a_j+c_j for addition, with c_0=0, output s_j mod 2
  and carry floor(s_j/2). Give initial one bits distinct origin
  labels and give each carrier one bit a fresh boundary label.
  Zero wires have no live label; each live output and outgoing
  carry receives the union of labels on the active incoming wires.
  Then every initial and carrier label occurs in the quotient.
  The union of labels on the product bits g,...,D+g-1, the
  product unit bit, and every carrier bit occurs on the quotient
  unit bit. Consequently the unit-bit ancestry is increasing
  through successive actual maximal-odd-run resets.
  Alternatively, color each active bit's numerical mass 2^j.
  Copy its mass unchanged into the unshifted summand and doubled
  into the shifted summand. At each cell split its incoming
  colored mass proportionally to the numerical masses of its
  live output and carry, and divide masses by 2^(D+g) at the cut.
  For each incoming origin alpha, its total outgoing mass is
  3^d/2^(D+g) times its total incoming mass. A fresh carrier origin
  at position j has total outgoing mass 2^(j-D-g).
  After any number of resets, dividing an original origin's mass
  by the product of these multipliers gives its unchanged initial
  mass. The same mass identities hold for any nonnegative routing
  that conserves each color at each addition cell and uses the
  stated multiplication copies and quotient rescaling. An initial
  unit color has outgoing mass 3^d/2^(D+g), which is not an
  integer, even though the quotient core is an odd integer.
  These statements concern the specified origin and flow classes,
  not a general obstruction to an H1-dependent ordered carry law.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L838_ordered_reset_ancestry_preservation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_proof|_proof]]: Live origins cannot leave a positive flushed addition grid through
a zero quotient cut. The carrier collects the forced block into
the next unit bit, while exact colored mass has no normalized loss.

[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/evidence/_index|evidence/]]: Complete binary grids for 512 core-depth pairs, exact originwise
rational flow, and forty repetitions of the integer unit-core reset.

***

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry/_index|carry-ancestry attempt seeks an integer-specific resource on a full H1 tail]].
This claim decides against two proposed resources on its exact grid:
extinction of live ancestry labels and loss of normalized conservative
mass. The label set grows, and the normalized original mass is constant.
Neither supplies a strictly decreasing resource.
Requiring each origin's individual share in the integer quotient
to be an integer is already incompatible with the first exact reset.

The conventions are part of the statement. Live-wire union is not
the same as functional dependence: changing an input can change a
zero output, which has no live label in this convention. The
[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_index|finite pd control exhibits both recycling and this distinction]].
No assertion about every possible origin convention follows.

## Proof

The
[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_proof|proof follows every origin through the complete flushed grid and the exact zero cut]].
It also gives the originwise mass identity and an integer orbit
whose nonzero colored shares become arbitrarily small.

## Scope and sign-site

The carrier is literally `2^g-1`. Its addition propagates through
the forced block and produces the next unit bit; it is not
discarded as an error term. Odd-integer normalization is used at
the quotient cut. The rational reset control L826 lacks this
property: its first proposed cut divides ten by eight.

The result applies to every actual reset, including resets on a
hypothetical natural H1 tail. It disproves extinction and loss
for the stated resources. It does not disprove a requirement
for additional fresh labels under a full-future hypothesis,
or a different nonconservative arithmetic rank.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L838_ordered_reset_ancestry_preservation/evidence/main.py
```

The
[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/evidence/_index|evidence replays complete grids and exact colored-mass controls]].
The universal result rests on the written proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The executable
checks are author checks; no independent verification or Lean
proof is asserted.

## Roadmap

The two stated preservation laws are proved. The linked research
page retains their failed consumption mechanisms and the open
full-H1 composition obligation.
