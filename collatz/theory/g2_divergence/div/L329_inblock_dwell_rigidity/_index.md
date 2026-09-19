---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity
desc: |
  L329 (in-block dwell rigidity): inside a dyadic block the letter
  of every internal odd step is forced by position (exact dichotomy
  at b_j), internal words avoid 11 and 222, and the Terras bijection
  pins same-word entries mod 2^{E_min(L)} -- yielding the run-count
  law R_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}), per-block long-dwell
  suppression uniform in j, the hover count cap H_j < 6 2^{(7/25)(j+1)},
  and the loud fence: no dwell cap exists at word level. Proved;
  map: T / Syracuse odd points.
tags: []
sources: []
id: L329
statement: |
  Setting: T(x) = (3x+1)/2 for odd x, x/2 for even x; the odd points
  of a positive T-orbit are its Syracuse sequence, with step
  x -> (3x+1)/2^v, v = v_2(3x+1). B_j = [2^j, 2^{j+1}) for j >= 2
  (the finitely many odd points in B_0, B_1 are carried as an
  explicit exceptional prefix). A j-run of an orbit with pairwise
  distinct values is a maximal set of consecutive odd points lying
  in B_j; its dwell L >= 1 is the number of odd points in it; its
  internal word is the sequence of v-values of its L-1 internal odd
  steps. (a) LETTER DICHOTOMY: let b_j = floor((2^{j+2}-2)/3); for
  odd x in B_j the v=1 step (3x+1)/2 lands in B_j iff x <= b_j (else
  in B_{j+1}); the v=2 step (3x+1)/4 lands in B_j iff x > b_j (else
  in B_{j-1}); every v >= 3 step lands below 2^j. The two in-block
  conditions are exact complements ("3x+1 >= 2^{j+2}" is "x >= b_j+1"
  for both parities of j), so the continuing letter is forced by
  position: 1 on the low region x <= b_j, 2 on the high region
  x > b_j. (b) SUBWORD EXCLUSIONS + v-SUM BRACKET: internal words
  contain no 11 (after an in-block 1-letter, (3x+1)/2 > b_j exactly:
  9 2^j + 3 > 8 2^j - 4) and no 222 (a fourth in-block point would
  need 27x + 37 >= 2^{j+6}, impossible for j >= 1); hence with
  m = L - 1 internal letters, a = #1s <= ceil(m/2),
  b = #2s <= ceil(2m/3), and the v-sum E = m + b satisfies
  E_min(L) := m + floor(m/2) <= E <= m + ceil(2m/3); the run's
  internal T-length is exactly N = E. (c) RESIDUE PINNING: Lemma T
  (Terras bijection): for every N >= 1 the map
  x mod 2^N -> (parity of T^i(x), 0 <= i < N) is a bijection of
  Z/2^N onto {0,1}^N. Consequently entries of same-B_j runs sharing
  a length-m internal-word prefix agree mod 2^{E(prefix)}; with
  W(m) := #{words over {1,2} of length m with no 11, no 222}
  (W(0..7) = 1,2,3,4,5,7,9,12; W(m) = W(m-2) + W(m-3) for m >= 4;
  W(m) <= 2 (4/3)^m), every distinct-values orbit satisfies, for
  L >= 2, R_j(L) := #{j-runs with dwell >= L}
  <= W(L-1) max(1, 2^{j+1-E_min(L)}). (d) PER-BLOCK LONG-DWELL
  SUPPRESSION: in the sub-modulus regime E_min(L) <= j+1 the two
  factors give R_j(L) <= 2^{j+5/2} (sqrt2/3)^{L-1} (per-letter ratio
  q = (4/3) 2^{-3/2} = sqrt2/3, certificate q^2 = 2/9 < 1/4), and
  with L*(j) := min{L : E_min(L) >= j+1} the block-j odd-point mass
  of runs with L_0 <= dwell < L*(j) obeys
  2^{-j} sum_{such runs} dwell <= delta(L_0) :=
  2^{5/2} (L_0+1) (sqrt2/3)^{L_0-1}, UNIFORMLY in j (delta(10) <
  8/100, delta(15) < 1/400, delta(20) < 1/10000). This is a
  per-block density suppression only -- summed over blocks it bounds
  nothing. (e) HOVER COUNT CAP: a hover run is a j-run with dwell
  >= L*(j) (its word pin exceeds the block width, so its entry is
  the unique representative of its word's residue class in B_j);
  H_j := #{hover runs in B_j} <= W(L*(j) - 1) < 6 2^{(7/25)(j+1)}
  (integer certificate 2^79 < 3^50), an exponent-gap rarity of
  2^{-(18/25) j} against block capacity; an individual hover run's
  dwell is NOT bounded here. (f) WORD-LEVEL FENCE: for every j,
  arbitrarily long in-block letter words have nonempty real-interval
  realizer sets (greedy region-forced induction; the letter sequence
  is the width-1 log2-corridor coding of rotation by log2(3) - 1),
  so NO absolute dwell cap holds at word level -- bounded-dwell
  results must come from integer realizability, which is exactly
  what (c) prices. GUARD (carried on the claim): sub-L3
  strip-language results for full T-orbits (the L320 lane) do NOT
  cap odd-point block dwells -- the odd-only corridor sits at the
  width-L3 Sturmian boundary stratum, where infinite words exist at
  every phase; nothing in this claim consumes L320.
  [map: T; odd points in Syracuse form; runs, dwell, and internal
  words per the setting above]
status: proved
tier: 1
depends_on:
  - L325
created: 2026-07-23T23:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/g2_divergence/div/L329_inblock_dwell_rigidity

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_proof|_proof]]: Proof of L329: exact integer bracketing for the letter dichotomy
(both parities of j), the no-11/no-222 cross-multiplications, Lemma
T by induction, the three-state transfer count W with its Padovan
recurrence, the geometric suppression with Abel summation, the
hover cap via 2^79 < 3^50, and the greedy real-interval fence.

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/_index|evidence/]]: Machine evidence for L329: exhaustive dichotomy and exclusion
sweeps on full blocks, W-recurrence vs brute enumeration, Lemma T
bijectivity, the run-count law on the four reference orbits,
exact-rational delta and hover certificates, and the dwell census
fence. Exact integer/Fraction arithmetic; exit 0 = green.

