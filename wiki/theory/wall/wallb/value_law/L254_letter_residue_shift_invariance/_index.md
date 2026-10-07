---
name: theory/wall/wallb/value_law/L254_letter_residue_shift_invariance
desc: |
  L254 (P1 letter-residue shift invariance): realized INTO-a walk
  words are unions of full per-letter residue classes mod
  D_r = ord_{q^r}(2) -- engine q^r | 2^{D_r} - 1 with an exactly
  tight r-1 downstream budget; D_r = 2 3^{r-1} at q = 3 derives the
  V-table period; the EQ comparison modulus is D_{r+1}; strip/tail
  decomposition of the equality locus; c = +1 collapse: the
  first-fail killer stabilizes at the u = 5 gate, discount 4.
  Proved; map: M_{q,c}.
tags: []
sources: []
id: L254
statement: |
  CONVENTIONS. M_{q,c}, INTO-a chains anchored at odd a with q not
  dividing a, letters, budgets E, rho from the margin identity, and
  census minima mu^a_c(r, E) as fixed on L253 and L243; WALK order
  lists letters anchor-outward (f_1 anchor-adjacent), ORBIT order
  source-to-anchor; displays say which. D_r = ord_{q^r}(2). THEOREM
  P1 (letter-residue shift invariance). For odd q >= 3, c = +-1,
  and any anchor a: if the walk word (f_1, ..., f_r) (f_j >= 1)
  realizes an INTO-a chain, then so does the word with f_j replaced
  by f_j + D_r, at ANY single position j, and by f_j - D_r whenever
  f_j > D_r. Hence the realized r-letter word set into a is a union
  of FULL per-letter residue classes mod D_r -- purely periodic, 2
  being a unit mod q^r -- and the realized cell set {(r, E)} is
  D_r-periodic in E beyond the width-r window E <= r D_r. The
  engine is the divisibility q^r | 2^{D_r} - 1 with an EXACTLY
  TIGHT downstream budget: the position-j value change is
  Delta_j = 2^{f_j} (2^{D_r} - 1) v_{j-1}/q, integral with
  q-valuation >= r - 1 (interior walk values are coprime to q -- a
  q-divisible value is a backward leaf), each downstream step
  consumes exactly one factor q (Delta_{i+1} = 2^{f_{i+1}}
  Delta_i / q), position j = 1 has exactly r - 1 downstream steps,
  and every Delta_i is even and positive, so integrality, oddness,
  and positivity survive downstream while upstream values are
  untouched. Tightness is two-sided: a +1 letter shift breaks
  integrality AT the shifted position (2c != c mod q), and a
  position-1 shift by D_{r-1} = ord_{q^{r-1}}(2) breaks EVERY
  depth-r word at its last downstream step whenever
  v_q(2^{D_{r-1}} - 1) = r - 1 exactly (so at q = 3, every r).
  P1 needs no ladder and holds at every odd q, loop-admitting or
  not, prime power or not. AT q = 3: D_r = 2 3^{r-1} exactly
  (v_3(2^{D_r} - 1) = r, lifting the exponent), and the
  letter-residue modulus DERIVES the observed period of the
  wr2-lane census tables in E -- structural inheritance, not
  observation. THE EQ COMPARISON MODULUS IS D_{r+1}: the equality
  locus EQ_c(r, .) of L243 compares rank-(r+1) objects, so its
  correct modulus is D_{r+1} = ord_{q^{r+1}}(2), one rank above
  the naive table period -- locating L243's periodicity honest
  negative (that probe tested D_r at rank-(r+1) objects); past the
  strip, in-window EQ agreement between cells E and E + D_{r+1} is
  TOTAL at r <= 2. STRIP/TAIL (q = 3, in-window; enumeration
  r <= 4, E <= 42, EQ scan source r <= 3, E <= 40): per (r, c),
  EQ_c(r, .) decomposes as an equality STRIP then a
  constant-FALSE TAIL: first-fail onsets E*(r, c) = 8, 7, 8 at
  c = +1 resp. 7, 9, 11 at c = -1 (r = 1, 2, 3); BOTH tails are
  constant FALSE in-window (any sign-split true-tail/false-tail
  reading is refuted by the scan), the r <= 2 tails cover at least
  D_{r+1}/2 consecutive realized cells (in-window refutation of
  any shorter-period non-constant tail), and r = 3 is probe-grade.
  The general-E claim -- EQ_c(r, .) eventually periodic with
  period dividing D_{r+1} -- is structural and OPEN: it needs
  optimal-word residue-pattern stability past the strip.
  STRIP-WIDTH LAW (q = 3, exact at r <= 5 from tables r <= 6,
  E <= 30): w_c(r) = E_firstfail - E_firstrealized = 6, 7, 8, 9,
  10 at c = -1 (= r + 5 in-fence) vs 6, 3, 2, 1, 1 at c = +1.
  Both closed-form extrapolations are REFUTED at depth 8 (the
  slack-frontier row L262): the c = -1 linearity stalls at 11, 11
  for r = 6, 7 and the c = +1 collapse floor rises back to 2 at
  r = 6, 7; the r <= 5 values are exact and independently
  confirmed there. COLLAPSE MECHANISM (c = +1, in-window theorem).
  At every first-fail source cell r <= 5 the census killer is a
  LOOP-FREE beater with entry letter e_u > s = 2 and STRICT
  undercut, and the killing anchor preimage STABILIZES at
  u = 5 = (2^4 - 1)/3, e_u = 4, for all r in {2, 3, 4, 5} (r = 1
  alone needs u = 85, e_u = 8); the beating u is UNIQUE at all
  five cells. First-fail table (E*, loop-free bid, ladder bid):
  r = 1: (8, 7, 259); r = 2: (7, 53, 161); r = 3: (8, 133, 619);
  r = 4: (9, 347, 1319); r = 5: (11, 1631, 3089) -- undercut
  factors ~2-37. The engine is 2-adic budget arbitrage: the
  additive-term discount 2^{e_u - s} = 4 at u = 5 beats the
  ladder once the INTO-5 rank-r census tracks the INTO-1 census
  within factor 4; the general-r collapse reduces to an INTO-5 vs
  INTO-1 census comparison at discount 4, the c = +1 instance of
  the spine-growth question (L264). Companion exhibits carried as
  regressions: the depth-pairing family word rho = 527 2^{2t} + 27
  (canonical on L253) and the (5, +1) two-cycle block law
  rho'' = 25 rho + 7 2^E (canonical on L243) [map: M_{q,c}; P1
  proved at every odd q >= 3; machine legs q in {3, 5, 7, 9, 11,
  15} incl. the non-loop-admitting (5, +1) and composite q = 15;
  anchors 1, 5, 7, 11, 25 at q = 3, {1, 3} at fresh q; strip, EQ,
  width, and collapse legs q = 3 both signs; r >= 7 checked
  nowhere]
