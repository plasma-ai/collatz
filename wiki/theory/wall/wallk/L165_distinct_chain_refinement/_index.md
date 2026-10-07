---
name: theory/wall/wallk/L165_distinct_chain_refinement
desc: |
  L165 (distinct-chain window refinement, c = -1, root-parity
  split): the plain reading (any positive root) is refuted at every
  odd q >= 3 by the one-step partial-extraction chain (q - 1, 1);
  the odd-root reading is refuted at every odd q with
  oddpart(q - 1) > 1 and open exactly on the consolidated set
  {q odd : q - 1 a 2-power} = {3, 5, 9, 17, ...}; any odd-root
  violation forces v_r PROD(1 - 1/(q v_j)) < 1. Proved; map:
  charter M_{q,-1}, Syracuse block form.
tags: []
sources: []
id: L165
statement: |
  Work in the charter family M_{q,c} with q odd >= 3 and c = -1
  (odd step x -> qx - 1, even step x -> x/2), in Syracuse block
  form on odd v: S(v) = (qv - 1)/2^(v_2(qv - 1)). A BACKWARD CHAIN
  of depth r >= 1 is a tuple (v_0, ..., v_r) of positive integers
  with v_1, ..., v_r odd and q v_(j+1) - 1 = 2^(sigma_j) v_j,
  sigma_j >= 0 an integer, for j = 0..r-1; its budget is
  E = sigma_0 + ... + sigma_(r-1). For j >= 1 oddness of v_j
  forces sigma_j = v_2(q v_(j+1) - 1) (full extraction); at the
  root j = 0 any sigma_0 <= v_2(q v_1 - 1) is allowed (partial
  extraction), so v_0 may be even. The WINDOW inequality is
  2^E v_0 > q^r. The distinct-chain window question asks whether
  pairwise-distinctness of the values v_0, ..., v_r forces the
  window. Then: (1) PLAIN reading (v_0 any positive integer):
  FALSE at every odd q >= 3 -- the one-step partial-extraction
  chain (v_0, v_1) = (q - 1, 1) with sigma_0 = 0 has E = 0,
  distinct values, and 2^0 (q - 1) = q - 1 < q^1 (instances:
  (2, 1) at q = 3, (4, 1) at q = 5). (2) ODD-ROOT reading (v_0
  also odd; the chain is then a forward Syracuse orbit segment
  v_r -> v_(r-1) -> ... -> v_0 with pairwise-distinct values):
  FALSE at every odd q with oddpart(q - 1) > 1 -- equivalently
  every odd q >= 7 with q - 1 not a power of 2 -- by the one-step
  full-extraction chain (oddpart(q - 1), 1) with
  sigma_0 = v_2(q - 1): E = v_2(q - 1) and
  2^E oddpart(q - 1) = q - 1 < q. The witness family degenerates
  (v_0 = 1 = v_1) exactly when q - 1 is a 2-power. (3)
  CONSOLIDATED OPEN SET, part of the claim's scope: on
  {q odd : q - 1 a power of 2} = {3, 5, 9, 17, 33, ...}
  (q = 2^m + 1, m >= 1) the odd-root reading is neither proved
  nor refuted; no violation is known. Machine searches at the four
  smallest members find none, at fences that are part of this
  clause: q = 3 EXHAUSTIVE over all forward-Syracuse segments from
  odd seeds <= 2*10^5 (the length-500 segment cap never fires --
  every such segment reaches a repeated value within the cap);
  q = 5 FENCE-BOUNDED (the cap fires on 97010 of the 10^5 odd
  seeds <= 2*10^5, so the q = 5 negative evidence covers only the
  first 500 odd steps per seed and is materially weaker than the
  q = 3 leg); q = 9 zero violations over odd seeds <= 10^5 at
  depths r <= 40; q = 17 zero violations over odd seeds <= 2*10^4
  at depths r <= 20. (4) STRUCTURAL BOUND (proved, every odd
  q >= 3): the exact identity
  2^E v_0 = q^r v_r PROD_(j=1..r) (1 - 1/(q v_j)) holds for every
  odd-root chain, and 2^E v_0 = q^r is impossible at r >= 1
  (gcd(v_0, q) = 1); hence any odd-root violation of the window
  forces v_r PROD_(j=1..r) (1 - 1/(q v_j)) < 1, strictly, over its
  pairwise-distinct odd values. (5) LENGTH-<=2 EXCLUSION at q = 9
  (proved, exact): every odd-root chain of depth r <= 2 with
  pairwise-distinct values at q = 9 satisfies the window -- a
  depth-1 violation forces v_1 = 1, whose chain degenerates
  (v_0 = 1), and a depth-2 violation forces v_2 = 1 via
  3 (1 - 1/(9 v_1)) (1 - 1/(9 v_2)) >= 3 (8/9)(26/27) > 1, then
  v_1 = 1 = v_2 degenerates [map: charter family M_{q,-1},
  Syracuse block form; the shared tools package fixes the
  definitions].
