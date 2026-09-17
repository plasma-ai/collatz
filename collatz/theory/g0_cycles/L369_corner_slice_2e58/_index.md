---
name: theory/g0_cycles/L369_corner_slice_2e58
desc: |
  L369 (corner-cell bottom slice): no cycle of the shortcut map with
  exactly K = 205632218873398596256 odd steps and A =
  325919355854421968365 halvings (the m = 92 corner cell) has its
  minimum in (T', T' + 2^58], T' = (3^K - 2^K)/(2^A - 3^K) the cell
  floor. Certified integer census of 1,042,488,102 candidates, zero
  survivors, exact whole-slice accounting; unconditional at the
  cell, m-free. The 2^60 analog is NOT asserted. Proved; map:
  shortcut T.
tags: []
sources: []
id: L369
statement: |
  Map convention: the shortcut map T(x) = x/2 (x even), (3x+1)/2
  (x odd); equivalently, on odd x, the odd map
  x -> (3x+1)/2^{v_2(3x+1)} whose letters are the 2-adic exponents.
  Corner cell: K = 205632218873398596256 odd steps and
  A = 325919355854421968365 total halvings (the pair (q_43, p_43) of
  continued-fraction convergents of log2 3), with
  Delta = 2^A - 3^K > 0 and cell floor
  T' = (3^K - 2^K)/Delta. THEOREM: no cycle of the shortcut map with
  exactly K odd steps and A halvings has its minimum in
  (T', T' + 2^58]. Every odd integer of the slice is accounted
  exactly: it either fails the floor-adic congruence forced on cycle
  minima near the floor, or belongs to the certified census of
  1,042,488,102 first-order candidates, each excluded by an
  exact-integer DIP or BUDGET certificate (zero survivors). The
  statement is unconditional at the cell and m-free; the analogous
  exclusion at 2^60 is NOT asserted. [map: shortcut T]
status: proved
tier: 1
depends_on: [L2]
created: 2026-07-23T18:05:00Z
updated: 2026-09-17T08:16:47Z
---

# theory/g0_cycles/L369_corner_slice_2e58

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L369_corner_slice_2e58/_proof|_proof]]: Proof of L369: the crossing-time expansion of the cycle equation
at the corner cell, the ones-run lemma, the floor-adic pinch, the
per-zero-run candidate superset with exact whole-slice accounting,
the DIP and BUDGET kill certificates and their soundness, the
certified integer constants, and the census record that closes the
slice; controls and the 2^60 boundary.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/_index|evidence/]]: Machine evidence for L369: certified integer constants (the floor,
floor(T' 2^220) bit-for-bit, 200 tie-audited band edges), the
candidate census on two independent enumeration geometries with
exact whole-slice accounting, complete DIP/BUDGET kill runs at
2^50 and 2^54, and the positive and mutation controls. The bounded
scanner (2^50, 2^54), its complete h55 input record (2^55) and the
symbolic partitions of all three slices are author-recorded
products inside the held 2^58 exclusion.

***

**Significance.** The corner cell (K, A) is the unique exponent pair
that survives the m = 92 width test (L228) inside the Cor-5
population (L227): every other candidate pair is excluded outright,
and the m = 92 window question (L229, L230) reduces to whether a
cycle can live at this single cell. This claim clears the bottom
2^58 of the cell's habitable window by machine-certified integer
arithmetic: a cycle minimum would have to sit higher than 2^58 above
the cell floor. The mechanism is the floor-adic pinch — real
closeness to the floor forces 2-adic closeness to -1 — which turns
the bottom slice into a countable census of congruence classes, each
killable by a one-sided integer certificate. The result is
unconditional at the cell: it consumes only
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's cycle
equation]], not the floor hypotheses C2/C7/C8 that condition the
surrounding window story.

**Conventions.** Two floors appear in the literature of this cell:
the analytic T = 1/(e^Lambda - 1), Lambda = A ln 2 - K ln 3, and the
rational T' = (3^K - 2^K)/Delta = T (1 - (2/3)^K). The crossing-time
identity underlying every certificate is exact only with T'; the two
differ by relative (2/3)^K < 2^-1000, far below every margin in
play, and share the integer floor 11235001691093021257301. The
statement and all certificates here use T'. (The reconciliation of
the two conventions across the corpus is the subject of L371, the
T = F repair.)

