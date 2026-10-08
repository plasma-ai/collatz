---
name: theory/wall/wallb/value_law/L272_cycle_dichotomy_mechanism
desc: |
  L272 (cycle dichotomy mechanism): INTO-u chains are forward
  T_c-orbits, so a revisit forces a T_c-cycle through u and
  off-cycle u gives simple chains; every frontier rung is
  off-cycle (window-free), so the cycle-riding route to dB
  periodicity is unavailable. Rung-price identity s = v_2(q + c)
  = the anchor loop letter; B_1(r) = s r (c = -1 all r, c = +1
  certified r <= 10); anchor-entry lemma; pigeonhole floor; q = 3
  cycle inventory (three cycles vs one). Proved; map: M_{q,c}.
tags: []
sources: []
id: L272
statement: |
  CONVENTIONS. M_{q,c}, INTO-a chains, WALK-order words, budgets
  E, rho from the margin identity, the anchor loop letter
  s = v_2(q + c) and the loop-admitting set at the anchor fixed
  point as fixed on [[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]];
  rungs, spine budgets B_u(r), and the frontier law as fixed on
  [[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]];
  D_r = ord_{q^r}(2) and the companion block law as on
  [[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]].
  T_c is the full-extraction odd map u -> (q u + c) / 2^{v_2(qu+c)}
  on odd integers coprime to q. RESULTS. (M0, FUNCTIONAL-GRAPH
  DICHOTOMY) The state sequence of any INTO-u chain read backward
  from depth to anchor is a forward T_c-orbit; T_c is
  deterministic, so if a chain revisits a state the orbit is
  periodic from the first occurrence of that state, the terminal
  state u lies ON that T_c-cycle, and the chain's tail rides it;
  contrapositively, if u lies on no T_c-cycle then every INTO-u
  chain is SIMPLE (no repeated states). (CONSEQUENCE A,
  window-free) At q = 3, both signs: rungs are non-leaf anchor
  preimages, so T_c(u) = 1 for every rung u, and T_c(1) = 1;
  hence the forward orbit of a rung u != 1 is u, 1, 1, ... and
  never returns to u -- every rung is off-cycle, every INTO-rung
  chain is simple, and the cycle-riding mechanism for eventual
  periodicity of the spine increments dB_u(r) is structurally
  UNAVAILABLE. M0 forces the mechanism's unavailability, not the
  irregularity itself: the observed dB wobble stays data, and
  residue-box regularity mod D_r is not excluded (that question
  is L264's named open). Census corroboration: 46,925 chains into
  the 11 rungs (r <= 7, E <= 30) contain zero revisits. (M1,
  RUNG-PRICE IDENTITY) At every loop-admitting (q, c) -- exactly
  q + c = 2^s, the fixed-point set of L253, eight pairs with
  q <= 31 including composite q = 15 -- the anchor's self-loop
  letter equals s = v_2(q + c), so the frontier law reads as a
  TREE-VS-LOOP COMPETITION: the rung price min_u [e_u + B~_u(r)]
  races the loop cycle-mean s per level, and the law's trailing
  offset is -s (a single letter, not s(r + 1); witness r = 2,
  c = +1: min = 4 + 5 = 9, E_fail = 7 = 9 - s). All-ones spine:
  B_1(r) = s r holds at q = 3 with c = -1 EXACTLY for all r
  (letters are >= 1 and the all-ones ride realizes r), and with
  c = +1 (s = 2) is machine-certified for r <= 10 with budget cap
  E <= 20 sound (2r <= 20 makes the enumerated minimum the true
  minimum); the even-letter lemma holds generally (3 v + 1 = 2^e
  with v odd forces e even, e >= 2), and the single sub-2r
  candidate profile at r = 5 (E = 9) dies by exact partial-sum
  analysis. (M1-G, ANCHOR-ENTRY LEMMA) For odd q >= 3 and
  c = +-1, the M_{q,c}-predecessors of 1 (on all odd integers,
  q-divisible leaves included) are exactly
  {(2^e - c) / q : e >= 1, 2^e == c (mod q)} (oddness automatic);
  the anchor-adjacent letter set is at most one residue class mod
  ord_q(2), nonempty iff c lies in the subgroup <2> mod q. At
  loop-admitting pairs the class is e == s (mod ord_q(2)), the
  minimum s is attained UNIQUELY by the loop edge, and every
  proper entry costs e >= s + ord_q(2): the tree and the loop are
  never tied at the anchor. At non-admitting c in <2> the same
  class law holds with the minimal entry a proper rung ((5, +1):
  e == 0 mod 4, minimal entry (4, 3) = the 2-cycle partner); c
  not in <2> mod q iff depth-1 INTO-1 is EMPTY ((7, -1):
  ord_7(2) = 3, -1 not in {1, 2, 4}). (M2, PIGEONHOLE FLOOR) A
  depth-r chain confined to a finite state set S all of whose
  interior T_c-cycles have letter mean >= mu has total weight
  E >= mu (r - (|S| - 1)) (simple-cycle-plus-simple-path
  decomposition); machine-checked on all 4,106 INTO-1 chains
  (r <= 7, E <= 26) with S the chain's own states and mu = s, and
  a corrupted-floor control (mu + 1) bites at 18/18 probes.
  Contrapositive: in-window sub-mu spine growth would witness a
  new T_c-cycle. (CYCLE INVENTORY, q = 3) Exhaustive over odd
  minima <= 10^5 (orbit caps 10^15 in value, 3000 steps, zero
  aborts): c = +1 has EXACTLY the 1-loop (letter 2); c = -1 has
  the 1-loop (letter 1), the 2-cycle {5, 7} (letters 1, 2), and
  the 7-state 17-cycle (letter sum 11) -- three cycles versus
  one is the in-inventory sign asymmetry. The zero-abort property
  is admitting-specific (q = 21, admitting neither sign, aborts
  on roughly 9,170 minima per sign already at a sweep of minima
  <= 2 x 10^4): the inventory is claimed at q = 3 exactly. (ON-CYCLE CONTRAST) If u lies on a T_c-cycle of
  length L and letter total Sigma, chains may ride it:
  B_u(r + L) <= B_u(r) + Sigma (ride-append). In the certified
  dual windows: at (3, -1), B_5 = 2, 3, 5, 6, 8, ... and B_7
  mirror it with alternating dB (1, 2) resp. (2, 1), mean 3/2 =
  Sigma / L; at (5, +1) the ANCHOR itself rides the 2-cycle
  {1, 3} with dB = 1, 4, 1, 4, ... of period sum 5 -- exactly the
  companion block law rho'' = 25 rho + 7 2^E of L254 re-derived
  as spine arithmetic. FENCES. Revisit census r <= 7, E <= 30;
  the c = +1 certification of B_1(r) = 2r on this page is
  r <= 10; inventory minima <= 10^5 under the stated caps;
  on-cycle dB tables are dual-window-certified cells only;
  B_1 = s r at admitting pairs beyond q = 3 is checked in-window
  only (a general proof is open; at (3, +1) it fails from r = 22,
  L314); box exactness r <= 2 is L264's, unchanged.
status: proved
tier: 0
depends_on:
  - L253
  - L254
  - L264
created: 2026-07-24T00:00:00Z
updated: 2026-10-07T20:42:36Z
---

# theory/wall/wallb/value_law/L272_cycle_dichotomy_mechanism

[[theory/wall/wallb/value_law/_index|..]]

[[theory/wall/wallb/value_law/L272_cycle_dichotomy_mechanism/_proof|_proof]]: Proofs for L272: M0 (functional-graph dichotomy) with the
window-free Consequence A, M1 (rung-price identity; the minus
side exact for all r, the plus side certified r <= 10 with the
even-letter lemma and the r = 5 partial-sum kill), M1-G (the
anchor-entry lemma with its three consequences), M2 (the
pigeonhole floor by simple-cycle-plus-simple-path
decomposition), and the ride-append inequality.

[[theory/wall/wallb/value_law/L272_cycle_dichotomy_mechanism/evidence/_index|evidence/]]: Machine evidence for L272: Consequence A ground truth, the M0
revisit censuses (46,925 into-rung + 4,106 INTO-1 chains) with
a synthetic control, the M1 identity over the 8 admitting
pairs, B_1 = s r to r = 10 with the even-letter lemma and the
r = 5 kill, the -s witness, M1-G with both controls, the M2
floor with a corrupted control, the q = 3 inventory with the
q = 21 abort contrast, the ride-append tables, and the block
law as spine arithmetic. Quick ~1.1 s, full ~1.2 s.

***

The mechanism page behind the spine-growth skeleton: what the
cycle structure of the full-extraction odd map T_c can and cannot
explain about the increments dB_u(r).

## Significance

L264 leaves the growth law of B_u(r) as its named open, with the
increments wobbling irregularly. The most tempting mechanism —
chains that revisit a state and ride a cycle, forcing eventual
periodicity of dB — is here closed off structurally: INTO-u chains
are forward orbits of a deterministic map (M0), and every frontier
rung maps to the anchor in one step, so no rung lies on a cycle
(Consequence A). Whatever regularity dB has must come from
somewhere else; the D_r residue-box route on
[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]] stays
live. On the positive side, the page prices the competition the
frontier law expresses: the loop at the anchor charges s per
level (M1), tree entries at the anchor are never tied with the
loop (M1-G), any confined chain pays a pigeonhole floor (M2), and
the q = 3 cycle inventory is asymmetric across the sign — c = +1
has one cycle, c = -1 has three. One half of the Collatz
conjecture itself is the statement that the c = +1 inventory
stays that way with the minima bound removed. The on-cycle
contrast shows the dichotomy is not vacuous: at (5, +1) the
anchor rides its 2-cycle and the resulting dB period sum 5
re-derives the companion block law of
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]]
as spine arithmetic.

