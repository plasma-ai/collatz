---
name: theory/g1_tower/L377_u1_residual_collapse
desc: |
  L377 (the u = 1 residual collapse): LEMMA TOWER + LEMMA E-CEIL
  give THEOREM SQ — an N-free, E-free O^2 kill emptying the
  above-hyperbola region for O <= ~2^{F/2}/11.4165 at floor 2^F
  (4,256,284,534 at 2^71); LEMMA Q quantizes the drift
  and gives THEOREM GU, the unconditional per-O law with certified
  censuses: at 2^71 the residual below O = 10^12 is 485 explicit
  rows (178 free + 307 depth-taxed); at 2^88, zero rows. Pure
  integer, no transcendence input. Proved; map: T.
tags: []
sources: []
id: L377
statement: |
  Anchor convention on the shortcut map T as on L376; A -> B a
  u = 1 mantissa-return anchor pair, O odd steps, E even steps,
  every segment value >= X_f >= 1; L3 = log2(3),
  c = ceil(O L3), gamma(O) = c - O L3, and 2^{N'} = 3^O P the exact
  telescoped identity with s = N' - c. LEMMA TOWER: an anchor's
  depth forces its first d_A steps odd, so O >= d_A and (with the
  ledger E = (c - O) + s + (d_A - d_B)) E <= c + s - 1 (LEMMA
  E-CEIL). LEMMA Q (quantization): s >= 0, so
  Lambda = ln2 (gamma(O) + s). THEOREM NO-U1-RETURN-SQ: for
  O <= Q_57, X_f + 1 < 57 O (O ln3 - ln2)/(ln2)^2 + 1/ln2 — an
  N-free, E-free O^2 kill: at value floor 2^F it empties the
  above-hyperbola region for every O <= O*(F) ~ 2^{F/2}/11.4165
  (O*(71) = 4,256,284,534 exactly), and the GU census rows are the
  surviving population above that threshold. THEOREM
  NO-U1-RETURN-GU: always
  ln2 (gamma(O) + s) <= E ln(1 + 1/(X_f+1)); whenever
  ln2 > (O L3 + 1) ln(1 + 1/(X_f+1)) (forcing s = 0) the pair can
  exist only if gamma(O) ln2 <= (c - 1) ln(1 + 1/(X_f+1)) — one
  exact integer computation per O decides, no fence, no
  transcendence input. Censuses: at floor 2^32 the survivors below
  O = 10^6 are 271 rows; at 2^40 below 10^7, 107 rows; at 2^71
  below 10^12, 485 rows (178 free with E_min <= E_nat = c - O, 307
  depth-taxed forcing start depth d_A > E_min - E_nat, i.e.
  x_0 >= 2^{1+tax}); at 2^88 below 10^12, ZERO rows: on any
  positive T-orbit staying >= 2^88 there is no u = 1 mantissa
  return with O <= 10^12, no other hypothesis. Companions: LEMMA R
  (independent even-run-collapse E-ceiling), LEMMA PW-Q / THEOREM
  NO-U1-RETURN-X (slot-exact form, benchmark kill 2^47 -> 2^44),
  LEMMA LD (the exact depth identity
  E = (L3 - 1) O + Lambda/ln2 + (d_A - d_B)). [map: T]
status: proved
tier: 0
depends_on: [L376]
created: 2026-07-23T20:48:00Z
updated: 2026-10-07T22:39:36Z
---

# theory/g1_tower/L377_u1_residual_collapse

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L377_u1_residual_collapse/_proof|_proof]]: Proof of L377 (the u = 1 residual collapse): LEMMA TOWER (anchor
depth forces odd steps), LEMMA Q (drift quantization), the exact
depth ledger and E-ceiling, THEOREM SQ (the N-free, E-free O^2
kill below the fence) and THEOREM GU (the unconditional per-O
law), with the envelope reductions showing every earlier
instrument of the lane is a specialization.