***

**Significance.** The rigidity engine of the reciprocal-sum floor program:
everything the lane knows about how long an orbit can sit inside one dyadic
block comes from here. Clause (a) turns in-block itineraries into words over
{1,2} forced by position; (b) makes the word language explicit (no 11, no 222)
and converts dwell into 2-adic depth E; (c) is the load-bearing theorem -- the
Terras bijection prices each word class at one residue class mod 2^{E_min(L)},
giving the run-count law that (d) and (e) spend. The suppression (d) says long
sub-modulus dwells are geometrically rare per block; the hover cap (e) says
super-modulus runs are exponentially rare in count. The fence (f) is
deliberately loud: word combinatorics alone can NEVER cap dwell, so every future
dwell theorem must go through integer realizability -- the
[[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/word_combinatorial_hover_caps/_index|word_combinatorial_hover_caps]]
route is walled by exactly this fence theorem, and the dwell-1 entry-pinning
route by its exact 4/9 density fence
([[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/dwell_one_entry_pinning/_index|dwell_one_entry_pinning]]).
The consumers in this corpus:
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]] (its
conditional hover kill (e) spends this claim's hover count cap), and the
run/entry accounting of the program carried on
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]] (consumed
here for the ambient distinct-values setup; its clause (b) mod-3 lemma is not
needed in this claim). The run-count law of (c) was later subsumed for large L
by the subadditive Sturmian-complexity law of
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]]
(p_j(m) <= m + 1, superseding this claim's multiplicative W-form for L >= 6 --
both stand, and a consumer cites the minimum; at seven small (j, L) points the
W-form here stays sharper).

