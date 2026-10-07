---
name: theory/wall/wallb/value_law/L253_margin_collatz_comparison
desc: |
  L253 (margin-Collatz lemma + three-way comparison): a trailing
  anchor self-loop exists iff q + c is a 2-power, letter v_2(q+c);
  appends obey rho' = q rho + 2^E with margin fixed point s = c; at
  q = 3 only, the margin map is the Collatz step. Admitting sets
  {q : q - 1 a 2-power} (c = -1), {2^e - 1 : e >= 2} (c = +1,
  composite 15 included). Corner pairing depth 2t = offset-lattice
  depth k; the 2-adic and 3-adic reads are ends-complementary.
  Proved; map: M_{q,c}, INTO-1 chains.
tags: []
sources: []
id: L253
statement: |
  CONVENTIONS. M_{q,c} is the full-extraction odd map v ->
  (q v + c)/2^{v_2(q v + c)} on odd positive integers, q >= 3 odd,
  c in {+1, -1} (q = 3, c = +1 is the Syracuse block map; the
  shared tools package fixes the definitions). Chains are INTO-1:
  realized backward chains v_0 -> ... -> v_r = 1 with exact letters
  e_i = v_2(q v_i + c), words ORBIT-ordered (e_0 applies to v_0),
  E = sum e_i; rho is the word's affine constant, read from the
  margin identity q^r v_0 = 2^E - c rho; walk order is the reverse
  (first walk letter = the step into 1) and rho never reads that
  last letter. mu_c(r, E) denotes the minimum of rho over realized
  (r, E, c) chains at fixed q -- a rho-minimum, not a value
  minimum. (i) MARGIN-COLLATZ LEMMA (general odd q >= 3). A
  trailing single-letter self-loop at the anchor 1 exists iff
  q + c is a power of 2, and its letter is s = v_2(q + c) (proof
  one line: (2^e - c)/q = 1 iff 2^e = q + c). The loop-admitting
  sets are: c = -1: {q : q - 1 a 2-power} = {3, 5, 9, 17, ...};
  c = +1: {q odd : q + 1 a 2-power} = {2^e - 1 : e >= 2} =
  {3, 7, 15, 31, ...}, the composite member q = 15 included.
  Writing p_{q,c} = -c/q for the map's pole, |1 - p_{q,c}|_2 =
  |q + c|_2: the loop letter is the 2-adic distance from the
  anchor to the pole, read as an exponent. GENERAL APPEND LAW: at
  a loop-admitting (q, c), appending the forced trailing letter
  s = v_2(q + c) to any realized INTO-1 word gives a realized
  INTO-1 word with rho' = q rho + 2^E and v_0' = v_0. The rho
  transform alone is letter-blind (EVERY realized extension by a
  trailing letter e has rho' = q rho + 2^E), but v_0 preservation
  requires the letter pin: at (3, +1) the word (2) (v_0 = 1)
  appended with e = 8 is realized INTO-1 from v_0' = 113. The margin
  s transforms by s' = (q s + 1)/2^{v_2(q+c)}, and s = c is a
  fixed point at every loop-admitting (q, c) precisely because
  2^{v_2(q+c)} = q + c there. At q = 3 -- and only at q = 3 -- the
  margin map is the Collatz step itself: (3s + 1)/2 at c = -1
  (E-shift 1), (3s + 1)/4 at c = +1 (E-shift 2). Interpretive
  fence: on INTO-1 chains s = c identically, so the margin map is
  only ever evaluated AT its fixed point; the Collatz-step naming
  is structural, not dynamical. Ladder census at the fence (q = 3,
  r <= 5, E <= 16, letters <= 16): the direction mu_c(r+1, E+s) <=
  q mu_c(r, E) + 2^E is PROVED on every pair by the append
  injection; the equality census reads 21 of 41 pairs exact at
  c = -1 and 9 of 34 at c = +1 (fence-bounded data, never a limit
  claim; the equality locus itself is the subject of L243).
  Census fence: the loop census is walked at every odd q <= 33,
  both signs (in-fence admitting members {3, 5, 9, 17, 33} at
  c = -1 and {3, 7, 15, 31} at c = +1, the (15, +1) loop at letter
  4 walked directly); appends are walked at the admitting pairs
  with q in {3, 5, 7, 9, 15, 17}. (ii) DEPTH IDENTIFICATION
  (CONFIRMED-BILATERAL). On the blocked-corner family of L233, the
  pairing depth 2t IS the offset-lattice depth k of L214: the
  undercut gap 3^4 2^{2t} equals exactly ONE step of the offset
  lattice 3^r 2^k at (r, k) = (4, 2t), and the family word (ORBIT
  order (2t, 1, 8, 26)) walks to rho = 527 2^{2t} + 27 and
  81 v_0 = 2^{2t+35} - 527 2^{2t} - 27 exactly, every t >= 1
  (machine-checked t <= 4 in the evidence's quick mode, t <= 12
  full; the second route walks t = 1..16). Both readings call the same
  regularity skeleton; the residue content is the offset SIGN =
  the pole-reflection DIRECTION of L233's pairing law. One datum,
  two charts. (iii) ENDS-COMPLEMENTARITY. The last-letter
  reduction of L245 reads the anchor-adjacent (orbit-LAST) letter
  only through 2^{e_last} mod 3^r -- a TARGET-anchored 3-adic
  read (realization verdicts invariant under e_last -> e_last +
  2 3^{r-1}); the corner pin e_0 >= 2t of L233 reads the
  orbit-FIRST letter through the source residue class mod 2^{2t}
  -- a SOURCE-anchored 2-adic read. Neither read derives the
  other: the formal supports are disjoint (opposite word ends,
  opposite completions), and no derivation in either direction is
  exhibited (a separation model would make the non-derivability a
  theorem). Realization on the
  shared family is the two reads COMPOSED through word order:
  the candidate form for the wall's missing object sharpens to an
  ORDER-COUPLED PAIR of anchored reads -- source-side 2-adic
  depth plus target-side 3-adic residue -- which neither end
  forces alone [map: M_{q,c} general odd q in (i); q = 3 both
  signs in (ii)-(iii); INTO-1 chains, ORBIT-order words]
status: proved
tier: 0
depends_on: [L214, L233, L245]
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T22:49:45Z
---

# theory/wall/wallb/value_law/L253_margin_collatz_comparison

[[theory/wall/wallb/value_law/_index|..]]

[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_proof|_proof]]: Proof of L253: the one-line loop iff, the pole-distance
reading, the append law by margin-identity subtraction, the
fixed-point and q = 3-only computations, the walked corner-family
identities behind the depth identification, and the
disjoint-support argument for ends-complementarity.