**How to verify.** Run `evidence/main.py` (~0.2 s; `--full` adds a
complete smaller-slice kill run, ~10 s). It rebuilds every consumed
constant from scratch by directed-rounding integer series — the
floor, the working constant floor(T' 2^220) bit-for-bit (89 digits),
and the 200 band edges with their no-tie audits — then recomputes
the candidate census on two independent enumeration geometries
(per-band and per-zero-run), checks the whole-slice accounting
identity at every rung, re-kills the full 2^50 and (with `--full`)
2^54 slices with the exact DIP/BUDGET certificates, and runs the
positive and mutation controls.
[[theory/g0_cycles/L369_corner_slice_2e58/_proof|_proof]]
gives the complete soundness chain.
The retained
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/_index|bounded
compiled scanner and separately implemented checker]] also provide complete
witness pairs for the 2^50 and 2^54 slices, and the
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/_index|complete
h55 input record retains an exact DIP/BUDGET witness for each of the
3,841,302 candidates of the 2^55 slice]] (15 DIP, 3,841,287 BUDGET, zero
survivors, maximum depth 177), replayed by its own `main.py` in about a
minute. Their replay validates every candidate certificate and the
whole-slice partition; these author checks neither replay the 2^58 machine
record nor enlarge the claim, and the 2^55 slice already lies inside it.


The retained
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/_index|symbolic finite-prefix producer and separate checker]]
also partition the complete 2^50, 2^54 and 2^55 odd slices into exact PINCH
supports and uniform DIP/BUDGET cylinders. The separate checker returns
`ACCEPT COMPLETE` with exit 0 and residual occupancy zero for each of the
three manifests; 161, 37,027 and 122,317 certificate objects represent 332,
581,384 and 3,841,302 retained candidate witnesses respectively; the 2^55
manifest is bound to the h55 input record above, which the checker replays
in full. This is object compression, not a saving in the stored bytes of the
delivered formats. These author-recorded products use the soundness in proof
sections 3--5 and the shared numerical derivation; they do not replay the
2^58 kill record, enlarge the exclusion, consume conditional ALPHA
annotations, or change L369's tier.

**Standing.** Proved at the stated slice. The kill labels
(DIP vs BUDGET) are certificates, not canonical: a candidate may
admit both, and which fires first is engine-order dependent — the
census totals and the empty survivor set are the invariants. The
2^60 slice has a certified census (47,934,314,122 candidates) but
its kill run is incomplete. The source reports a contiguous gap of
1,073,741,855 integers, but the retained material supplies neither its exact
endpoints and inclusion convention nor checked coverage of the purported
remainder. Nothing is asserted at 2^60 (see the
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|rung_2e60]]
door). Clearing the cell's entire habitable window would close
m = 92 under the hypotheses of L230's window reduction; the
[[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/_index|full_window]]
door records the scale gap.
Holding at tier 1: an independent fresh-context refutation review --
every consumed constant rebuilt bit-for-bit by a different algorithm,
the census recounted exactly at three rungs with independent code, the
2^50 slice re-killed by an independent exact-Fraction engine with exact
match, and small-cell ground-truth legs -- failed to refute the claim.
The tier stands on that live re-certification perimeter; the 2^58 kill
record itself (1,042,488,102 candidates, zero survivors, max depth 251)
is a pinned machine record, re-derived in discipline but not
re-executed, and the page's boundary language keeps 2^60 unpromoted. No
record of that verification (revision, scope, verdict) is retained in this
repository; the tier rests on this card's assertion until a record is filed
under `evidence/verify/` or the tier is revised.

**Provenance note.** The old corpus's registry row L361 (the floor-adic
pinch mechanism) is absorbed by this page's content; the old id is
retired, not refiled.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the exclusion front at the corner cell itself: the
certified integer census clearing the bottom 2^58 of the one
window the W92* crown leaves open]].

## Roadmap

- [ ] Complete the 2^60 exclusion with exact coverage beyond L369:
  [[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/_index|the rung
  page records the missing completion inputs]].
- [ ] Clear the cell through the closing ceiling, retaining the window
  hypotheses needed for an m = 92 conclusion:
  [[research/g0_cycles/corner_slice_2e58_l369/doors/full_window/_index|the full
  window page records the finite-count and mechanism obligations]].

**Next:**

1. The 2^60 certificates and constants transfer, but finishing only the
   reported gap requires its exact endpoints and checked remainder records.
   Without them, complete certificates must cover the 46,891,826,020
   candidates above the held slice. The roughly 46-fold whole-rung census
   ratio is not a measured runtime or a price for that unidentified gap.
2. The full-window door compares finite-cylinder computation with mechanisms
   using more of the closure equation. L620's provisional Haar alpha-test
   probabilities do not by themselves give a finite band's firing count;
   the threshold event and endpoint accounting remain essential. Route (ii)'s
   crossing-language sector is reduced to the moving-conductor decay
   obligation recorded on the corner_window door's
   moving_cofactor_saturation_wall and universal_crossing_collision
   pages.

## Research

Approaches and exploratory work concerning L369 are collected in
[[research/g0_cycles/corner_slice_2e58_l369/_index|its research collection]].