**Later claims touching this one.** The hover channel this
claim's (e) counts is CLOSED on distinct-values
orbits by the dwell-cap theorem
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]]
(dwell_j <= 2 L*(j) - 1 unless the run is eventually periodic),
which routes through residue/suffix composition -- i.e. through the
integer-realizability side that (f) points to, vindicating the
fence. L343 is not part of this claim; nothing here consumes it.
The fence also holds one grade deeper than (f) states it: on the
bare valuation word,
[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93's Lemma V
makes every finite valuation word exactly one NONEMPTY odd residue
class, its stage-1 realizer chaining any finite depth schedule
through explicit positive integers]] -- so finite words are
unobstructed over the integers too, position ignored, and what a
sound dwell mechanism can still read is exactly the position/value
coupling that (c) prices; L93's dual contract names the same
boundary from its side (value growth, cross-word handoff, or the
infinite horizon). L93 too is context, not an input; nothing here
consumes it.

**What this claim does NOT assert.** No summable-over-blocks bound:
delta(L_0) is per-block density, and the (d) fence is part of the
statement. No individual dwell cap: (e) bounds hover COUNT, not
hover dwell, and (f) proves no word-level cap exists. No claim about
which words integers realize: the exhaustive small-scale dwell census
(evidence check 8) is a FENCE DATUM -- per-block max dwell tracks
L*(j) from just below (j = 12..16: max dwell 8, 8, 9, 10, 11 against
L*(j) = 10, 11, 11, 12, 13) and never crosses it in range -- never
evidence of a cap.

**Statement notes (fidelity).** The statement is the source row's canonical
content with its clause labels (a)-(f) kept. The L320 consumption guard is
carried on the row in the source registry and is kept in-statement here (it is a
fence about what the claim does NOT consume, load-bearing for route triage); the
door
[[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/r2_via_l320_strip_languages/_index|r2_via_l320_strip_languages]]
records the route it killed. The registry row's per-class count max(1,
2^{j+1-E}) is kept as stated (safe; the sharp count is max(1, ceil(2^j/2^E)) --
a factor two finer, unused downstream).