[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/evidence/_index|evidence/]]: Machine evidence for L253: the loop-iff census to q <= 33 with
the composite member 15, the walked append law with the q = 5
repair witness, the margin fixed points, the corner-family walk
with pairing identities, the last-letter invariance sweep, and
the 41/21 vs 34/9 ladder census. Quick ~0.1 s and full ~0.2 s.

***

**Significance.** This page is the hinge between the wall's two
census-reading traditions and the anchor arithmetic that the ladder
theorems build on. Clause (i) isolates the complete law of trailing
anchor self-loops -- existence, letter value, admitting sets, and the
exact append transform -- and observes that the induced margin map is
the Collatz step at q = 3 and at no other modulus: the one place in
the census formalism where the Collatz dynamics itself reappears as
structure. Clauses (ii) and (iii) settle how the two independent
decompositions of the blocked corner relate: the 2-adic pairing depth
and the 3-adic offset-lattice depth are the SAME coordinate
(confirmed bilaterally, one datum in two charts), while the two
letter reads sit at opposite word ends and neither derives the other
-- so the wall's missing object, if it exists, must couple a
source-side 2-adic read to a target-side 3-adic read through word
order. The append law rho' = q rho + 2^E is the workhorse consumed
downstream: [[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]]
builds the last-step dichotomy on this page's fixed-point set, and
the spine-growth pages re-derive the same increment shape as spine
arithmetic.

**Conventions.** Chain, word, letter, E, rho, and mu conventions are
fixed in the statement and agree with the chain family of
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]]. The margin
s of a realized INTO-1 chain is the coefficient in rho = s 2^E -
c q^r v_0 normalized by the anchored identity; on INTO-1 chains
s = c identically. Words are displayed in ORBIT order; walk order
(anchor outward) is named explicitly wherever used.

**Scope.** Clause (i) is general odd q >= 3, both signs, with the walked census
fence stated in the statement (loop census walked at every odd q <= 33; appends
walked at the admitting pairs with q in {3, 5, 7, 9, 15, 17} -- the composite
member 15 is exercised directly, not inferred from the displayed law). Clauses
(ii)-(iii) are q = 3 statements about the blocked-corner family of
[[theory/wall/chains/L233_congruence_skeleton_corner/_index|L233]] and the census
machinery of [[theory/wall/chains/L214_vr1_kill/_index|L214]] and
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]. The equality census in
(i) is fence-bounded data; the equality locus is the theorem terrain of
[[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]], not of this page.
The c = -1 admitting set {q : q - 1 a 2-power} coincides with a known open
convergence set elsewhere in the wall; the coincidence is noted, no convergence
claim rides on it.

**A repair worth explaining.** Two earlier display forms of clause
(i) were false as stated and are folded here in corrected form. The
c = +1 admitting set is {2^e - 1 : e >= 2}: any display omitting the
composite member 15 = 2^4 - 1 contradicts the law it accompanies,
since the 2-power criterion is indifferent to primality -- the set is
NOT the Mersenne primes. And the general append law is
rho' = q rho + 2^E with the modulus q as multiplier: a display
carrying the literal multiplier 3 in general-q scope fails off q = 3,
with the minimal witness q = 5, c = -1, word (6): rho = 1, and the
appended word has rho' = 69 = 5 * 1 + 2^6, not 67. Both corrections
are exercised by the machine evidence.

