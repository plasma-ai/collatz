---
name: theory/g2_divergence/cyc/L239_corner_reduction_theorem
desc: |
  L239 (corner reduction theorem): Theorem E* -- the m = 92 corner
  cell (K, A) = (q_43, p_43) carries an m = 92 cycle IFF a finite
  word-realization statement holds, in four equivalent forms, at the
  elementary Cor-5 ceiling x_c = 92/Lambda(q') ~ 2^79.77; slack
  log2 92 = 6.5236 bits, rigidity threshold p' + 7; near-returns
  |j| <= 91 with 2^t | j, t >= 7 forcing j = 0. Transcendence-free
  end to end. Reduction only: zero wedge points removed. Twin gate
  satisfied. Proved; map: shortcut C.
tags: []
sources: []
id: L239
statement: |
  Map convention: shortcut map C(n) = (3n+1)/2 for odd n, n/2 for
  even n, extended 2-adically to Z_2; W(x) is the parity itinerary
  (word) of x, ell(.,.) the word agreement length. For a finite word
  V of length A with k ones write c(V) = Sum_{i<A} v_i 3^{sigma_i}
  2^i (sigma_i = ones after position i), Delta(V) = 2^A - 3^k,
  x_+(V) = c(V)/Delta(V). Corner cell: (q', p') = (q_43, p_43) =
  (205632218873398596256, 325919355854421968365), the 43rd
  convergent pair of delta = log2 3; Lambda = p' ln 2 - q' ln 3 > 0
  (certified 2^-73.2505 <= Lambda < 2^-73.2504; decimal displays
  rounded, never exact); Delta = 2^{p'} - 3^{q'} > 0 (certified
  sign); x_c = 92/Lambda with floor(x_c) = 1033620155580557955671778
  and 2^79.773 <= x_c < 2^79.774. An m = 92 corner cycle is a cycle
  of C on Z_{>0} with C^{p'}(n) = n whose period-p' word has exactly
  q' ones and exactly 92 cyclic one-runs (fundamental period exactly
  p' since gcd(p', q') = 1). V_92 = words V in {0,1}^{p'} with q'
  ones, 92 cyclic one-runs, and x_+(V) in (0, x_c). Theorem E*,
  Part I (reduction): the corner cell carries an m = 92 cycle iff
  there exist an integer n in (0, x_c) and V in V_92 with (a)
  C^{p'}(n) = n and W(n) starting with V -- equivalently (b)
  ell(W(n), V^inf) >= p' + 7; equivalently iff some V in V_92
  satisfies (c) the canonical residue x_+(V) mod 2^{p'+7} lies in
  (0, x_c) -- equivalently (d) r_V = (-c(V) 3^{-q'}) mod 2^{p'} lies
  in (0, x_c) and C^{p'}(r_V) = r_V. Part II (near-return
  classification): integer n in (0, x_c), V in V_92,
  ell(W(n), V^inf) >= p' + t with t >= 0 force C^{p'}(n) = n - j
  with j = (Delta n - c(V))/2^{p'} in 2^t Z and |j| <= 91; j = 0 iff
  n = x_+(V) is an exact cycle element; t >= 7 forces j = 0. Slack:
  log2(Delta x_c) - p' < log2 92 (certified 6.523 < log2 92 <
  6.524); threshold p' + 7. The chain is transcendence-free end to
  end: consumed inputs are exactly the 2-adic word engine (proved
  in-page), the elementary SdW Cor-5 ceiling (Simons-de Weger 2005
  Lemma 4 -> Cor 5, re-derived self-contained in-page), certified
  rational arithmetic, and the inequalities 1 - e^{-x} < x and
  92 < 2^7. REDUCTION ONLY: no wedge point is removed; the corner
  remains open as the word-realization statement. [map: shortcut C]
status: proved
tier: 0
depends_on:
  - L235
created: 2026-07-23T23:20:00Z
updated: 2026-10-07T22:41:42Z
---

# theory/g2_divergence/cyc/L239_corner_reduction_theorem

[[theory/g2_divergence/cyc/_index|..]]

[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_proof|_proof]]: Complete self-contained proof of Theorem E*: the 2-adic word engine
(parity-word isometry, branch fixed points, halo law, rigidity)
proved from scratch, the elementary Cor-5 ceiling derived via the
climb product identity, the four equivalent word-realization forms
with the p' + 7 rigidity threshold, the near-return classification
(t >= 7 forces j = 0), the transcendence-free provenance fence, and
the twin-gate record on the 3n-1 side.

[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/evidence/_index|evidence/]]: Machine evidence for L239: Machin-like ln 2 / ln 3 enclosures with
exact identity verification, the Lambda bracket and sign anchor,
floor(x_c), the slack and Remark 2 fence brackets, the CF layer at
the cell, the exhaustive word-engine battery (510 words, exact
Fractions), near-return mechanics, and the twin-gate walk. 36
checks, ~0.2 s, exit 0 = green.

***

**Significance.** This is the corpus's sharpest unconditional statement
about the m = 92 corner of the wedge -- the least open minima count,
and the single cell where the cycle equation's linear form is deepest.
It converts "does the corner cell carry a cycle?" into a FINITE
word-realization statement (four equivalent forms, one of them a pure
residue test on the word), with total analytic slack under seven bits,
and it does so transcendence-free: the entire threshold chain consumes
nothing beyond elementary 2-adic arithmetic, the elementary
Simons-de Weger ceiling, and certified rational arithmetic. The
enclosure precision of Lambda enters no bound -- the identity
Lambda x_c = 92 is definitional -- only the displays. The claim
consumes the continued-fraction layer of
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]] (the
certified ladder locating (q_43, p_43), side alternation giving the
cell sign Delta > 0, and the consecutive-convergent identity giving
gcd(p', q') = 1); it is the base on which the conditional one-bit
sharpening
([[theory/g2_divergence/cyc/L240_one_bit_window_form/_index|L240]], which
consumes this claim's word engine and Theorem E* wholesale) stands.

**Provenance of the word engine.** The halo law and rigidity engine
(old registry rows L219/L221) are re-proved self-contained in
[_proof.md](_proof.md) section 2: the parity-word isometry, the branch
fixed-point lemma, the halo law v2(Delta(V) y - c(V)) =
ell(W(y), V^inf), and the rigidity bound 2^ell <= |Delta| |n - x_+|
are all derived from scratch in about a page, so this claim carries no
dependency on any not-yet-filed claim. That engine stands filed
standalone in the wall's adelic family under the same ids:
[[theory/wall/adelic/L219_halo_law/_index|L219 states the halo law with the
residue normal form -- W1, W3, W4, and W6 here are its d = +1
instance]], and
[[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221 states the
rigidity and near-return classification -- W5 and Part II here are its
R and R2 read at the elementary ceiling]]; the family's third row,
[[theory/wall/adelic/L220_anti_collision_place_two/_index|L220, carries as
its scope corollary the same k-uniform bound 2^ell <= |D| that W5
derives]]. The citation swap this paragraph fences is therefore
available: the section-2 lemmas can be swapped for citations without
touching the theorem. The swap is not yet an upgrade -- the wall rows
stand author-recorded (tier 0), and so does this claim: section 2
survived the fresh-context refutation review described under Standing,
but that review left no retained report or grade, so neither side
carries a warrant beyond its author's, and the self-contained
derivation stays as the text the described review re-derived by hand.

**Honesty: reduction only, and depth-blind.** Nothing here excludes
any wedge point -- the theorem proves nothing about whether the
realization statement holds. The honesty is structural, not
rhetorical: every V in V_92 trivially reaches agreement ~79 bits with
some in-window integer (an interval of length >= 2^79 meets every
residue class mod 2^79), so the entire content of the corner question
now sits in the letters between bit ~80 and the threshold p' + 7 --
about which the 2-adic engine says nothing (_proof.md Remark 1). The
engine FORCES exactness at deep agreement and FINDS realized cycles;
it has no exclusion mechanism. The twin gate makes this discipline
concrete: on the 3n-1 side all three realized cycles are found exactly
by the mirrored reduction (fixed points 1, 5, 17; j = 0; mirrored
windows admit each with margins 2.47x/1.70x/1.79x).

**External inputs (literature, restated in _proof.md).** The ceiling is
Simons-de Weger, Acta Arith. 117.1 (2005), Lemma 4 + Corollary 5
(elementary legs only), re-derived self-contained via the climb
product identity in _proof.md section 3. The Barina verified floor
(D. Barina, J. Supercomputing 77 (2021) 2681-2688) is deliberately NOT
consumed -- it appears only in the optional Remark 3 intersection. The
provenance fence (_proof.md section 6) names what is excluded: no Rhin
measure, no LMN/Matveev/Yu bounds, no SdW K_1/K_2 ceilings, no printed
band, no Theorem 21' ladder, no floor.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
readable stand-alone. `evidence/main.py` certifies every constant
fresh from exact-rational enclosures on an independent series path
(Machin-like ln 2 = 4 atanh(1/7) + 2 atanh(1/17) and
ln 3 = 2 atanh(1/7) + 4 atanh(1/5), the underlying rational identities
verified exactly), re-derives the CF layer at the cell, runs the word
engine exhaustively over all words of length <= 8 (fixed points, halo
law, residue forms -- exact Fractions), walks near-return batteries at
toy cells, brackets the Remark 2 fence (107 < 2^80 Lambda < 108), and
walks the twin gate exactly.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L239 as the cycle face's sharpest corner statement: the m = 92 cell
converted, transcendence-free, into a finite word-realization question
with under seven bits of analytic slack]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). Statement
fidelity note: the claim is stated exactly at the strength proved --
an iff-reduction with explicit threshold and drift bounds, no
exclusion. The 1-bit conditional sharpening at the wedge-hybrid window
is [[theory/g2_divergence/cyc/L240_one_bit_window_form/_index|L240]] (one-bit
window form), which cites this claim as its base.

