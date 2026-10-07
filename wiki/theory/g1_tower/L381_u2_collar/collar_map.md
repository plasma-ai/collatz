---
name: theory/g1_tower/L381_u2_collar/collar_map
desc: |
  The assembled u != 1 collar: the kill list K1-K5 and the finite
  computations FC1-FC5, the certified quality tables (exact-scan
  kappa_u and the BD staircase), the dual-completion pinch, the
  transcendence-free boundary map in all three directions, the
  collapse accounting against the three-log comparator, and the
  record honesty (verification history, the not-honored source
  record, engineering debts).
tags: []
sources: []
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T20:20:36Z
---

# theory/g1_tower/L381_u2_collar/collar_map

[[theory/g1_tower/L381_u2_collar/_index|..]]

***

## 1. The kill list and the finite computations

An anchor pair on a positive T-orbit with window floor 2^F carries
parameters (O, E, a, b, s). The collar kills it if ANY of:

- K1 (revisit collapse): its window contains an equal-mantissa
  sub-window with O E < 2^F ln2/57 below the fence — any lag return
  is a u = 1 pair with the composite totals, killed by
  [[theory/g1_tower/L376_no_u1_return_pw/_index|L376]] verbatim (the
  dictionary never looks at interior anchors). Consequence: on any
  segment with values >= 2^F the mantissa sequence is injective
  while the composite window stays below L376's hyperbola.
- K2 (resonant transport): u = 3^k and |O - k| E < 2^F ln2/57 below
  the fence; O = k dies at E < 2^F ln2 outright (_proof.md sec 7.1).
- K3 (integrality): E (3^O a + 1) <= 2^F — any ratio, no fence
  (_proof.md sec 7.2); reach logarithmic in the floor.
- K4 (per-ratio fenced tables): u non-3-smooth of height <= 33 and
  kappa_u O E < 2^F ln2, with kappa_u read from the certified
  tables (sec 2) — exact-scan through Q = 10^6, BD staircase
  through Q = 10^105.
- K5 (universal off-fiber kill): any ratio, any height, O < q_217,
  O outside EXC(beta_u), at Y >= 114 O E/ln2 (_proof.md sec 4). K5 is
  the coverage layer; K4 is the sharpening layer inside the census.

The finite computations the face reduces to: FC1 the certified CF
quotients of L3 (consumed from L376; re-derived by the evidence
here); FC2 the per-ratio certified fenced tables delta_u(Q) /
kappa_u(Q) for the height <= 33 census (226 ratios, Q = 10^6);
FC3 the Baker-Davenport amplification of FC2's fences to
Q = 10^105 per ratio (_proof.md sec 6; re-derived by the evidence);
FC4 nothing — K3 is computation-free; FC5 the per-pair
exceptionality decision — one certified bracket computation of
O ||O L3 - beta_u|| against 1/114.

## 2. The certified quality tables