**How to verify.** Run `evidence/main.py` (quick < 5 s; full mode
documented on the evidence page). The proof is self-contained
one-line algebra for (i) and exact walked arithmetic plus the two
cited claims' own theorems for (ii)-(iii); see
[_proof.md](_proof.md).

**Area frame.** [[theory/wall/_index|The wall chapter's twin-reading hinge: the
one place in the census formalism where the Collatz dynamics itself
reappears as structure is q = 3 exactly, and the two independent letter
reads are proved ends-complementary — so the wall's missing object, if
it exists, must couple a source-side 2-adic read to a target-side 3-adic
read through word order]].

**Standing.** Proved (see [_proof.md](_proof.md)). Machine evidence
green in quick and full modes: the loop-iff census with the
composite-member and repair witnesses, the walked append law with
margin fixed points and the q = 3-only Collatz-step identification,
the corner-family walk with the pairing-depth identities, the
last-letter invariance sweep behind (iii), and the 41/21 vs 34/9
ladder census -- all in exact integer arithmetic. Author-recorded
(tier 0): this card describes an independent adversarial adjudication
charged to refute the claim that returned NOT REFUTED and sharpened the
append-law wording concern into a defect whose repair is folded into
the statement; the reviewer's second-route legs A/B are retained
runnable under
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/evidence/verify/_index|evidence/verify/]]
as reviewer legs. No report of that adjudication (subject revision,
paths, scope, verdict, independence section) and no grade by a separate
grader is retained, and the statement was repaired after the described
pass, so the description confers no tier. The consumed premises L214,
L233 and L245 read tier 0 in the live ledger. On 2026-10-07 the
statement's letter-blind clause was corrected from "ANY trailing
letter e yields a realized word with rho' = q rho + 2^E" to "EVERY
realized extension by a trailing letter e has rho' = q rho + 2^E":
at (3, +1) the word (2) extended by e = 4 or 6 has no integral start
(2^{E+e} - rho' = 57 or 249, not divisible by 9). On the same date
the proof's append step was repaired: it derived rho' = q rho +
c (2^a - q) 2^E for every appended letter a by assuming v_0' = v_0,
which holds only at a = s (at (3, +1), word (2), a = 8 it gives 1015
against the true 7); it now derives rho' = q rho + 2^E for every
realized extension from the closed form of rho and keeps the
subtraction for a = s alone. On 2026-10-07 the statement's clause
(iii) was corrected from "no derivation exists in either direction
short of a separation model" to "no derivation in either direction is
exhibited (a separation model would make the non-derivability a
theorem)": [_proof.md](_proof.md) section (iii) shows only disjoint
supports and records the separation model as the open
[[research/wall/wallb/value_law/margin_collatz_comparison_l253/doors/separation_model/_index|separation_model]]
door.

## Roadmap

- [x] Proved: the loop iff with letter s = v_2(q + c) and the
  admitting sets, the general append law rho' = q rho + 2^E, the
  q = 3-only Collatz-step identification, the depth identification
  (ii), and ends-complementarity (iii), all on
  [_proof.md](_proof.md).
- [x] Adversarial adjudication described in Standing returned
  NOT REFUTED; second-route legs A/B retained runnable under
  `evidence/verify/` (loop-iff to q <= 201, appends walked on
  104 chains, corner family t = 1..16); no report or grade is
  retained.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject revision, paths and verdict, graded by a separate
  grader, with the dependencies L214, L233 and L245 reading tier at
  least 1 at filing (all three read tier 0 in the live ledger). The
  adjudication described in Standing left only its legs there.
- [x] Two false earlier display forms repaired and disclosed
  (composite member 15; multiplier q, not 3), both exercised by the
  machine evidence.
- [ ]
  [[research/wall/wallb/value_law/margin_collatz_comparison_l253/doors/separation_model/_index|separation_model]]
  (dormant): upgrade the ends-complementarity verdict from "neither read is
  exhibited to force the other" to "neither read CAN force the other."
- [ ] The equality census in (i) is fence-bounded data; the equality
  locus theorem lives on
  [[theory/wall/wallb/value_law/L243_mu_equality_locus/_index|L243]], not
  here.

**Next:** 1. Push the separation-model door on its named terrain --
the blocked-corner family, varying e_0 over 2t + d (d <= 4) at fixed
tail and e_last over its mod-2 3^{r-1} class at fixed prefix.
2. Chase the program consequence of (iii): the order-coupled pair of
anchored reads (source-side 2-adic depth plus target-side 3-adic
residue) as the candidate form for the wall's missing object.

## Research

Approaches and exploratory work concerning L253 are collected in
[[research/wall/wallb/value_law/margin_collatz_comparison_l253/_index|its research collection]].