[[theory/g1_tower/L377_u1_residual_collapse/census|census]]: The GU censuses of L377: the per-O criterion, the survivor tables
at floors 2^32/2^40/2^71/2^88, the free/depth-taxed split with the
worked ten-billion-bit example, the climb toll, and what warrant
each table carries.

[[theory/g1_tower/L377_u1_residual_collapse/evidence/_index|evidence/]]: Machine evidence for L377: tower/quantization/ledger lemmas and
the GU display validated on real T-orbit windows, the SQ constant
bracket, the 2^88 zero census as a certified inequality, the
exhaustive 2^32 and 2^40 censuses (271 and 107 rows), and the 2^71
extremal rows verified exactly.

***

**Significance.** [[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]
closed the below-hyperbola region and named its own residual: a
mantissa return with enormous even count escapes every fixed value
floor, and nothing in the windowed instrument forbids it. This claim
collapses that residual. The tower lemma converts anchor depth into
forced odd steps — 2-adic depth at the segment head IS a forced odd
run in the parity word — which caps the even budget (LEMMA E-CEIL)
and empties the above-hyperbola region at O^2 cost up to the
threshold O*(F) ~ 2^{F/2}/11.4165 (THEOREM SQ) — an O-threshold,
not a blanket kill. LEMMA Q then quantizes the drift onto the
lattice ln2 (gamma(O) + Z_{>=0}), so the below-fence residual stops
being a region and becomes a finite integer enumeration: one exact
computation per O decides (THEOREM GU), and the census at the
practical floors is explicit — 485 rows at 2^71 below O = 10^12,
zero at 2^88. No transcendence input anywhere in SQ/GU: the collapse
is pure integer. The per-O instrument is dramatically sharper than
every uniform clause (the unconditional per-O kill line at O = 10^6
is 2^22.13, against 2^46.89 for the O^2 envelope and 2^47 for the
windowed benchmark — the uniform clauses pay ~25 bits for covering
every O with one constant). What survives is stated exactly by the
successor charge: the doors of this claim (free resonances,
depth-taxed rows, giant O) plus the u != 1 face (every mantissa ratio
other than 1, including u < 1) and (t1) on
[[theory/g1_tower/L381_u2_collar/_index|L381]].

**Pages.** [_proof.md](_proof.md) carries the three lemmas with
self-contained proofs, both theorems, and the envelope reductions
(every earlier instrument of the lane is an envelope of GU).
[census.md](census.md) carries the census method, the tables, the
free/depth-taxed split with the worked example, and the climb toll.

**Doors.** The successor charge, one door per object:
[[research/g1_tower/u1_residual_collapse_l377/doors/s1_free_resonances/_index|s1_free_resonances]]
(open — dwell rigidity at one exact target per free row),
[[research/g1_tower/u1_residual_collapse_l377/doors/s2_depth_taxed/_index|s2_depth_taxed]]
(open — reachability of forced-depth anchors),
[[research/g1_tower/u1_residual_collapse_l377/doors/s3_giant_o/_index|s3_giant_o]] (open
— O beyond the census cutoff; the exponent-2 Dirichlet quality is the honest
wall), and
[[research/g1_tower/u1_residual_collapse_l377/doors/road5_gate/_index|road5_gate]]
(dormant — the reopening record of the funded gate this claim and L376
discharged in substance).

**How to verify.** The proofs are elementary; the load is the
censuses. `evidence/main.py` re-proves the machine-checkable steps:
LEMMA TOWER, LEMMA Q, the ledger, and the GU inequality validated
end-to-end on mantissa-return windows harvested from real T-orbits
(slack histogram concentrated on s in {0, 1}); the SQ constant
57 ln3/(ln2)^2 = 130.34 bracketed; the 2^88 zero census PROVED for
all O <= 10^12 by chaining the L376 fence floor
gamma(O) > 1/(57 O) against the threshold (a one-line certified
inequality — the kill extends to O <= 1.54e12); the 2^32 census
recomputed exhaustively (271 rows below 10^6) and the 2^40 census
in full mode (107 rows below 10^7, of which 52 are multiples of
q_13 = 190537); two 2^71 rows spot-verified exactly (the recorded
minimal survivor O = 72,057,431,991 passes the survivor condition,
and the worked depth-taxed example carries its tax of 10,960,349,601
bits). Exact integer and Fraction arithmetic throughout.

**Current standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), re-derived for this corpus and
machine-checked at the bounds the evidence states. The 271-row and
107-row censuses and the 2^88 zero census are re-derived on this
tree (the zero census upgraded from a sweep result to a certified
inequality); the 485-row census at 2^71 was triple-implemented and
cross-matched row-for-row in the earlier record from independent
lattice bases and is carried here with exact spot verification of
two of its rows — history plus spot warrant, not a fresh
exhaustive re-derivation. In the earlier record the claim survived
repeated independent refutation-charged verification — the decisive
censuses reproduced by multiple further independent implementations,
a pre-registered hostile pass on SQ (44/44), and a full re-derivation
of every lemma and both theorems by hand — all confirmed, none of it
registry-sense commissioned verification, and none of it load-bearing
here: the warrant is this tree's proofs and evidence, which is author
evidence, so the claim is author-recorded at tier 0; no report, grade
or verification record of an independent review of this claim is
retained in this repository.
The companion objects (LEMMA R, PW-Q/X, LD) were verified at
machine-re-run plus hand-proof depth and ride here as named
statements: their full per-line promotion is open work. The GU
criterion is necessary, not sufficient: census rows are NOT claimed
realizable — the sufficiency direction is exactly the
s1_free_resonances door. The u = 1 lane is not claimed closed.
The depth-tax congruence on [census.md](census.md) reads
x_0 congruent to -1 mod 2^{tax + 1} (corrected 2026-10-07 from
mod 2^{tax + 2}); the statement's x_0 >= 2^{1+tax} is unaffected.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim inside the return-side collapse: the residual half of the u = 1
kill, whose SQ/GU instruments join the gate leg in the
square-root-of-height cost law]].