Author-recorded (tier 0). This card describes a fresh-context refutation review
-- fidelity verified against the row of record; every load-bearing step
re-derived by hand (the W1-W6 engine lemmas including the v_0 = 1 rotation
arithmetic, the C5 climb-product ceiling, all four Part-I equivalences with the
(c)-form uniqueness pin and the in-window hypothesis carried through V_92
membership per the repaired-rigidity discipline, the Part-II drift bound, and
the fundamental-period gcd argument), with depends_on [L235] only and no cycle;
both evidence modes green with conservative interval snaps verified and five
mutation probes convicting red and fast; the reduction-only and depth-blindness
honesty, the not-consumed provenance fence, and the m <= 107 fence arithmetic
all matched to the old record with the banned-token grep re-run clean; and five
self-designed attacks -- every headline constant re-certified via the classic
atanh route the evidence deliberately avoids, an own 186-quotient CF chain, an
ORIGINAL end-to-end set-equality test of the Theorem E* iff chain at toy cells
(which no filed leg runs), empirical Part-II threshold forcing with real
sub-threshold drift observed and forced to zero at the ceiling, and an own twin
walker with the exhaustive 3n-1 minima sweep -- that failed to refute the
claim, with zero precision findings. The review's harness is retained verbatim
under
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade (no examined paths, date, verdict
or grader are retained), so it confers no tier. Its one dependency,
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]], reads
tier 0 on the same ground. On 2026-10-07 the proof's section 7 gained the
short argument for the mirrored ceiling x_min < m/|Lambda'|, which it had
stated without proof: a run of k odd 3n-1 steps needs n == 1 (mod 2^k), which
keeps each mirrored ledger term below 1/n_i; Theorem E* does not consume the
bound.

