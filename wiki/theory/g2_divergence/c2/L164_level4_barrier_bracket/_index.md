---
name: theory/g2_divergence/c2/L164_level4_barrier_bracket
desc: |
  L164 (level-4 barrier bracket): 321/500 <= gamma*_4 <= 1 +
  log2(44769/50000) < 8406/10000 for the level-4 congruence-counting
  class (i)-(vii) -- floor by windowed-descent certificates (window
  depth 78, both signs, identical value), ceiling by the steered
  witness's Perron certificate lam = 44769/50000. Strict rise over
  the k = 2 ceiling: 321/500 > log2(191/125), an exact two-point
  comparison; monotonicity in k not asserted. Proved; map: T_eps
  (3n+-1) shortcut.
tags: []
sources: []
id: L164
statement: |
  Work with the shortcut maps T_eps (eps in {+1, -1}) on positive
  integers, the level-4 congruence-counting class (i)-(vii) of L15
  (residue classes mod 3^4 = 81), and element models in the sense of
  Definition R1 (L88). Let gamma*_4 denote the infimum of counting
  exponents over R1 element models of (i)-(vii) at level 4 at a
  fixed sign (the two signs agree under the L16 negation transport).
  Then: (a) [floor] gamma*_4 >= 321/500: every R1 element model of
  (i)-(vii) at level 4 has counting exponent at least 321/500 =
  0.6420, certified by windowed-descent certificates under the L58
  window-schedule schema at window depth D = 78 on the 1/10000
  exponent grid (one certificate per sign, identical value).
  (b) [ceiling] gamma*_4 <= 1 + log2(44769/50000) < 8406/10000: the
  level-4 steered witness (L432) is an R1 element model of (i)-(vii)
  at eps = -1 with left Perron certificate lam = 44769/50000 and
  counting exponent at most 1 + log2(lam), transported to eps = +1
  by L16; the decimal bound is grid-tight (1 + log2(44769/50000) >=
  8405/10000). (c) [strict rise] the level-4 floor strictly exceeds
  the k = 2 ceiling: 321/500 > log2(191/125) >= gamma*_2 (L89), an
  exact two-point comparison of certified endpoint values
  (2^321 * 125^500 > 191^500); no monotonicity of k -> gamma*_k is
  asserted. (d) [barrier] Consequently no derivation sound over
  (i)-(vii) at level 4 certifies positive density, a counting
  exponent above 1 + log2(44769/50000), or co-x^delta completeness.
  Search scope is part of the claim: the ceiling is the best value
  found by the P2 steering search (search-best, not
  schedule-optimal) and the floor is the best value of the staged
  window search (stage-best); neither endpoint is asserted optimal.
  [map: T_eps (3n+-1) shortcut, both signs; witness at eps = -1]
status: proved
tier: 0
depends_on: [L58, L89, L432]
created: 2026-07-23T22:05:00Z
updated: 2026-10-07T22:40:55Z
---

# theory/g2_divergence/c2/L164_level4_barrier_bracket

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L164_level4_barrier_bracket/_proof|_proof]]: Proof of L164: the level-4 availability structure, the
window-flow floor under the L58 schema (gamma = 321/500), the
steered-witness ceiling via the left Perron certificate
lam = 44769/50000 with the L432 modelhood lemma quoted as
dependency input, the exact strict-rise comparison against the
k = 2 ceiling, the bracket order, and the barrier consequences.

[[theory/g2_divergence/c2/L164_level4_barrier_bracket/evidence/_index|evidence/]]: Machine evidence for L164: fresh re-verification of the four
pinned bracket certificates (window floors and steered ceilings,
both signs) -- availability scans, exact big-integer window-flow
recomputation, left Perron and cap checks, decimal bounds with
grid tightness, mirror relation -- plus the exact strict-rise and
bracket-order comparisons. ~0.15 s quick, ~0.2 s full.

***

**Significance.** This claim is the level-4 endgame of the barrier
program: it pins the level-4 barrier value gamma*_4 inside an exact
bracket [0.6420, 0.8406) and -- the load-bearing point -- certifies
that the barrier RISES strictly from level 2 to level 4: the level-4
floor 321/500 exceeds the level-2 ceiling log2(191/125) < 6118/10000.
Congruence information deepens the barrier: what level-2 data provably
cannot rule out, level-4 data provably prices higher. The comparison
is two-point -- certified floor at k = 4 against certified ceiling at
k = 2 -- and nothing about intermediate levels or monotonicity of
k -> gamma*_k is asserted; the k = 3 bracket
([[theory/g2_divergence/realization/L113_level3_density_barrier/_index|L113]])
carries the same
caveat. Both endpoints carry their search scope in the statement:
the ceiling is the best schedule the P2 steering search found, the
floor the best value of the staged window search, and either endpoint
moving would sharpen, not break, the claim.

**The certificates are the claim.** The four pinned certificates in
[evidence/assets/](evidence/) are the load-bearing objects; the prose
here and in [_proof.md](_proof.md) exists to state exactly what they
certify and under which soundness schema. The floor rides the
[[theory/g2_divergence/c2/L58_window_schedule_certificates/_index|window-schedule
schema (L58), whose soundness theorem is what makes the floor
certificate force every R1 model's exponent]]: a
windowed min-steering flow with retire policy, weight vector, and
band [2^65/3^18, 2^66/3^18] whose verified return ratio r > 1 forces
every R1 model's counting exponent to at least 321/500 (realization
ceilings cap windowed values, so both ends bound the same quantity).
The ceiling rides the level-4 steered witness
([[theory/g2_divergence/c2/L432_level4_steered_witness/_index|L432]]): a steering
schedule on the 27 available classes mod 81 whose left Perron
certificate lam = 44769/50000 gives a model of counting exponent at
most 1 + log2(lam), at eps = -1 natively and at +1 by the
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]
negation transport; the two signs' certificates are exact mirrors of
one another (sigma_+1(a) = -sigma_-1(-a), v_+1(a) = v_-1(-a)).

