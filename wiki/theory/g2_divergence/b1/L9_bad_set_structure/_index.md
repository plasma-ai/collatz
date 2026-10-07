---
name: theory/g2_divergence/b1/L9_bad_set_structure
desc: |
  L9 (bad set structure): under the charter map C, the bad set B
  (orbits never reaching 1) is forward-closed, sits entirely above
  the verified floor V = 2^68, and splits as B_div ⊔ B_cyc --
  divergent orbits tend to infinity, cyclic ones ride nontrivial
  C-cycles above V. Every B-orbit passes through its minimum, giving
  B nonempty iff S_V = {m > V : sigma_T(m) = infinity} is nonempty
  and B = union of predecessor trees rooted in S_V. Proved; map: C,
  with T/Syr bridges.
tags: []
sources: []
id: L9
statement: |
  Let C be the charter map (C(n) = n/2 for even n, 3n + 1 for odd
  n), T the shortcut map (T(n) = n/2 for even n, (3n + 1)/2 for odd
  n), and Syr the Syracuse odd-to-odd map
  (Syr(n) = (3n + 1)/2^{v2(3n+1)} for odd n). Let
  B = {n in Z_{>=1} : the C-orbit of n never contains 1}, and let
  V = 2^68 be a verified convergence floor (every n <= V reaches 1
  under C; literature input, Barina 2020). Write sigma_M(n) for the
  least k >= 1 with M^k(n) < n (infinity if none), M = C or T. Then:
  (0) MAP BRIDGE: for every n in Z_{>=1}, the T-orbit value set of n
  is contained in the C-orbit value set, and every C-orbit value is
  either a T-orbit value or equals 3m + 1 for an odd T-orbit value m
  occurring immediately before it; the C-orbit contains 1 iff the
  T-orbit contains 1; and for every bound x >= 1 the C-orbit dips
  <= x iff the T-orbit dips <= x. Consequently B is the same set
  whether defined by C- or T-orbits, and for odd n also by
  Syr-orbits.
  (a) FORWARD CLOSURE: if n in B then every C-orbit value of n is in
  B; C(B) is a subset of B; and for n > 1, n in B iff C(n) in B.
  (b) FLOOR: for every n in B and every k >= 0, C^k(n) > V; in
  particular min B > V = 2^68.
  (c) DECOMPOSITION: B = B_div disjoint-union B_cyc, where B_div is
  the set of n in B whose C-orbit values are pairwise distinct
  (equivalently, unbounded) and B_cyc the rest; every B_cyc-orbit is
  eventually periodic with least period a nontrivial C-cycle (a
  cycle not containing 1, entirely > V, entirely inside B), and
  every B_div-orbit tends to infinity: C^k(n) -> infinity.
  (d) ORBIT-MINIMUM BRIDGE: every B-orbit attains a minimum value
  m = min_k C^k(n); this m satisfies m in B, m > V, C^k(m) >= m for
  all k >= 0, and sigma_C(m) = sigma_T(m) = infinity. With
  S_V = {m > V : sigma_T(m) = infinity}: S_V is a subset of B, B is
  nonempty iff S_V is nonempty, and B is the union over m in S_V of
  PredTree(m) = {n in Z_{>=1} : the C-orbit of n passes through m}.
  [map: C, with the T and Syr bridges of part (0) in-statement]
status: proved
tier: 1
depends_on: []
created: 2026-07-23T20:05:00Z
updated: 2026-10-07T16:45:29Z
---

# theory/g2_divergence/b1/L9_bad_set_structure

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L9_bad_set_structure/_proof|_proof]]: Proof of L9 (bad set structure): the C/T orbit bridge by
interleaving, forward closure by tail inspection, the verified
floor by contradiction, the divergent/cyclic decomposition by
determinism, and the orbit-minimum bridge to stopping-time sets
with the S_V equivalence and the predecessor-tree decomposition.

[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/_index|evidence/]]: Machine evidence for L9: exact C/T orbit interleaving (the bridge
in its strongest form), the Syr bridge on odds, orbit-minimum
agreement, forward-closure invariance, trivial-cycle exhibits,
small-scale floor consistency, and the full (a)/(c)/(d) structure
theory exercised on the inhabited 3n-1 cousin.