Exact-scan (fence Q = 10^6, the 226-ratio census): kappa_u(Q) =
max over O <= Q of 1/(O ||O L3 - beta_u||) has median 43.3 and
maximum ~1.39e3 (champion u = 17/23 at O = 174,566) — the u != 1
quality constants are the same order as the u = 1 constant 57 at
the same fence (median below it, worst case +4.6 bits), and their
growth across three decades of fence is slow. These exact-scan
figures are the source record's; the per-ratio tables are not
retained here and the evidence does not re-derive them (sec 6,
engineering debts), so K4's exact-scan leg is recorded, not
re-certified, in this tree. The BD staircase
(_proof.md sec 6) lifts the per-ratio fence to Q = 10^105 at
per-decade quality: worst-decade kappa_eff per ratio ranges from
~1.2e3 through a median near 5.8e3 up to ~1.1e6 (the tail sits
downstream of the census's longest dlog-coincidence run) — +4.3 to
+14.2 bits over the u = 1 constant, per decade, never worse. The
boundedness of the per-(ratio, level) functional as the fence
grows is exactly as open as quotient boundedness of L3 — the same
epistemic grade, computable to any depth, unprovable
asymptotically without inhomogeneous-Baker-class input. Measured
null: the dlog-coincidence census over the (ratio, level) cells
shows no excess over the iid-uniform expectation.

## 3. The dual-completion pinch

The Archimedean half: THEOREM PS (_proof.md sec 7.4) separates every
anchor pair's mantissa phase from the integers at Dirichlet
quality below the fence; the signed refinement places the phase
increment on the upper side of the rotation increment O L3 (mod 1)
by exactly the harmonic dust (the anchor phase sequence is a
rotation orbit with one-sided, floored drift); LEMMA Q quantizes
the drift at > 1/(114 O) above the K5 floor. THEOREM BM collapses
the bounded-mantissa branch to u = 1 by pigeonhole, with the
revisit-gap law N > 2^{F/2 - 2.18} — the three-log comparator is
unnecessary for the face read. The 2-adic half: LEMMA LOCK (_proof.md
sec 5) — in the regime 2 E m_B <= X_f the carry has a prescribed
2-adic address and a forced Archimedean size, and exactly one
integer satisfies both, so deep arrivals have zero carry freedom.

The residual is pinched from both completions. The source
program's hand-off sentence — that any lemma forcing recurring
presentation of one of four named configurations closes the face
at Dirichlet cost — carries a recorded scope caveat from its own
verification pass (a wording overstatement, no theorem or gated
check touched); the caveat travels with any consumption of that
sentence, and nothing in this subtree consumes it.

## 4. The transcendence-free boundary, mapped

- O-direction: the fence argument SURVIVES, computed. Per ratio,
  finitely many certified values ||q_k beta_u|| on the L3
  convergent ladder amplify (_proof.md sec 6) into floors for all
  O <= q_{k+1}/4 — the same exponential-fence-per-linear-computation
  shape as the homogeneous law, executed through
  10^105 for the census.
- Height-direction: the fence argument DIES structurally, and PW-2 localizes the
  loss. THEOREM B (_proof.md sec 7.6) manufactures near-resonant ratios at every
  height scale, so no height-uniform exception-free floor exists; PW-2 restores
  the fence at every height off a fiber of at most one scale per CF level. The
  wall is "every O is SOME ratio's exceptional scale," and the needed orbit-side
  input is a cap on ratios pinned to their own scales — see
  [[research/g1_tower/u2_collar_l381/doors/height_uniform_fence/_index|doors/height_uniform_fence]]
  and
  [[research/g1_tower/u2_collar_l381/doors/fiber_threading/_index|doors/fiber_threading]].
- E-direction: unchanged from u = 1 — the above-hyperbola
  (large-E) escape is inherited verbatim by every clause (all
  kills go through Lambda <= E/(X_f + 1)).

## 5. Collapse accounting

At u = 1 the fenced clause beat a polynomial instrument (the
depth-law route) by a factor ~6.4 in the threshold exponent. At
u != 1 there is no intermediate polynomial-class instrument; the
recorded alternative is the three-log (Matveev-class) table with
thresholds around 2^(3.71e12) (3.71e12 bits) at ratio height 3 and
N = 10^6, degrading linearly in mantissa bits. The collar's
benchmark thresholds at O = E = 10^6 are 46.2 bits (3-power
ratios, exact transport) and 47.2 bits (K5, any ratio off-fiber) —
a collapse factor ~8e10 in the threshold exponent, and K5's
threshold is uniform in height, so the factor grows unboundedly
with height. Reach at scale (BD-certified, all 226 census ratios):
kill lines of 339-344 bits at O = E = 10^50 and 672-679 bits at
O = E = 10^100 — scales at which no prior instrument of any class
priced a u != 1 pair.

## 6. Record and honesty

- Every clause consumes carry positivity (Lambda > 0, the plus
  side) and value floors; nothing is sign-blind. PW-2 itself is
  sign-blind approximation arithmetic, consumed only through the
  signed, value-read chain. On the 3n-1 twin in its own germ
  (y = x - 1) the ledger subtracts and the side flips; the
  realized twin cycles sit at floors ~2^5, far below every
  threshold quoted.
- The polynomial-quantum ceiling is inherited: every clause yields
  polynomial rate laws under value floors, never a zero law;
  nothing here forbids fiber-threading orbits.
- Every "zero violations" line in the evidence is a fence datum on
  the stated battery (convergent-orbit prefixes and engineered
  members — no divergent orbit exists to sample), never a
  non-existence claim.
- Verification history of the earlier record: refutation-charged
  fresh-context passes, all CONFIRMED (one
  scope caveat, sec 3 above), followed by an additional independent
  fresh-context pass at full re-run depth, also CONFIRMED — with
  the recorded consumption reminder that K5 must be read with its
  standing hypotheses (E >= 1, O < q_217, O outside EXC(beta_u)),
  which this claim's statement carries explicitly. Concurrent
  cross-implementation number matches were never counted as
  independent verification by the source records, and are not
  counted so here.
- One source machine record was NOT
  HONORED: its main harness output was zero bytes and one script
  carried no transcript. Its unique content is consumed nowhere on
  this branch; the one item it hosted that survives (the witness
  family behind the height-direction wall) is carried only through
  the independently corroborated form (THEOREM B, proved in full
  on [[theory/g1_tower/L381_u2_collar/_proof|_proof]]).
- Engineering debts recorded by the earlier record and inherited
  as open engineering (not as gaps in any proof here): fiber
  enumeration beyond CF level 12 (levels 1..12 are exhausted by
  the evidence scan; beyond, LEMMA SEP rests on its proof plus
  per-pair FC5 decisions), and the no-floats port of the source's
  exact-scan delta tables (the evidence here is float-free at
  every load-bearing decision).