## Roadmap

- [x] Proved, author-recorded at tier 0: the three lemmas and both
  theorems re-derived; the 2^32 and 2^40 censuses recomputed
  exhaustively, the 2^88 zero census upgraded to a certified inequality
  (kill extends to O <= 1.54e12).
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  paths and date, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the earlier passes this card recounts as history left none.
- [x] The 485-row census at 2^71 is carried on source-program
  triple implementation plus exact spot verification of two of its
  rows — history plus spot warrant, not a fresh exhaustive
  re-derivation.
- [ ]
  [[research/g1_tower/u1_residual_collapse_l377/doors/s1_free_resonances/_index|s1_free_resonances]]
  — dwell rigidity at one exact quantized target per free row (178 rows at
  2^71); GU is necessity only, realizability unclaimed.
- [ ]
  [[research/g1_tower/u1_residual_collapse_l377/doors/s2_depth_taxed/_index|s2_depth_taxed]]
  — reachability of forced-depth anchors (307 rows, taxes up to ~O bits).
- [ ] [[research/g1_tower/u1_residual_collapse_l377/doors/s3_giant_o/_index|s3_giant_o]]
  — O beyond the census cutoff; the exponent-2 Dirichlet quality is
  the honest wall.
- [ ] Full per-line promotion of the companion objects (LEMMA R,
  PW-Q/X, LD), which ride as named statements.

**Next:**

1. s1: per-row finite Diophantine attack on the exact dwell target,
   starting at the minimal survivor O = 72,057,431,991 — the
   instrument must read T-orbit structure, not just heights.
2. s2: price the reachability of the forced deep anchors (what feeds
   arrivals at depth d grows like 2^d; the required depths are ~O).
3. Promote LEMMA R, PW-Q/X, and LD to per-line warrant — cheap, and
   they already ride as consumed named statements.
4. s3 only through a genuinely new uniform mechanism against large-O
   drift — an aperiodic-address war, not a constant hunt.

## Research

Approaches and exploratory work concerning L377 are collected in
[[research/g1_tower/u1_residual_collapse_l377/_index|its research collection]].