***

**Significance.** This is the structure theory every divergence claim in the
area stands on: it fixes the object B, shows it is closed along orbits and
bounded below by the verified floor, splits it into its only two possible faces
(divergent orbits and nontrivial cycles), and -- the load-bearing part --
bridges B to the stopping-time world through orbit minima. Part (d) is the ONLY
bridge by which stopping-time theorems (Terras 1976, Everett 1977: {n :
sigma_T(n) = infinity} has natural density 0) touch B at all: they force the
root set S_V to be a density-0 set, but B is the union of the full predecessor
trees over S_V, and no known theorem bounds the density of a union of alien
predecessor trees from above ([[../library/terras_1976_stopping_time_problem/_index|the
stochastic-models shelf's held Terras 1976 card grounds the stopping-time
context -- what part (d) bridges, not a proof dependency]];
[[../library/everett_1977_iteration/_index|the Everett companion is held on its
card, its Theorem 2 claims checked at page 45]]). That gap is real and named --
see the
[[research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|density_zero_via_tree_bounds]]
door for why "B has density zero" is a target, not a known constraint, and what
a closing theorem must supply.

**Conventions.** The maps C, T, Syr are named in-statement; step counts are
never comparable across maps, and every part names the map it speaks about.
The reaching-1 equivalence of part (0) is also filed cross-area as
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] (the sanctioned
crossing for certificate transfer); part (0) here is strictly stronger on
the orbit geometry -- it identifies the exact value-set relationship and
adds the dip bridge (iii), which part (d) consumes. The proof here is
self-contained, so no dependency is recorded.

