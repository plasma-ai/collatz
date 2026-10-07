---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/r_shadow_law
desc: |
  Exact structure on the three-field transport coordinate of
  anchor_transport_inventory: the shadow residue obeys
  r = -u * D^{-1} (mod D_prev); the offset-fixing replica shift
  acts by multiplicative rotation; the q = D_prev label family is
  the fiber-rigid zero-section, carrying 3 of 4 witness minimal
  anchors; value windows at one rung are r-windows
  at the next through a unit multiplier.  One-line proofs each,
  exhaustively verified at the 61,380 service cells.  Lead language
  throughout.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T17:30:00Z
updated: 2026-10-07T20:48:59Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/r_shadow_law

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/r_shadow_law/evidence/_index|evidence/]]: One exact driver plus a separate verifier for the shadow laws: the
shadow identity over all 61,380 service cells at (19,12), the
replica rotation orbit (z = 2, generic fiber covering all 12
nonzero residues, 312 zero-section checks at r = 0), the four
exhaustive witness minima (3 of 4 on the zero-section), and the
unit-multiplier (1303 mod 7153) coherence identity into (27,17).

***

**Status: open.**  Exact structure ON the three-field transport
coordinate of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_transport_inventory/_index|anchor_transport_inventory]]
(item 1's bijection, cited at its filed standing, never re-derived) on
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s ladder --
three one-line laws and one coherence identity, each verified
exhaustively at the base rung pair.  The bijection is the part of item 1
that survived the inventory lead's independent audit, as
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's consumption
fence]] records; item 1's licensed-record iff was refuted as stated there,
and nothing here uses it.

**The shadow law.**  In the transport identity `D_prev y - u = s D`
write `r = s mod D_prev` (the shadow).  Then
`r = -u D^{-1} (mod D_prev)` -- one line: reduce the identity mod
`D_prev`.  Verified in all `1705 x 36 = 61,380` label/offset service
cells at `(19,12)`.

**The rotation law.**  Under the offset-fixing replica shift
`u -> u 2^P` the shadow rotates multiplicatively:
`r_j = r_0 z^j (mod D_prev)` with `z = 2^P mod D_prev` -- one line from
the shadow law.  At `(19,12)`: `z = 2^1705 mod 13 = 2`; a generic fiber
traverses all 12 nonzero residues, while the `q = D_prev = 13` family
stays at `r = 0` in all 312 replica checks -- the exact fiber-rigid
zero-section (its `u` is divisible by `D_prev` at every replica).

**The zero-section carries the base-rung minima.**  Exhaustive
minimization of the exact lift over all 36 in-coset labels at the four
recorded Zone-II witnesses of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/_index|zone_ii_statement]]:
`25@261: (q,t,bits,r) = (13,22,21,0)`, `47@1690: (13,27,29,0)`,
`73@779: (1,67,53,2)`, `75@973: (13,22,22,0)` -- exactly 3 of 4 minimal
anchors lie on the zero-section, the escape being the deepest witness
(53 bits, `r = 2`).

**Ladder coherence.**  For the rung pair `(19,12) -> (27,17)`:
`r_next = -D_prev y_current D_next^{-1} (mod D_current)` holds in all
61,380 service cells, and the fixed multiplier (1303 mod 7153) is a
unit -- so value windows at the first rung correspond bijectively to
r-windows at the next, verified over all 1705 r-values on the current
orbit and all 7153 residue representatives.  The inverse system of
r-shadows is the additive/value scheme of the coordinate read one rung
down.

**Reading.**  The shadow gives the replica action a closed form and
names where minimal anchors concentrate at the base rung (the
zero-section), so window reads in the door owner's coordinate can be
posed per r-fiber instead of per offset -- structure for the windowed
reads, one canonical copy here, beside (never inside) the inventory's
own items.

**Lens.**  Structure on the three-field coordinate itself: sigma is
inherited from the coordinate's bijection (item 1) and never re-decided
here; no `+1` is consumed -- the laws are instruments (structure, not
control), declared.

**What would sharpen this.**  The zero-section concentration at a second
rung (is 3-of-4 a base-rung accident or a law -- the `(27,17)` witness
set is enumerable by the same sweep); whether the deepest-witness escape
(`r = 2` at 53 bits) is systematic -- a depth-vs-shadow law would be a
new handle; and the composition of the rotation law with the coherence
identity into a two-rung closed form.

**What is not claimed.**  No minimum bound and no window theorem (the
laws locate anchors, they do not bound minima); no demand statement; no
statement at rungs beyond the verified pair (the one-line proofs are
rung-general but only the base pair is exhaustively verified -- the
general-rung instantiation is the sharpener); no divergence or cycle
statement; no Collatz implication.
