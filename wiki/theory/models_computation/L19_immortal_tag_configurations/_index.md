---
name: theory/models_computation/L19_immortal_tag_configurations
desc: |
  L19 (immortal tag configurations): De Mol's system D has immortal
  configurations -- two explicit periodic words, periods 4 (from
  aabcabcaaa) and 40 (from a^9 bc a^3), minimal -- and all 265,719
  nonempty words of length <= 11 are classified (halt /
  first-reach-pure-a-then-halt / exactly these two cycles; zero
  unresolved). Both cycles avoid L18's invariant R. Corollary: no
  GLOBAL termination certificate for D exists; certificate search
  must relativize. Proved; map: tag system D.
tags: []
sources: []
id: L19
statement: |
  Conventions as in L17: D is the 2-tag system over {a, b, c} with
  P(a) = bc, P(b) = a, P(c) = aaa, halting on words of length < 2,
  one step deleting the first two symbols and appending the head
  symbol's production; n >= 1 is encoded as a^n; T is the shortcut
  map; R is the regular language of L18. Claims: (i) u = aabcabcaaa
  satisfies step^4(u) = u and no earlier iterate returns to u.
  (ii) v = a^9 bc a^3 satisfies step^40(v) = v, minimally, with all
  40 iterates distinct. (iii) Of the 265,719 nonempty words over
  {a, b, c} of length <= 11, every word either (a) halts, (b) first
  reaches a pure-a word a^k with 2 <= k <= 29 -- first-hit
  semantics: k is the FIRST pure-a word met, later pure-a words on
  the same run may exceed 29, and the bound 29 is attained -- and
  then halts, the run of D from a^k halting for every such k by
  direct finite computation (equivalently by L17 (iii) plus the
  T-orbit of every k <= 29 reaching 1), or (c) has an orbit entering
  one of exactly the two cycles of (i) and (ii). Immortal start
  words first occur at length 9 (486 of them); through length 11
  there are 15,066; no word is unresolved. Scope: the classified
  objects are START words of length <= 11 and clause (c) is
  orbit-phrased; the cycles themselves contain words of lengths
  9..10 (period 4) and 9..17 (period 40), with minimal on-cycle
  length 9 for both (abcaaabca and aaabcbcaa). (iv) Both cycles
  avoid R: none of the 44 on-cycle words is in R -- every on-cycle
  word either contains an internal a-block (a maximal a-block with
  b/c on both sides; 35 of the 44) or has nonempty a-blocks at both
  ends with a b/c between (the other 9, all on the period-40 cycle,
  v among them), and an R-word admits neither pattern, its a's being
  confined to one end. Corollary: D is not uniformly terminating; no
  certificate method sound for termination from ALL configurations
  (a monotone well-founded interpretation on the full word set, a
  global path order, a global match-bound certificate) can succeed
  on D. Certificate search must relativize to a step-closed superset
  of the encodings that excludes the cycles -- e.g. L18's R, and
  R-relative termination is exactly the conjecture by L18 (delta).
  [map: tag system D; no claim about T beyond what enters through
  L17 in clause (iii)(b)]
status: proved
tier: 0
depends_on:
  - L17
  - L18
created: 2026-07-23T16:50:00Z
updated: 2026-10-07T20:27:05Z
---

# theory/models_computation/L19_immortal_tag_configurations

[[theory/models_computation/_index|..]]

[[theory/models_computation/L19_immortal_tag_configurations/_proof|_proof]]: Proof of L19 (immortal tag configurations): both periodic traces
as exact finite computations (the period-40 trace in the
appendix), the census method with its tripwires and grounding,
the two-pattern R-avoidance argument, and the corollary that no
global termination certificate exists.

[[theory/models_computation/L19_immortal_tag_configurations/evidence/_index|evidence/]]: Machine evidence for L19: both periodic traces word-by-word with
minimality and distinctness, on-cycle length sets, R-avoidance by
two testers plus the two-pattern criterion with the exact 35/9
split, grounding of every first-hit pure-a value, the exhaustive
census with third-cycle and guard tripwires and an armed-tripwire
control, and mutation falsifiability (48 single-letter mutants,
three production mutations).

