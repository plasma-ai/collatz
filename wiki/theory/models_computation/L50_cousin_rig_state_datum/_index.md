---
name: theory/models_computation/L50_cousin_rig_state_datum
desc: |
  L50 (the cousin-rig state datum): the saturation caps
  ord_{2^j}(m) 2^j agree across the three cousin rigs at every
  j >= 1 except j = 2, where (5,+1) separates (8 vs 4), proved for
  every j from ord_{2^j}(3) = ord_{2^j}(5) = 2^{j-2} (j >= 3).
  Open, not proved in this tree (author-recorded machine data):
  the (3,+1) vs (3,-1) reachable-state count identity at
  l = 1..24 and the twelve off-by-1 refinement cells. Map: cousin
  rigs T_{m,b}.
tags: []
sources: []
id: L50
statement: |
  Setting (the cousin-rig state harness): the cousin rigs are the
  maps T_{m,b} of the shortcut shape
  x -> x/2 for even x, (m x + b)/2 for odd x, instantiated at
  (m, b) in {(3, +1), (3, -1), (5, +1)}; the level-l state machine
  reads states mod 2^l, and the UNREDUCED REACHABLE-STATE COUNT at
  level l counts the states reachable in that machine before
  saturation, per the harness's recorded definitions. (3)
  SATURATION CAPS: the caps ord_{2^j}(m) 2^j agree across all
  three rigs at every j >= 1 except j = 2, where the cap is 8 for
  m = 3 against 4 for m = 5 (ord_4(3) = 2, ord_4(5) = 1) -- the
  (5,+1) separation; explicitly ord_{2^j}(3) = ord_{2^j}(5) =
  2^{j-2} for j >= 3 and both orders are 1 at j = 1. OPEN (not
  proved in this tree; author-recorded machine data of a state
  harness not held here): (1) the exact unreduced reachable-state
  counts are IDENTICAL for (3,+1) vs (3,-1) at EVERY l = 1..24;
  (2) the mod-2^j refinements agree EXCEPT exactly twelve
  transient off-by-1 cells -- (1,1), (2,2), (2,3), (3,2), (3,3),
  (4,4), (5,4), (6,4), (8,5), (9,5), (16,6), (17,6) -- all in
  pre-saturation tails, with more expected at j = 7, 8 beyond the
  l = 24 horizon, so NO "identical for l >= L0" form holds. [map:
  cousin rigs T_{m,b} as above; state-count definitions per the
  harness, named in the body]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T12:35:00Z
updated: 2026-10-07T22:08:35Z
---

# theory/models_computation/L50_cousin_rig_state_datum

[[theory/models_computation/_index|..]]

[[theory/models_computation/L50_cousin_rig_state_datum/_proof|_proof]]: Proof of L50 clause (3), the saturation caps, for every j >= 1:
the 2-adic lifting-the-exponent facts v2(3^N - 1) and
v2(5^N - 1) by induction on v2(N), the orders ord_{2^j}(3) and
ord_{2^j}(5) they give, and the caps. Clauses (1)-(2) are the
statement's open part and are not proved here.

[[theory/models_computation/L50_cousin_rig_state_datum/evidence/_index|evidence/]]: Machine evidence for L50 (3): the multiplicative orders
ord_{2^j}(3), ord_{2^j}(5) and the saturation caps
ord_{2^j}(m) 2^j computed exactly for j = 1..24 -- agreement at
every j except the exact j = 2 separation (8 vs 4).

***

**Significance.** This is the cell geography that the wall's
point-datum claim
[[theory/wall/chains/L234_wall_datum_point/_index|L234]] reads on its
calibration face (the first-cell law l = ord_{2^j}(3) and the
sigma-phase closed form read this data in point coordinates); it is
filed so that read has a filed target. The first-cell law's depths
ord_{2^j}(3) are clause (3), proved; the cell positions they are
matched against are clause (2), in the statement's open part. The
datum's recorded content in clauses (1)-(2) is a sign-comparison
fact: the (3,+1)/(3,-1) state geography is identical at every
committed level, with the deviation localized to twelve named
transient cells -- the kind of exact sign-blindness
record the wall program prices instrument classes against.