## Conventions

Map M_{q,c} and word/budget conventions as on
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]];
rung and B_u(r) conventions as on
[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]]. The
shared `tools` package fixes the map definitions. T_c here is the
full-extraction odd map: T_c(u) = (q u + c) / 2^{v_2(q u + c)},
defined on odd u coprime to q; a backward INTO-u chain read from
its deep end toward the anchor traverses exactly a forward
T_c-orbit, which is what M0 exploits.

## Scope

Everything structural (M0, Consequence A given the rung list, M1
identity, M1-G, M2, ride-append) is proved at the stated
generality. Everything enumerated is fenced: the revisit census
at r <= 7, E <= 30; the c = +1 all-ones certification at r <= 10
(the general-r question is settled negatively — see the
cross-note); the inventory at minima <= 10^5 with zero aborts;
the on-cycle dB tables at their dual-certified windows. M1-G
constrains only anchor-adjacent letters; it says nothing about
deeper word structure.

## Cross-note: all-ones optimality is resolved negatively

M1's natural strengthening — that the all-ones spine is optimal
at c = +1, B_1^+(r) = 2r for all r — is FALSE at general r: it is
certified for r <= 21 and refuted from r = 22, with true values
43, 44, 45 at r = 22, 23, 24, the mechanism being the death of
the letter-1 backward ray at 111 == 0 (mod 3), proved on
[[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]] with the
general-r reduction legs on
[[theory/wall/wallb/excursion/L288_m1g_reduction_legs/_index|L288]]. The
minus side B_1^-(r) = r is proved
for all r here (the ride argument), and this page's r <= 10
certification is a finite-range statement unaffected by the
refutation; within r <= 21 the two certifications agree. The
sharpened reading of M1: from depth 22 the tree beats the loop at
c = +1 via letter-1 rays off excursion peaks, while at c = -1 the
loop IS the letter-1 ray and never loses — who wins at depth is a
sign read.