status: proved
tier: 0
depends_on: [L253, L243]
created: 2026-07-23T23:45:00Z
updated: 2026-10-07T22:43:59Z
---

# theory/wall/wallb/value_law/L254_letter_residue_shift_invariance

[[theory/wall/wallb/value_law/_index|..]]

[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_proof|_proof]]: Proof of L254: P1 in three moves (integral position change with
q-valuation r-1, one factor q consumed per downstream step, even
positive increments preserving integrality/oddness/positivity),
the exact tightness trichotomy, D_r = 2 3^{r-1} at q = 3 by
lifting the exponent, the D_{r+1} comparison modulus, cell-set
periodicity by pigeonhole, and the in-window strip/tail and
collapse statements with their fences.

[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/evidence/_index|evidence/]]: Machine evidence for L254: the D_r order table and the exact
valuations, the P1 up/down shift battery with the Delta formula
at anchors 1, 5, 7, 11, 25 both signs, the tightness trichotomy
(+1 shifts and wrong-period D_{r-1} shifts all break), fresh-q
and composite-q legs, the strip/tail onsets with constant tails,
the past-strip D_{r+1} agreement, the width law, the c = +1
collapse table with unique beaters, cell periodicity, and both
companion exhibits. Quick ~0.1 s, full ~0.2 s.

***

**Significance.** Every census table of the wall carries a visible periodicity
in the budget E; this page derives it. Theorem P1 is the inheritance mechanism:
shifting one walk letter by D_r = ord_{q^r}(2) re-realizes the chain, so the
realized word set is a union of full per-letter residue classes mod D_r and the
period of everything built from realized words -- cell sets, census supports,
the wr2-lane tables whose period the
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] terrain tabulates -- is
the letter-residue modulus, not an empirical accident. The rank bookkeeping is
the sharp point: the equality locus of
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]] compares rank-(r+1)
objects, so its modulus is D_{r+1}, one rank above the naive table period --
that single observation locates L243's periodicity honest negative exactly. What
P1 does NOT give is the general-E structure of the equality locus itself: the
strip onsets, the constant-FALSE tails, and the collapse of the c = +1 strip to
width 1 are in-window theorems whose general-E forms are the
[[research/wall/wallb/value_law/letter_residue_shift_invariance_l254/doors/eq_tail_stabilization/_index|eq_tail_stabilization]]
door's target.