**Proof shape.** [_proof.md](_proof.md) proves (a) by exact integer
bracketing (both parities of j for the complement identity), (b) by
the two cross-multiplications, (c) by induction for Lemma T plus a
three-state transfer decomposition for W, (d) by assembling
(b)+(c) into the geometric form and an Abel summation
(q/(1-q) < 1 via 8 < 9), (e) from the unique-representative
threshold plus the integer certificate 2^79 < 3^50, and (f) by the
greedy interval induction. Evidence: exhaustive dichotomy/exclusion
sweeps on full blocks, W-recurrence versus brute enumeration, Lemma
T bijectivity by direct verification, the run law checked on the
four reference orbits, exact-rational delta and hover certificates,
and the dwell census fence ([evidence/](evidence/)).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L329 as the rigidity engine of its floor lane: everything the lane
knows about in-block dwell -- the word language, the Terras pricing,
the suppression and hover counts, and the loud realizability fence]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), with the two declared refinements (the prefix
form of the pin, which implies the record's same-word form, and the
kept-as-stated per-class count) named in the statement notes. Tier 1,
citing the grade of the independent refutation-charge whole-claim
review retained under
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/_index|evidence/verify/refutation_review_01e88d5a0/]]:
at subject revision 01e88d5a0 (the statement field, `_proof.md`,
`evidence/_index.md` and `evidence/main.py`, with L325's statement
field and the L325 and L329 standing rows) the reviewer
(fresh-context session, Claude Fable 5.1; `report.md`) ran twelve
attacks -- the complement identity at both parities, the (b)
compositions and count bounds, W by a pair-state dynamic program
against brute enumeration, the per-class count in its own units over
every odd x in B_j for j <= 20, Lemma T by inverse construction to
N = 14, the (d) algebra and constants as exact squared rationals, the
(e) chain to j = 3000, the (f) induction, the orbit-level law on every
odd seed below 2^13, the author evidence with six planted controls,
the consumption of L325 and L320, and the statement's edge cases --
and returned **refutation-failed** with six findings, none a
disproof; the grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) verified the extraction against the
frozen bytes, reran both evidence modes and the reviewer's legs,
re-derived clauses (a) to (f) with its own third-route spot-check
(`grader_spot.py`), graded the report **PASS** and asserted tier 1
for L329 as frozen at 01e88d5a0. No excluded material reached the
reviewer; the grade records no exposure. This card records that tier
citing the grade and asserts none of its own. The strongest attack
succeeded against the written proof, not the statement: the (f)
greedy induction as reviewed split the real block at the integer
threshold b_j, where the real threshold is c_j = (2^{j+2}-1)/3
(c_j - b_j = 1 for even j, 1/3 for odd j), so every nondegenerate
real interval inside (b_j, c_j) maps below 2^j (witness j = 2:
(4, 5) -> (13/4, 4)); the report's Finding 1 specified the corrected
argument (split at c_j; f_1[2^j, c_j) and f_2[c_j, 2^{j+1}) both land
in [2^j, 2^{j+1})), verified it exactly (Legs E1-E5), and the grade
re-derived it. Per the grade's first condition the current (f) text
of `_proof.md` differs from the reviewed text at 01e88d5a0 by exactly
this correction, and by nothing else; the statement field,
`evidence/_index.md`, `evidence/main.py` and the rest of `_proof.md`
are the reviewed bytes. The wording repairs the grade recommends but
does not require (Lemma T's omitted injectivity case, Finding 2; the
rotation-coding parenthetical as holding up to o(1) corrections,
Finding 3; the literal first conjunct of the evidence leg
"q/(1-q) < 1 via 8 < 9", Finding 5; the "exceptional prefix" wording,
Finding 6) are not applied and stand as findings on the record page.
L325 is not load-bearing (Finding 4 and the grade's section 4): the
only orbit property any step uses is the pairwise-distinct-values
hypothesis written into the statement, so `depends_on: [L325]` stays
as ambient context and this tier does not depend on L325's standing.
The earlier fresh-context harness retained under
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/_index|evidence/verify/]]
(`main.py`) is a leg without a report and confers no tier; the
standing rests on the proof, the evidence, and the filed record.

## Roadmap

- [x] Tier 1: the independent fresh-context refutation-charge review at
  subject revision 01e88d5a0, with its report (subject revision, paths,
  scope, verdict, independence section, parts (a)-(e)) and the distinct
  grader's grade (PASS, tier 1), is retained under
  `evidence/verify/refutation_review_01e88d5a0/` with the reviewer's legs,
  six planted controls and the grader's spot-check; the earlier reviewer
  harness under `evidence/verify/` is a leg without a report. The (f) proof
  text carries the one correction the grade's first condition names.
- [ ]
  [[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/multiblock_pinning/_index|multiblock_pinning]]
  (open, reopened from a scope-bounded kill): extend the single-block pin to
  position-tracked D-block words; the certified H_ub(D) table is the stated
  gate.

**Next:**
1. Walk
   [[research/g2_divergence/div/inblock_dwell_rigidity_l329/doors/multiblock_pinning/_index|multiblock_pinning]]:
   compute the certified H_ub(D) table (exact interval-IFS count plus Fekete
   subadditivity) and read whether fixed-D pinning beats the single-block law.
2. Adopt the sharp per-class count max(1, ceil(2^j/2^E)) -- a
   factor-two refinement over the kept-as-stated form -- only when
   a downstream consumer needs it.

## Research

Approaches and exploratory work concerning L329 are collected in
[[research/g2_divergence/div/inblock_dwell_rigidity_l329/_index|its research collection]].