## Roadmap

- [ ]
  [[research/g2_divergence/cyc/corner_reduction_theorem_l239/doors/attack_general_m_fence/_index|attack_general_m_fence]]
  (dormant): the form-(c) bit-80 fence is sharp at m = 107 -- any general-m
  consumer or per-m family must respect the boundary.
- [ ] Tier 1 needs a retained report under `evidence/verify/` of an
  independent fresh-context refutation review (paths examined, UTC date,
  verdict) with a grade by a separate grader, reading L235 under part (e) of
  the contract; the retained reviewer harness under `evidence/verify/` is a
  leg, not a report.

**Next:**
1. The word engine stands filed as
   [[theory/wall/adelic/L219_halo_law/_index|L219 (halo law and residue
   normal form)]] and
   [[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221 (rigidity
   and near-return classification)]], so the fenced citation-only
   exchange of the _proof.md section-2 lemmas is executable, theorem
   untouched. Sequence it with the wall rows' tier ladder: both list
   their verification passes as open, and this page's section-2
   re-derivation plus the 510-word exact battery are ready replay
   material for those passes -- do not trade a derivation the described
   review re-derived by hand for citations whose own passes are still
   owed; all three rows read tier 0 until records are filed.
2. Before any general-m family of these reductions is minted, walk
   [[research/g2_divergence/cyc/corner_reduction_theorem_l239/doors/attack_general_m_fence/_index|attack_general_m_fence]]:
   the fence boundary and the ceil(log2 m) threshold jump at powers of two
   belong in the family's statement, not a footnote.

## Research

Approaches and exploratory work concerning L239 are collected in
[[research/g2_divergence/cyc/corner_reduction_theorem_l239/_index|its research collection]].