**Conventions.** Walk words are anchor-outward; the letter f_1 is
anchor-adjacent, and "downstream" of position j means positions
j+1, ..., r (further from the anchor, toward the source). The
strip/tail and width objects are stated on the EQ predicate of
L243 (minima preservation at loop-admitting (q, c) — the admitting
sets and the census conventions are
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]]'s
margin law, consumed as fixed); P1 itself is
anchored at arbitrary odd a coprime to q and needs no ladder --
the (5, +1) leg checks it where no period-1 loop exists, and the
q = 15 leg checks it at a composite modulus, where
D_2 = ord_{225}(2) = 60 mixes the prime-power orders.

**Scope.** P1 and its tightness trichotomy are proved for every
odd q >= 3 (see [_proof.md](_proof.md)); the strip/tail, width, and
collapse content is exact within the stated q = 3 fences and is
claimed nowhere beyond them. The width-law extrapolations are dead
outside the fence -- the depth-8 census of the slack-frontier row
L262 refuted both closed forms while confirming every fenced value
-- and the u = 5 stabilization is likewise a fenced statement
whose general-r fate is exactly the INTO-5 vs INTO-1 comparison at
discount 4, the c = +1 face of the spine-growth question
([[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]]).
Rank r >= 7 is checked nowhere on this page.

**How to verify.** Run `evidence/main.py` (quick < 1 s: the D_r
and tightness arithmetic, the shift trichotomy at a reduced fence,
and the exhibits; full < 1 s: the complete shift battery at
anchors 1, 5, 7, 11, 25 both signs, the fresh-q legs, the E <= 42
strip/tail scan with onsets and tail constancy, the past-strip
D_{r+1} agreement, the width law, and the collapse table with
uniqueness).
See [_proof.md](_proof.md) for the three-move proof of P1 and the
exact tightness bookkeeping.

**Area frame.** [[theory/wall/_index|The wall chapter's periodicity made law:
the period every census table visibly carries is derived as the
letter-residue modulus rather than observed as an accident — and the
rank bookkeeping locates the equality locus's honest negative exactly
one rank above the naive table period]].

**Standing.** Proved (see [_proof.md](_proof.md)). Machine evidence
green in quick and full modes: the order table and exact
valuations, every up-shift, down-shift, wrong-shift, and
wrong-period replay in the trichotomy, the Delta formula at the
shifted position, the fresh-q and composite-q legs, the strip
onsets and constant-FALSE tails with the D_{r+1}/2 coverage
floors, total D_{r+1} agreement at r <= 2, the width law at the
full fence, the collapse table with unique beaters and the
discount identity, and both companion exhibits -- all in exact
integer arithmetic. Recorded by its author.

## Roadmap

- [x] Proved: P1 with the exact two-sided tightness trichotomy at
  every odd q >= 3, D_r = 2 3^{r-1} at q = 3, and the D_{r+1}
  comparison modulus locating L243's periodicity honest negative
  (see [_proof.md](_proof.md)).
- [x] Tier 0 (author-recorded). Machine evidence green quick and
  full: the shift battery at anchors 1, 5, 7, 11, 25 both signs,
  fresh-q and composite-q legs, the strip/tail scan, the width law,
  and the collapse table with unique beaters.
- [ ]
  [[research/wall/wallb/value_law/letter_residue_shift_invariance_l254/doors/eq_tail_stabilization/_index|eq_tail_stabilization]]
  (open): EQ_c(r, .) eventually periodic with period dividing D_{r+1}; the
  missing lemma is optimal-word residue-pattern stability past the strip.
- [ ] Fenced content: strip/tail, width, and collapse are in-window
  q = 3 theorems only; the u = 5 stabilization's general-r fate is
  the INTO-5 vs INTO-1 comparison at discount 4 (the c = +1 face of
  [[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]]'s
  question); rank r >= 7 is checked nowhere.

**Next:** 1. The door's pattern route at r = 2: the r = 1 tail is
already proved for every E on L243 (EQ(1, .) eventually constant
FALSE); a hands-on proof at r = 2 (two letters, patterns mod
D_3 = 18) would be the first unconditional tail theorem past the
window at a rank above 1. 2. The door's value
route: a growth law for cheapest INTO-u budgets (L264 terrain)
bounding how far a migrating minimizer can wander. 3. Settle the
general-r collapse via the INTO-5 vs INTO-1 census comparison at
discount 4, where progress transfers to and from the spine-growth
question.

## Research

Approaches and exploratory work concerning L254 are collected in
[[research/wall/wallb/value_law/letter_residue_shift_invariance_l254/_index|its research collection]].