status: proved
tier: 0
depends_on: []
created: 2026-07-23T22:20:00Z
updated: 2026-10-07T20:46:08Z
---

# theory/wall/wallk/L165_distinct_chain_refinement

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L165_distinct_chain_refinement/_proof|_proof]]: Proof of L165: the root-choice asymmetry, the one-step
plain-reading refutation (q - 1, 1) at every odd q, the odd-root
witness family (oddpart(q - 1), 1) with its exact degeneracy
locus q = 2^m + 1, the telescoped structural identity with
strictness by coprimality, the resulting bound, and the exact
depth-<=2 exclusion at q = 9.

[[theory/wall/wallk/L165_distinct_chain_refinement/evidence/_index|evidence/]]: Machine evidence for L165: the plain-reading and odd-root witness
families across q <= 199 with the exact degeneracy locus, the
open-set bookkeeping, the structural identity and window
equivalence in exact rationals on an enumerated chain battery,
the q = 9 depth-<=2 exclusion facts, and the four search legs
with their loud counts (q = 3 exhaustive with cap count 0, q = 5
fence-bounded with cap count 97010, q = 9 and q = 17
depth-capped).

***

**Significance.** The window inequality 2^E v_0 > q^r is the accounting shape of
descent for backward chains: the accumulated halving budget outruns the
q-multiplications. The distinct-chain question asks whether the cheapest
imaginable value-side hypothesis -- the chain never repeats a value -- already
forces that window, with no anchor, no realizability structure, and no residue
data. The answer is a root-parity split. With the root unpinned the question is
empty at every odd q: partial extraction at the root manufactures a one-step
violation (q - 1, 1) from nothing, so any consumer of "distinct values imply the
window" must pin the root odd before the question even becomes nontrivial. With
the root pinned odd the same one-step mechanism still kills the window wherever
q - 1 keeps an odd part -- and the two facts together are instructive: the
refutation is NOT uniform in q. The witness family (oddpart(q - 1), 1)
degenerates exactly where q - 1 is a 2-power, and the surviving open set {3, 5,
9, 17, 33, ...} is precisely that degenerate locus, not an artifact of any
search bound. What remains true everywhere is the structural bound: a violating
odd-root chain must hold its top value and its interior values so low that v_r
PROD(1 - 1/(q v_j)) drops below 1 -- pairwise-distinct odd values make that a
strong constraint (each value can appear only once, so the small factors are
spent quickly), and at q = 9 it already excludes violations of depth <= 2
outright. The open door
[[research/wall/wallk/distinct_chain_refinement_l165/doors/consolidated_open_set/_index|consolidated_open_set]]
carries the genuine unknown. Context: the honest phrasing of the open locus
requires the root-parity split -- a reading of this question that leaves the
root unpinned and still reports "open at q in {3, 5}" contradicts clause (1)
(the flag is recorded against
[[theory/wall/sign_datum/L147_sign_consumption_witnesses/_index|L147]] context in
prose; no upward dependency, and that claim's odd_root_refinement door carries
the same open set from the witness side).

**Conventions.** Charter family M_{q,c} at c = -1: odd step
x -> qx - 1, even step x -> x/2; q odd >= 3 varies and is named
per clause. Syracuse block form composes one odd step with its
full run of halvings: S(v) = (qv - 1)/2^(v_2(qv - 1)) on odd v.
Chains are written ROOT-FIRST (v_0, ..., v_r): the root v_0 is the
shallow end where partial extraction is permitted, and depth grows
toward v_r; under the odd-root reading the tuple reversed is a
plain forward S-orbit segment v_r -> ... -> v_0. The budget E
counts every extracted factor of 2 along the chain. This indexing
reverses the orbit order of
[[theory/wall/wallk/L284_diagonal_exact_mu/_index|L284]] (there v_0
starts the orbit at q = 3 and v_r = 1 ends it; here v_0 is the end),
and no anchor is imposed: chains here end at any root, not INTO 1.
The shared tools package fixes the map definitions.