**Statement notes (fidelity).** The unreduced-count and
refinement-cell clauses (1)-(2) are exact outputs of the cousin-rig
state harness's sampling code, recorded as machine data with the
harness named as their definition source; the harness is not held
in this repository and the clauses are not re-run here. The
pairing law that would explain all twelve cells lives as
[[theory/models_computation/L70_negation_pairing_law/_index|L70, which
proves the same-shaped law for the T-form extension-state machine —
count identity at every l, deviation localized to exactly the same
twelve listed m = 3 cells]]; consuming it to discharge clauses
(1)-(2) would additionally need the harness's state notion
identified with L70's, an open promotion move not made by this
filing.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the sign-comparison record this datum files: the
cousin-rig state geography the wall program reads for calibration]].

**How to verify.** Clause (3) is elementary arithmetic:
`evidence/main.py` computes ord_{2^j}(3) and ord_{2^j}(5) by
direct exact iteration for j = 1..24, forms the caps
ord_{2^j}(m) 2^j, and checks agreement at every j != 2 plus the
exact j = 2 values (8 vs 4); exit 0 = green, instant. The proof
for every j is on [_proof.md](_proof.md). Clauses (1)-(2) would be
verified by re-running the state harness against its data, neither
of which is held here -- the promotion path, not claimed here.

**Standing.** Clause (3) is proved in [_proof.md](_proof.md):
v2(3^N - 1) = 1 for N odd and 2 + v2(N) for N even, and
v2(5^N - 1) = 2 + v2(N) for every N >= 1 (both by the factorization
a^{2M} - 1 = (a^M - 1)(a^M + 1) and induction on v2(N)), so
ord_{2^j}(5) = 2^{j-2} for j >= 2, ord_{2^j}(3) = 2^{j-2} for
j >= 3 and ord_4(3) = 2; the caps ord_{2^j}(m) 2^j are therefore 2
at j = 1, 8 against 4 at j = 2 and 2^{2j-2} for j >= 3, which is
clause (3); evidence/main.py checks the orders and caps exactly for
j = 1..24. Clauses (1)-(2) are exact outputs of the cousin-rig state
harness, recorded as machine data with the harness as their
definition source; the harness and its data are not held in this
repository and the clauses are not re-run here, so they stand in the
statement's OPEN part, not as conclusions. L70 proves the
same-shaped law for its own extension-state machine; consuming it
for (1)-(2) needs the harness's state notion identified with L70's,
the open promotion move the Roadmap names. Recorded by the filing
author (tier 0). The statement text was reworded to remove
predecessor identifiers and stale standing glosses; its mathematical
content is unchanged (the text before rewording is the one this path
held on 2026-09-17; that text is not retained). On 2026-10-07 the
statement's map clause was corrected from the full-extraction form
x -> (m x + b)/2^{v_2(m x + b)} on odd x to the shortcut form
x -> x/2 for even x, (m x + b)/2 for odd x, the map that "shortcut
shape" and T_{m,b} name across the cousin-rig cards (L47, L70), whose
extension states saturate at the cap ord_{2^j}(m) 2^j of clause (3)
(L69 Theorem 2, at m = 3) and reproduce the twelve m = 3 cells of
clause (2) (L70 statement (IV) and its evidence). On 2026-10-07 the
statement was re-scoped to what the tree proves, clause (3), moving
(1)-(2) to its open part. Consumer: L234's calibration face.

## Roadmap

- [x] Clause (3) proved for every j >= 1 in [_proof.md](_proof.md)
  from the 2-adic lifting-the-exponent facts for 3 and 5, and
  checked exactly in-tree for j = 1..24: the saturation caps
  ord_{2^j}(m) 2^j agree at every j except the exact j = 2
  separation (8 vs 4); evidence green.
- [x] Clauses (1)-(2) held as the statement's open part, recorded as
  machine data with the state harness named as their definition
  source (author-recorded; the harness is not held here).
- [ ] Recovery of clauses (1)-(2), open: identify the state harness's
  state notion with L70's extension states, or re-run the state
  harness against its data (neither the harness nor its data is
  held here).

**Next:**

1. Consume
   [[theory/models_computation/L70_negation_pairing_law/_index|L70's count
   identity and deviation law]] toward discharging clauses (1)-(2)
   in-tree: identify the state harness's state notion with L70's
   extension states (the cell tables already match exactly) — likely
   cheaper than porting the harness.
2. Port or re-run the state harness so clauses (1)-(2) become in-tree
   verified rather than author-recorded.
3. Seek independent fresh-context verification of clause (3) and its
   proof page: L234's calibration face reads its orders.