**Honesty: what is and is not 3n+1-specific.** Parts (a), (c), (d) hold
verbatim for any Collatz-like map (they use only determinism and
positivity of the iteration) -- they claim no 3n+1-specific content, and
the evidence exercises them on the 3n-1 cousin, whose bad-set analog is
genuinely inhabited (the cycle through 5). Part (b) is exactly where the
3n+1-specific input enters, and it enters as literature: V = 2^68 is
Barina's computational verification (D. Barina, "Convergence verification
of the Collatz problem", J. Supercomput. 77 (2021), online 2020), which
reports convergence for all numbers below 2^68 under descent semantics; the
in-statement hypothesis "every n <= 2^68 reaches 1 under C" is literally
stronger than that report, by the endpoint and the step from descent to
reaching 1. This corpus cites that verification and does not re-run it
([[../library/barina_2020_convergence_verification/_index|the cycles
shelf's held Barina 2020 card grounds the floor input at exactly that
cited-not-rerun strength]]); the evidence here checks the floor's LOGIC
(a verified prefix forces orbit values of B-elements above it) and
small-scale consistency, nothing more.
Nothing in this claim asserts B is empty; the decomposition (c) is
exhaustive but silent on which face, if either, is inhabited.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
elementary and self-contained: the bridge by orbit interleaving, closure
by tail inspection, the floor by contradiction with the verified prefix,
the decomposition by determinism, and the orbit-minimum bridge by
finiteness of sub-bound visits. `evidence/main.py` machine-checks every
part on ranges: the bridge value-set identities, contains-1 and dip
agreement between C and T, forward-closure invariance, the trivial-cycle
exhibit, small-scale floor consistency, and -- the non-vacuous leg -- the
full (a)/(c)/(d) structure theory on the 3n-1 cousin where the bad-set
analog is inhabited (cycles through 5 and 17), including orbit minima with
infinite stopping time and the predecessor-tree membership reading.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L9 as the foundation of its bad-set lane: the object B, its floor, and
the orbit-minimum bridge every divergence claim in the area stands on]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full modes. Tier 1
by the retained record
[[theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]:
as of 2026-09-18 the whole statement -- parts (0), (a), (b), (c), (d) with
the in-statement convention -- and the proof survived an independent
fresh-context refutation-charge review (reviewer: fresh-context session, Claude
Fable 5.1; `report.md`), which returned **refutation-failed** after thirteen
attacks: clause-by-clause re-derivation of every part, the map bridge and its
dip agreement computed on fixed-step prefixes not cut at 1 across 307 seeds,
300 random above 2^68 with floor-boundary and small values among them, the (d)
equivalence and predecessor-tree union identity on the inhabited 3n-1 cousin,
the evidence rerun in both modes, and ten planted mutants of `main.py`. A
separately spawned fresh-context grader (Claude Fable 5.1; `grade.md`) graded
the report **PASS** and asserted tier 1 for L9 as of 2026-09-18; this card
records the tier citing that grade and asserts none of its own. The reviewed
text is the current text: the statement, proof and `evidence/main.py` are
unchanged since 2026-09-18 (checked again on 2026-10-03), and the filing
changed on this card only the `tier:` field, this paragraph and the Roadmap
(the evidence index gained the `verify/` row). The review's four findings are
precision items, none load-bearing: the floor clause "every n <= 2^68 reaches 1
under C" is literally stronger than the source statement the Barina card
records (strict endpoint, descent semantics; two elementary steps bridge them),
"min B > V" needs a reading at B empty, and two evidence legs (the minima
conjunct of the (0)(iii) leg; the cousin structure and closure sub-checks) have
no failing input because (a), (c), (d) hold for every deterministic map. None
of these repairs is made at the filing; any later edit is a post-review
clarification dated by its revision here. Part (b), and hence the > V clauses
of (c) and (d), stay conditional on the in-statement literature hypothesis that
every n <= 2^68 reaches 1 under C (Barina 2020), which the review assumed and
did not certify; the audit warrants the implication. Consumed rows: none
(`depends_on: []`; L25 is a cross-filing, not a premise). Filing order: L10
(`depends_on: [L9]`) holds a graded acceptance at the same revision whose tier
1 takes effect only with L9 at tier at least 1 without a stale mark; L9 is
promoted first by this record and L10 second, and both cards record the order.
An earlier fresh-context refutation review, described on this card before the
filing (an off-floor prefix attack on the map bridge; two evidence-precision
findings -- a tautological cut-at-1 minima comparison and an over-broad
cousin-cycle check description -- repaired in the evidence as it stands), left
no retained record and confers nothing; the review of record is the one filed
above. The reviewer of record disclosed that printing the card whole exposed
its Significance, Honesty, How to verify, Area frame, Standing and Roadmap
prose beyond the commissioned statement and Conventions, the Standing paragraph
then carrying that earlier description; the grader judged the exposure "**not
disqualifying**" -- "Every attack and finding traces to allowed material", the
off-floor prefix attack "extends the evidence's own `prefix_dip_bridge` leg and
its seed list", and "The exposed verdict belongs to an unretained review that
the card itself says confers no tier; as encouragement it adds nothing beyond
the card's own `status: proved`" -- while recording that "A stricter reading
would treat any description of prior attacks as excluded unless deliberately
supplied for a second cycle and require a fresh reviewer"; the record's filing
page states the ruling. Post-review clarification of 2026-10-07: the Honesty
paragraph now states the source's strict endpoint and descent semantics beside
the floor hypothesis (the review's first finding); the statement is unchanged.

## Roadmap

The delivered structure theory and the review of record are folded into
Standing. The review's optional precision repairs and one mathematical gap
remain:

- [ ] Optional, named by the grade (conditions 4 and 5): write the strict
  endpoint and descent semantics of the Barina source and the two steps that
  bridge them to the floor clause (F1); give "min B > V" a reading at B empty
  (F2); make the (0)(iii) evidence leg compare the C-prefix minimum with the
  T-prefix minimum (F3) and label the cousin structure and closure legs as
  demonstrations (F4). Any such edit is dated by its revision in Standing,
  the reviewed text being that of 2026-09-18.
- [ ] Prove density(B) = 0 through the predecessor-tree decomposition of (d) --
  [[research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|density_zero_via_tree_bounds]]
  (re-aimed; the residue-class/scaled-cutoff format is closed inside it).

**Next:**

1. Push the door's live re-aim: a within-window tree bound plus an
   excursion-control invariant, with the closing input necessarily
   +1-specific and the counting-function form (uniform x_0, summable
   h) the shape a proof must produce.

## Research

Approaches and exploratory work concerning L9 are collected in
[[research/g2_divergence/b1/bad_set_structure_l9/_index|its research collection]].