***

**Significance.** This is the negative structural fact that shapes
the whole certificate program: D, the machine whose halting from
encodings IS the conjecture
([[theory/models_computation/L17_tag_system_equivalence/_index|L17, whose
bridge clause (iii) also grounds the census's first-hit funnel]]),
does not terminate from arbitrary
configurations. Any termination-proving technology that certifies
the full configuration space -- global interpretations, global path
orders, global match-bounds -- is refuted by the word u before it
starts. The corollary redirects rather than ends the program: since
every configuration reachable from an encoding stays inside
[[theory/models_computation/L18_regular_over_approximation/_index|L18]]'s
invariant R, and both cycles live outside R, certificates
relativized to R remain possible -- and by L18 (delta) that
relativized target is exactly the conjecture. The classification
clause (iii) is the exhaustive small-word census grounding the
claim that these two cycles are the ONLY immortal behavior below
length 12: nothing else cycles, nothing is left unresolved, and
every mortal word funnels through a first pure-a hit a^k with
k <= 29.

**Fidelity note on (iv).** The two-pattern criterion in the
statement (internal a-block, or a-blocks at both ends with b/c
between) is the corrected form: an earlier justification -- "each
loop word has an a-block strictly between b/c letters" -- is FALSE
for 9 of the 40 words on the period-40 cycle, including v itself,
whose a-blocks touch the word ends. The mechanical conclusion (all
44 words outside R) was never in doubt; the repaired criterion is
what a correct hand-check needs, and the evidence checks the
patterns and the non-membership independently.

**Scope remark: a third cycle beyond the census horizon.** The
census's "exactly these two cycles" is a claim about START words of
length <= 11 and nothing more: D has at least one further immortal
cycle, discovered by an independent verification's pump-family
search -- period 120, minimal on-cycle word aaaaabcbcbcaaaa (length
15), on-cycle lengths 15..32, verified by exact step^120 return with
all 120 iterates distinct. It is invisible to the census because its
basin starts higher: exhaustive classification of ALL start words of
lengths 12, 13, and 14 shows the first start words reaching it have
length exactly 13 (2,187 of them), and no fourth cycle appears
through length 14. The corpus-coherence checks extend: all 120
on-cycle words avoid R, covered by the same two patterns as clause
(iv) (105 internal-a-block, 15 both-end). The corollary is
unaffected -- any single immortal configuration refutes global
termination certificates -- but a reader must not extrapolate the
two-cycle inventory beyond length 11.

**How to verify.** [_proof.md](_proof.md) contains both full traces
(the period-4 trace inline, the period-40 trace as an appendix), the
census method, and the R-avoidance argument from the shape of R.
`evidence/main.py` re-runs both traces step-exactly with minimality
and distinctness, checks the on-cycle length sets and minimal words,
verifies R-avoidance three ways (regex tester, shape parser, and the
two-pattern criterion, including that exactly 9 words are
criterion-2-only), grounds every first-hit value k = 2..29 by direct
simulation to halt plus the T-orbit reaching 1, re-runs the census
(length <= 9 quick, <= 11 full) with third-cycle and guard
tripwires plus an armed-tripwire control, and proves the harness
falsifiable by mutation (every single-letter perturbation of either
witness must fail its period-return; perturbed productions must
break the period-4 cycle). Measured runtime ~0.1 s (`--quick`),
~0.4 s (full; the census memoizes across start words).

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the certificate program this claim bounds: its
immortal cycles are why every certificate in the area relativizes
to a step-closed superset of the encodings]].

**Standing.** Proved: the periodicity claims are exact finite computations
reproduced in full on [_proof.md](_proof.md), the census is an exhaustive finite
scan with its method stated, and the R-avoidance argument is self-contained
given L18's shapes. Machine evidence green in both modes. Author-recorded at
tier 0. An independent fresh-context refutation review is described here as
having re-simulated both cycles word-by-word on its own engine, re-classified
all 265,719 words of length <= 11 with independent first-hit semantics (exact
agreement, census extended exhaustively through length 14), re-implemented R
from L18's statement text and re-checked all 44 on-cycle words and the
two-pattern split, audited the corollary logic and the dependency boundary,
and run an original pump-family attack -- whose one discovery, the third cycle
above, is a scope sharpening rather than a refutation, the census horizon
holding exactly as stated; no report, grade or verification record of that
review is retained in this repository, so it warrants no tier, and the claim
stands as author-recorded until a record is filed under `evidence/verify/`.
The attack program run to ground is recorded at the
[[research/models_computation/immortal_tag_configurations_l19/doors/refute_the_witnesses/_index|refute_the_witnesses]]
door; the unsearched literature question is held open at the
[[research/models_computation/immortal_tag_configurations_l19/doors/novelty_against_the_literature/_index|novelty_against_the_literature]]
door, and the [[../library/de_mol_2009_solvability_boundaries_tag_systems/_index|computation shelf lists De
Mol's 2009 solvability-boundaries survey for that charged search]] — a carded input to the open door, not grounding for the claim. No kernel formalization
exists or is named for this claim.

## Roadmap

- [x] Proved: both periodic traces are exact finite computations
  reproduced in full on [_proof.md](_proof.md); the census is
  exhaustive through length 11; R-avoidance holds by the repaired
  two-pattern criterion (repair disclosed in the fidelity note).
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes (both cycles
  re-simulated, all words re-classified through length 14, R
  re-implemented from L18's statement text, the period-120 third cycle
  found as a scope sharpening) left none.
- [x] Machine evidence green in both modes, with mutation falsifiability;
  refutation program walled at
  [[research/models_computation/immortal_tag_configurations_l19/doors/refute_the_witnesses/_index|refute_the_witnesses]].
- [ ] Literature novelty unsearched:
  [[research/models_computation/immortal_tag_configurations_l19/doors/novelty_against_the_literature/_index|novelty_against_the_literature]].
- [ ] The cycle inventory is fenced at the census horizon: two cycles
  through start length 11, three through 14; nothing is known beyond.
- [ ] Kernel: no Lean declaration exists for this claim. The witness
  clauses (i)/(ii) and the R-avoidance clause (iv) are finite exact
  computations a kernel `decide` reaches directly; the census clause
  (iii) is the blocker — 265,719 start words each simulated to halt,
  first pure-a hit, or cycle entry, a sweep orders of magnitude past
  the corpus's largest kernel census (L213's 6,195 fixed-length
  words), needing a verified-reflection simulation layer before
  whole-statement coverage is realistic. A witnesses-plus-avoidance
  fragment would be a disclosed partial warrant, never
  whole-statement coverage.
- [ ] The arithmetic-side boundary is chartered at the
  [[research/models_computation/immortal_tag_configurations_l19/doors/minimal_programmable_extension/_index|minimal_programmable_extension]]
  door; the first pass at its bar (a) is filed on the
  [[research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/_index|minimal_gap_object]]
  lead (tier 0): compiler probe green at modulus 6Q, the single-completion fence
  with its exact criterion, the open-band modulus axis, the state-sharing
  bound. Open there: the reachability-restricted gap, the decrement-routed
  sharing case, GCF(3).

**Next:**
1. Search the tag-system immortality literature (the
   novelty_against_the_literature door names Wang, Cocke-Minsky, the
   mortality-problem tradition) -- attribution, plus possible census
   techniques.
2. Push the cycle census beyond start length 14, where the cycle
   inventory (three cycles through start length 14) is unfenced.

## Research

Approaches and exploratory work concerning L19 are collected in
[[research/models_computation/immortal_tag_configurations_l19/_index|its research collection]].