**Scope.** Clauses (1), (2), (4), (5) are theorems with proofs on
[[theory/wall/wallk/L165_distinct_chain_refinement/_proof|_proof]], each
unbounded in q where stated. Clause (3) is exact finite data plus a
named unknown: the searches are machine-verified facts at their
stated fences (seed bounds, segment caps, depth caps -- each fence
is part of the clause, not a sampling convenience), and the
open-set identification asserts only that the witness family
degenerates exactly there and that no violation is known -- the
truth of the odd-root window on the set q = 2^m + 1 is NOT
asserted either way. The evidence honesty asymmetry is load-bearing
and stated in-claim: the q = 3 search is genuinely exhaustive for
its seed range (the cap never fires), while the q = 5 search is
fence-bounded (the cap fires on 97010 of 10^5 seeds), so the two
negative results carry different weight.

**Area frame.** [[theory/wall/_index|The wall chapter's grading discipline
— refutations stated with their exact class boundary — is this
claim's shape: the cheapest value-side hypothesis is refuted at
every q off the 2-power locus by an explicit one-step chain, the
open residue is consolidated to exactly the witness family's
degeneracy locus, and the structural bound prices what any
violation must pay]].

**Standing.** Proved (see
[[theory/wall/wallk/L165_distinct_chain_refinement/_proof|_proof]]); the open clause is
carried by the door
[[research/wall/wallk/distinct_chain_refinement_l165/doors/consolidated_open_set/_index|consolidated_open_set]].
Machine evidence green in quick and full modes: the plain-reading witness family
across q <= 199 with the named instances, the odd-root witness family with its
exact degeneracy locus, the 2-power enumeration of the open set on [3, 31], the
structural identity in exact rational arithmetic on an enumerated chain battery,
the strictness lemma, the q = 9 depth-<=2 exclusion facts, and all four search
legs with their loud counts (q = 3 cap count 0, q = 5 cap count 97010 reproduced
exactly). The grade is the author's (tier 0). On 2026-10-07 the proof's
depth-3 remark at q = 9 (section 4) was corrected from "v_3 = 3 survives the
counting" to "the same two moves close depth 3, and every depth r <= 10", since
v_3 >= 3 gives the bound's product >= (26/9)(8/9)^2 = 1664/729 > 1; clause (5)
is unchanged.

## Roadmap

- [x] Proved: the plain-reading refutation at every odd q, the
  odd-root refutation off the 2-power locus with its exact
  degeneracy, the structural bound (4), and the q = 9 depth-<=2
  exclusion (see
  [[theory/wall/wallk/L165_distinct_chain_refinement/_proof|_proof]]).
  Tier 0 (author-recorded).
- [x] Evidence green in quick and full modes: witness families
  across q <= 199, the structural identity in exact rationals, and
  all four search legs with their loud counts.
- [ ]
  [[research/wall/wallk/distinct_chain_refinement_l165/doors/consolidated_open_set/_index|consolidated_open_set]]
  (open): the odd-root window on {q = 2^m + 1} -- a genuine unknown, both
  directions live.
- [ ] The q = 5 negative evidence is fence-bounded (cap fires on
  97010 of 10^5 seeds) and materially weaker than the exhaustive
  q = 3 leg.

**Next:** 1. The door's refutation instrument at q = 5: a search
shaped by the structural bound (small odd values first, exact
rational bookkeeping of the running product) over the unresolved
deep segments. 2. The door's proof direction: extend the q = 9
depth-<=2 template -- the bound plus distinctness closing small
depths -- looking for a handle uniform in depth, with the anchor
collapse S(1) = 1 on the 2-power set as the special structure.
3. Strengthen the q = 5 leg past the 500-step cap to bring its
negative evidence up to the weight of the q = 3 leg.

## Research

Approaches and exploratory work concerning L165 are collected in
[[research/wall/wallk/distinct_chain_refinement_l165/_index|its research collection]].