**How to verify.** [_proof.md](_proof.md) states the full argument:
the availability structure at level 4, the window-flow semantics and
the L58 instantiation for the floor, the Perron/cap semantics for the
ceiling with the steered-witness lemma quoted as the dependency input,
and the exact integer comparisons behind the strict rise, the decimal
bound, and the bracket order. `evidence/main.py` re-verifies all four
certificates from scratch -- fresh implementation of the window-flow
recomputation and every inequality in exact integer/Fraction
arithmetic -- plus the one-shot comparisons; quick mode covers the
eps = -1 pair, the full run adds eps = +1 and the mirror relation.

**Honesty: statement source and dependency shape.** This bracket is a
certificate row: its content is what the four certificates certify,
reconciled here into one claim. A distinct rigidity lemma (the
27-class availability scan, the 3-lift partition of Z/81, and the
never-prune/never-steer-mod-27 facts) historically shared this
claim's name; that content scopes the steering SEARCH, is never
consumed by the emitted certificates -- verification runs on the full
81-state automaton -- and lives with the steered-witness construction
([L432](../L432_level4_steered_witness/_index.md)), not here. The
ceiling leg's modelhood (schedule + Perron
certificate + cap imply an R1 model at the stated exponent) is the
steered-witness lemma, a named dependency (L432) quoted in _proof.md,
not re-derived on this page; the k = 2 comparison value log2(191/125)
is likewise cited
([[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]).
Everything else -- certificate semantics,
re-verification, and the exact arithmetic -- is fresh here.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L164 as the barrier program's level-4 endgame: the certified bracket
whose strict rise over the level-2 ceiling proves congruence
information deepens the barrier]].

**Standing.** Proved at the stated search-best scope by the argument
in [_proof.md](_proof.md) over the named dependencies, with all four
certificates machine-re-verified end to end. The two doors record the
live successor moves:
[[research/g2_divergence/c2/level4_barrier_bracket_l164/doors/tighten_the_ceiling/_index|tightening the ceiling]] (the steering search is
locally exhausted at singles and pairs; richer move classes are
untried) and [extending the floor](../../../../research/g2_divergence/c2/level4_barrier_bracket_l164/doors/extend_the_floor/_index.md)
(the window search's own growth data and an unexplored certificate
family).

The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review -- the statement matched to the
pageless certificate row of record (floor, grid-tight ceiling, the
strict rise as a two-point comparison with no monotonicity claim, the
search-best scope in-statement), with the record's alias-collision
hygiene note verified resolved exactly as demanded and the k = 2
comparison value verified correctly re-routed to its true owner; every
reduction re-derived by hand (all four exact-integer one-shots, the S^T
v entrywise law with its steered odd edges, the 27-class availability
partition, and the barrier consequences from modelhood, with floor
soundness riding L58's schema per the consumption audit); both evidence
modes green, recomputing everything from the four pinned assets with
four asset mutants convicting red and fast; both doors matched to the
certificates' own search metadata including the declared
transport-not-native +1 leg; and an original full second-route
implementation from the _proof.md semantics (own flow DP, own
Perron/acyclicity/cap checks, own mirror and bigint one-shots, all
green) adding three tightness pins the evidence never checks -- the
floor r exactly min T_a/c_a with zero slack, the raw Perron ratio
exactly equal to the pinned lam_raw, and the cap tight to sub-integer
margin -- that failed to refute the claim. The review's two findings
are folded as they stand: the stale "Remark R-c" citation in
[_proof.md](_proof.md) points at the filed L58's consumption audit
with the old name attributed, and the dependency question was settled
by a ruling of which no record is retained (the frontmatter keeps the
row's [L58, L89, L432]; the statement's direct invocations of L15's
axioms, Definition R1, and the L16 transport are reachable through
those listed dependencies, and this sentence records the direct
consumption). The review's harness is retained under
[[theory/g2_divergence/c2/L164_level4_barrier_bracket/evidence/verify/_index|evidence/verify/]]
as a reviewer leg (one declared committer edit: the pinned-asset path
re-anchored to the script's location); no report, grade or other record
of the review (revision, scope, verdict) is retained there, so it
confers no tier.

## Roadmap

- [ ]
  [[research/g2_divergence/c2/level4_barrier_bracket_l164/doors/extend_the_floor/_index|extend_the_floor]]
  -- the staged search stopped at its budget, not at a wall.
- [ ]
  [[research/g2_divergence/c2/level4_barrier_bracket_l164/doors/tighten_the_ceiling/_index|tighten_the_ceiling]]
  -- single- and pair-move local search exhausted; richer move classes untried.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision, paths
  and verdict, graded by a separate grader. The review described in Standing
  left only its harness there.

**Next:**
1. Push the odd-depth window ladder past o = 18 with the same
   retire-policy family (compute, not ideas; the extend-the-floor
   door's growth figures are not carried by the pinned certificates)
   -- raising the floor widens the strict-rise margin.
2. Try the partial-retirement certificate family at level 4 --
   unexplored by any level-4 engine (policy direction on L58's
   partial-retirement door).
3. Attack the ceiling with the untried move classes: triples,
   annealing-style walks, structured lifts of the level-3 runner-up
   schedules.

## Research

Approaches and exploratory work concerning L164 are collected in
[[research/g2_divergence/c2/level4_barrier_bracket_l164/_index|its research collection]].
