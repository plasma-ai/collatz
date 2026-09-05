---
name: theory/models_computation/L50_cousin_rig_state_datum
desc: |
  L50 (the cousin-rig state datum, corrected form): exact
  unreduced reachable-state counts are identical for (3,+1) vs
  (3,-1) at every level l = 1..24; the mod-2^j refinements agree
  except twelve listed transient off-by-1 cells; saturation caps
  ord_{2^j}(m) 2^j agree across all three rigs except at j = 2,
  where (5,+1) separates. Machine datum adopted from the
  dual-verified row of record; cap arithmetic re-verified in-tree.
  Map: cousin rigs T_{m,b}.
tags: []
sources: []
id: L50
statement: |
  Setting (the source program's d2 cousin-rig harness): the cousin
  rigs are the maps T_{m,b} of the shortcut shape
  x -> (m x + b)/2^{v_2(m x + b)} on odd x, instantiated at
  (m, b) in {(3, +1), (3, -1), (5, +1)}; the level-l state machine
  reads states mod 2^l, and the UNREDUCED REACHABLE-STATE COUNT at
  level l counts the states reachable in that machine before
  saturation, per the source harness's committed definitions.
  Corrected form of record (the withdrawn "identical for l >= 7"
  broadcast is superseded and banned from citation): (1) the exact
  unreduced reachable-state counts are IDENTICAL for (3,+1) vs
  (3,-1) at EVERY l = 1..24; (2) the mod-2^j refinements agree
  EXCEPT exactly twelve transient off-by-1 cells -- (1,1), (2,2),
  (2,3), (3,2), (3,3), (4,4), (5,4), (6,4), (8,5), (9,5), (16,6),
  (17,6) -- all in pre-saturation tails, with more expected at
  j = 7, 8 beyond the l = 24 horizon, so NO "identical for
  l >= L0" form holds; (3) the saturation caps ord_{2^j}(m) 2^j
  agree across all three rigs at every j except j = 2, where the
  cap is 8 for m = 3 against 4 for m = 5 (ord_4(3) = 2,
  ord_4(5) = 1) -- the (5,+1) separation. [map: cousin rigs
  T_{m,b} as above; state-count definitions per the source
  harness, named in the body]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T12:35:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L50_cousin_rig_state_datum

[[theory/models_computation/_index|..]]

[[theory/models_computation/L50_cousin_rig_state_datum/evidence/_index|evidence/]]: Machine evidence for L50 (3): the multiplicative orders
ord_{2^j}(3), ord_{2^j}(5) and the saturation caps
ord_{2^j}(m) 2^j computed exactly for j = 1..24 -- agreement at
every j except the exact j = 2 separation (8 vs 4).

***

**Significance.** This is the solved cell geography that the wall's
point-datum claim
[[theory/wall/chains/L234_wall_datum_point/_index|L234]] reads on its
calibration face (the first-cell law l = ord_{2^j}(3) and the
sigma-phase closed form read this data in point coordinates); it is
filed so that read has a filed target. The datum's content is a
sign-comparison fact: the (3,+1)/(3,-1) state geography is
identical at every committed level, with the deviation localized to
twelve named transient cells -- the kind of exact sign-blindness
record the wall program prices instrument classes against.

**Statement notes (fidelity).** The source row of record is the
d2_F1 datum row of the source program (its registry id L50),
dual-verified there by two independent fresh-context reports (its
Tier 1) -- standing this tree records but cannot warrant. The
unreduced-count and refinement-cell clauses (1)-(2) are exact
outputs of the source harness's committed sampling code, adopted
as machine data of record with the harness named as their
definition source; they are not re-run here (the harness is not
ported). The source estate further records (its d2_6 pairing law,
folded there with the negation-pairing row) that clause (1)
upgrades to a THEOREM explaining all twelve cells; that upgrade is
that estate's, not this filing's. In this tree the pairing law
lives as
[[theory/models_computation/L70_negation_pairing_law/_index|L70, which
proves the same-shaped law for the T-form extension-state machine —
count identity at every l, deviation localized to exactly the same
twelve listed m = 3 cells]]; consuming it to discharge clauses
(1)-(2) would additionally need the source harness's state notion
identified with L70's, an open promotion move not made by this
filing.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the sign-comparison record this datum files: the
cousin-rig state geography the wall program reads for calibration]].

**How to verify.** Clause (3) is elementary arithmetic:
`evidence/main.py` computes ord_{2^j}(3) and ord_{2^j}(5) by
direct exact iteration for j = 1..24, forms the caps
ord_{2^j}(m) 2^j, and checks agreement at every j != 2 plus the
exact j = 2 values (8 vs 4); exit 0 = green, instant. Clauses
(1)-(2) are verified by re-running the source harness against its
committed data -- the promotion path, not claimed here.

**Standing.** Clause (3) proved in-tree (exact arithmetic);
clauses (1)-(2) adopted machine data at the source row's recorded
dual-verified standing. Recorded by the filing author (tier 0).
Consumer: L234's calibration face.

## Roadmap

- [x] Clause (3) proved in-tree: the saturation caps ord_{2^j}(m) 2^j
  agree at every j except the exact j = 2 separation (8 vs 4); evidence
  green.
- [x] Clauses (1)-(2) adopted as machine data of record from the source
  program's dual-verified d2_F1 row, with the source harness named as
  their definition source.
- [ ] Promotion of clauses (1)-(2): re-run the source harness against
  its committed data (the stated promotion path; the harness is not
  ported here).

**Next:**

1. Consume
   [[theory/models_computation/L70_negation_pairing_law/_index|L70's count
   identity and deviation law]] toward discharging clauses (1)-(2)
   in-tree: identify the source harness's state notion with L70's
   extension states (the cell tables already match exactly) — likely
   cheaper than porting the harness.
2. Port or re-run the source harness so clauses (1)-(2) become in-tree
   verified rather than adopted.
3. Seek independent fresh-context verification: the row files at tier 0
   and L234's calibration face reads it.
