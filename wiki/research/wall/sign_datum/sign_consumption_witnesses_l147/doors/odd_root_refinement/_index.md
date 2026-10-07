---
name: research/wall/sign_datum/sign_consumption_witnesses_l147/doors/odd_root_refinement
desc: |
  Open door: the odd-root distinct-chain refinement of the
  minus-side window failure. On the fiber {q : q - 1 a 2-power} =
  {3, 5, 9, 17, 33, ...} the family witness degenerates to the
  non-distinct pair (1, 1), and whether any odd-root
  distinct-valued backward M_{q,-1}-chain violates the window is
  open at every member. Bounded searches at q in {3, 5, 9, 17}
  find none. A q = 3 proof would localize the q = 3 consumption
  content to the cycle-adjacent regime.
tags: []
sources: []
status: open
created: 2026-07-23T20:30:00Z
updated: 2026-10-07T20:56:42Z
---

# research/wall/sign_datum/sign_consumption_witnesses_l147/doors/odd_root_refinement

[[research/wall/sign_datum/sign_consumption_witnesses_l147/doors/_index|..]]

***

**Status: open.**

**The problem.** The claim's (b) kills the minus-side window with
maximally cheap chains -- cycle-riding pairs and partial-extraction
roots. The refinement asks the same question on honest chains: can
an odd-root, distinct-valued backward M_{q,-1}-chain violate
2^E v_0 > q^r? The answer is yes wherever the family witness
(oddpart(q-1), 1) is distinct-valued -- every q with q - 1 not a
2-power, e.g. (3, 1) at q = 7 -- and open on the complementary
fiber {q : q - 1 a 2-power} = {3, 5, 9, 17, 33, ...}, where the
witness degenerates to (1, 1) and witnesses nothing.

**Why the fiber is hard.** q = 2^k + 1 makes q - 1 purely a 2-power,
so the cheap first move q*1 - 1 = q - 1 extracts to the root 1 and
collapses distinctness. A violating distinct chain must keep
2^E v_0 < q^r while every intermediate value stays odd and fresh --
the 2-adic rigidity of the fiber is exactly what the searches feel:
bounded enumerations (odd roots, distinct values; boxes documented
in the evidence) find no violation at q in {3, 5, 9, 17}.

**Stakes.** If the odd-root distinct-chain window HOLDS for
M_{3,-1}, the q = 3 consumption content of (a)-(b) localizes to the
cycle-adjacent regime -- the flip would live entirely on chains that
revisit values or extract at the root -- pointing at the cycle side
law (c) as the real carrier of the q = 3 witness. If instead a
violation exists, the witness hardens to honest chains on the fiber.
Either resolution sharpens the witness; neither voids it: the
committed schema form carries no distinctness hypothesis, so the
claim's certified flip stands regardless.

**What closing it takes.** Per fiber member: either a distinct-chain violation
found by a deeper search (L147's recorded searches are shallow boxes, and
L165's q = 3 leg is exhaustive only over odd seeds <= 2*10^5; a by-tops
enumeration with a distinctness pruning lemma is the natural next tool), or a
2-adic rigidity argument that odd-root distinct chains on q = 2^k + 1 satisfy
the window -- plausibly via the tower identity's channel arithmetic (L176's
terrain) or the fragment machinery of
[[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_index|L159]]. The
chain-side theory of the same open set -- the root-parity split, the structural
product bound, and the q = 9 depth-<=2 exclusion -- is
[[theory/wall/wallk/L165_distinct_chain_refinement/_index|L165]], whose
[[research/wall/wallk/distinct_chain_refinement_l165/doors/consolidated_open_set/_index|consolidated_open_set]]
door is this question's other face; a resolution lands on both doors at once.