**Area frame.** [[theory/wall/_index|The wall chapter's mechanism-closure
grading: the tempting cycle-riding route to dB periodicity is closed by
the page's own theorem, the cycle inventory's sign asymmetry is priced
exactly — one cycle against three — and who wins at depth, tree or loop,
is proved to be a sign read]].

## Standing

Proved claim; theorem cores M0, M1 (with its certified legs),
M1-G, and M2 carry proofs in [_proof](_proof.md). The page carries
no doors: the cycle-riding mechanism it was opened to test is
closed by its own theorem (Consequence A), the spine-growth
mechanism question lives on L264's door, and the general-r
all-ones question is resolved (cross-note above). Machine
evidence covers every load-bearing numeric. On 2026-10-07 the
statement's M1-G was corrected from the T_c-predecessors of 1 to
the M_{q,c}-predecessors on all odd integers (T_c is defined on odd
u coprime to q, yet the set holds the q-divisible leaves 21 at
(3, +1) and 3 at (3, -1) listed on
[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]];
dropping them instead would break "nonempty iff c in <2>" at
Wieferich q such as (1093, +1)), its FENCES gloss from "general
admitting pairs" to "admitting pairs beyond q = 3", with the
(3, +1) failure from r = 22
([[theory/wall/wallb/excursion/L314_diagonal_break/_index|L314]])
named, and the proof's r = 5 kill was repaired to exclude a = 0 by
e_0 >= 1 and to read 211 as the least rho over all depth-5 words
with letters >= 1, not a realized state.

## Roadmap

- [x] Proved: M0 with the window-free Consequence A, M1 (minus side
  exact for all r, plus side certified r <= 10), M1-G, M2, and the
  ride-append inequality (see [_proof](_proof.md)). Tier 0
  (author-recorded); machine evidence green in quick and full modes.
- [x] The cycle-riding route to dB periodicity is closed by the
  page's own theorem; the general-r all-ones question is resolved
  negatively (cross-note).
- [ ] B_1 = s r at admitting pairs beyond q = 3 is checked in-window
  only; no general proof is recorded, and the q = 3, c = +1
  refutation from depth 22 (cross-note) shows any general statement
  must carry the sign/depth read.
- [ ] The spine-growth mechanism itself is not this page's open — it lives on
  [[research/wall/wallb/value_law/spine_growth_skeleton_l264/doors/spine_growth_mechanism/_index|L264's
  door]].

**Next:** 1. Settle B_1 at the remaining admitting pairs: test
whether the c = -1 ride argument transfers where the loop is the
letter-1 ray, and where the tree first beats the loop at the
plus-type pairs, with the depth-22 ray-death mechanism as the
template. 2. Wire M2's contrapositive — in-window sub-mu spine
growth witnesses a new T_c-cycle — as a guard in the deeper
spine-growth runs the L264 door's depth extension calls for.
