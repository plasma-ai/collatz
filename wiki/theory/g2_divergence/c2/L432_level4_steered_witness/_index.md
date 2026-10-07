---
name: theory/g2_divergence/c2/L432_level4_steered_witness
desc: |
  L432 (level-4 steered witness): steering rigidity at level 4 (27
  available classes mod 81, 3 lifts each forming one class mod 27,
  partitioning Z/81, all realized by integer predecessors); the
  steered-witness lemma -- schedule + positive left Perron
  certificate (v, lam), lam < 1, root size >= C0/(1 - lam)^2 give
  an R1 element model with counting exponent <= 1 + log2(lam); and
  the searched witness sigma_4 at eps = -1, lam = 44769/50000,
  root size 5161302. Proved; map: T_eps (3n+-1) shortcut.
tags: []
sources: []
id: L432
statement: |
  Work at level k = 4 (classes Z/81) in the level systems of the
  congruence-counting class (L15) over the shortcut maps
  T_eps(n) = n/2 (n even), (3n + eps)/2 (n odd). (a) [steering
  rigidity] Exactly 27 classes per sign are available (a == 2 eps
  mod 3); each available a has exactly 3 admissible odd-edge lifts
  {b : 3b == 2a - eps (mod 81)}, spaced 27 apart and forming one
  residue class mod 27; the 27 lift triples partition Z/81; and
  integer odd-edge predecessors realize exactly the predicted
  lifts (the lift is a function of the element mod 243, and the
  three residues mod 243 over a class realize all 3 lifts). Hence
  level-4 element models (Definition R1, L88) steer only the
  mod-81 refinement of a determined mod-27 value, per available
  element -- never pruning, never mod-27 steering.
  (b) [steered-witness lemma] Let eps = -1, let sigma be any
  steering schedule
  assigning to each available class a one of its lifts, and
  suppose a strictly positive rational vector v on Z/81 satisfies
  entrywise the predecessor-sum (left) Perron law
  T_sigma v <= lam v with lam < 1, where (T_sigma v)[a] =
  (1/2) v[41 a mod 81] + (3/2) sum of v[a'] over available a' with
  sigma(a') = a. Set C0 = sum(v) / v[1]. Then for every root size
  c >= C0 / (1 - lam)^2 the sigma-unfolding M seeded at root
  class 1 and root size c -- every node of class a and size s has
  an even child (class 2a, size 2s) and, when a is available, an
  odd child (class sigma(a), size (2s + 1)/3) -- is a level-4
  element model of axioms (i)-(vii) with N(y) <= y for all real
  y >= 1 and counting exponent at most 1 + log2(lam) (N(y) <=
  C(theta') y^theta' for every theta' > 1 + log2(lam) with
  effective C(theta'); the count bound carries a log factor at
  1 + log2(lam) itself, and no clean power form there is claimed).
  Moreover the steered automaton has no pure-odd divergence:
  lam < 3/2 forces the available-to-available odd-edge graph of
  sigma to be acyclic. (c) [the searched level-4 witness] For
  eps = -1 there is an explicit stationary schedule sigma_4 (the
  27 assignments pinned in evidence/assets/) with exact
  certificate lam = 44769/50000 = 0.89538 < 1 over a pinned
  strictly positive integer vector v, root class 1, root size
  c = 5161302 = ceil(C0 / (1 - lam)^2); by (b) its unfolding
  M*_4(-1) is an R1-exact level-4 element model of (i)-(vii) with
  counting exponent at most 1 + log2(44769/50000), and its
  odd-edge graph is acyclic with pure-odd runs of at most 4 odd
  steps (the longest run is exactly 4).
  Search scope is part of the claim: sigma_4 is the best schedule
  found by a stated finite search (neither the 3^27 schedule space
  nor its live 3^18 core was swept); the schedule-optimal
  certificate value at k = 4 is UNKNOWN and no optimality is
  claimed -- a witness certifies its own lam. (d) [mirror datum,
  corroboration only] The pinned eps = +1 witness is the exact
  negation mirror of sigma_4 (sigma_+1(a) = -sigma_-1(-a) mod 81,
  v_+1(a) = v_-1(-a)) and certifies the same lam entrywise for the
  +1 steered automaton; no +1-native modelhood is claimed -- +1
  consequences ride the negation transport (L16).
  [map: T_eps (3n+-1) shortcut; witness native at eps = -1]
status: proved
tier: 0
depends_on: [L15, L16, L88]
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T20:10:13Z
---

# theory/g2_divergence/c2/L432_level4_steered_witness

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L432_level4_steered_witness/_proof|_proof]]: Proof of L432: level-4 steering rigidity by congruence
arithmetic (availability, lift triples, partition, integer
realization mod 243), the steered-witness lemma via the
pushforward/weight argument (certificate to counting cap to
R1 modelhood), the searched witness sigma_4 instantiated at
lam = 44769/50000 with root size 5161302, and the negation
mirror of the two pinned certificates.

[[theory/g2_divergence/c2/L432_level4_steered_witness/evidence/_index|evidence/]]: Machine evidence for L432: fresh re-verification of the two
pinned steered witnesses -- rigidity scans with the mod-243
integer-realization check, the entrywise left Perron law at
lam = 44769/50000, cap and anchor arithmetic, odd-graph
acyclicity (longest pure-odd run 4), the exact mirror relations
-- plus a depth-12 modelhood prefix of the eps = -1 unfolding.
~0.05 s quick, ~0.1 s full.

***

**Significance.** This claim is the construction half of the level-4
barrier endgame: it builds the object that the bracket claim
([[theory/g2_divergence/c2/L164_level4_barrier_bracket/_index|L164]], which
consumes this claim as its ceiling's modelhood input) prices. Three
layers stack: the rigidity facts (a) pin down exactly how much
freedom a level-4 element model has -- lift steering mod 81 over a
determined mod-27 value, never pruning; the steered-witness lemma (b)
converts any schedule with a positive Perron certificate into an
R1-exact element model whose counting exponent the certificate caps;
and the searched witness (c) instantiates the lemma at
lam = 44769/50000, the best certificate value a stated finite search
found. The lemma is the reusable part: any future schedule found by
any search drops into (b) unchanged and yields a sharper model.

**Fidelity and provenance.** This claim carries the content
historically filed under the bare slug `level4_steered_witness`
(lemma ids c2k4_2 and the rigidity lemma once named by the
[[theory/g2_divergence/c2/L164_level4_barrier_bracket/_index|L164]]
stem). The rebuild reorganizes that material along its load-bearing
seam: the construction, rigidity, and modelhood live here; the
bracket endpoints and the barrier consequence live in
[[theory/g2_divergence/c2/L164_level4_barrier_bracket/_index|L164]] (whose
ceiling quotes (b)-(c) as a named dependency). Two presentational
repairs are explicit rather than silent. First, the operator
convention is pinned: the certificate law is stated in
predecessor-sum (left Perron) form -- the pinned vectors certify
under exactly this form, with the even term reading the doubling
PREDECESSOR v[41a] -- where the source stated the operator
abstractly as (1/2) E + (3/2) O_sigma. Second, the old statement's
barrier clause (no level-4 derivation certifies density et al.) is
not restated here: it is L164's clause (d), derived there from this
claim plus the Remark R2 binding; keeping it in both places would
double-count one theorem.

**The certificate is the claim.** The witness JSONs pinned in
[evidence/assets/](evidence/) -- schedule, vector, clean and raw
Perron values, root data -- are the load-bearing objects; sigma_4 is
data, not prose, and this page deliberately does not restate the 27
assignments. `evidence/main.py` re-verifies everything fresh: the
rigidity scans including the mod-243 integer-realization check, the
entrywise left Perron law at lam = 44769/50000, the cap arithmetic
c = ceil(C0/(1 - lam)^2) = 5161302 with size floor c/C0 > 91, the
anchor (2 is a primitive root mod 81), odd-graph acyclicity with
longest chain 4, the exact mirror relations between the signs, and a
depth-12 prefix of the actual unfolding checked node-by-node against
Definition R1's laws and the pushforward identity behind the lemma.

**Honest scope.** The witness is search-best, not schedule-optimal: unlike
levels 2 and 3, where every schedule was swept, the level-4 schedule space
(3^27, live core 3^18) is not exhaustible, so (c) asserts only what its
certificate certifies. The search protocol's convergence record -- four
independent runs (two protocols, two signs) polishing to the identical raw
Perron value with the winner stable under all single- and pair-coordinate moves
-- is recorded as color for the search's local exhaustion, never consumed by the
proof. The route to a BETTER witness is the bracket's ceiling door
([[research/g2_divergence/c2/level4_barrier_bracket_l164/doors/tighten_the_ceiling/_index|tighten_the_ceiling]]
on L164 -- filed there because the bracket endpoint is what moves); this claim's
own door records the one construction route deliberately not taken,
[[research/g2_divergence/c2/level4_steered_witness_l432/doors/plus_native_modelhood/_index|native +1 modelhood]],
and why the size laws obstruct it.

**Dependency roles.**
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15 supplies
the level systems and class axioms (i)-(vii) the witness models]];
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88
supplies Definition R1, the element-model sense in which the
unfolding's modelhood is proved]];
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16
supplies the negation transport that carries every +1 consequence of
the eps = -1-native witness]].

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L432 as the construction half of its level-4 barrier endgame: the
steered witness whose Perron certificate the bracket claim L164
prices as its ceiling]].

**Standing.** Proved at the stated search-best scope by the argument
in [_proof.md](_proof.md): rigidity by congruence arithmetic (section
1), the lemma by the pushforward/weight argument with the cap and
size-floor computations (sections 2-3), the witness by machine
re-verification of every hypothesis (section 4), and the mirror by
the negation conjugation (section 5). All load-bearing computations
are re-verified end to end by `evidence/main.py`.

The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review -- the minted-id leg checked first
(the on-page minting declaration names the bare-slug record
honestly, both declared presentational repairs verified genuine,
the old barrier clause verifiably absent and routed to L164 with no
double-count), every load-bearing number matched to the statement
of record with the two pinned witness JSONs byte-identical to the
old committed certificates both signs, the whole proof re-derived
hostilely (availability, lift spacing, partition, integer
realization, the pushforward identity, all four steps of the
steered-witness lemma, the R1 clauses including the primitive-root
anchor, acyclicity via the Collatz-Wielandt direction valid on
reducible nonnegative matrices, the mirror conjugation, and the +1
obstruction fencing modelhood to eps = -1; deps [L15, L16, L88]
real and acyclic), both evidence modes green with five red-fast
mutation probes, and an original from-scratch verifier sharing zero
code with the evidence plus three probes (the integer-power
decimal-bound certificate shown exactly tight -- the one-bit-weaker
version fails; 0 of 54 admissible single-coordinate schedule swaps
still certify lam with the pinned v, excluding any vacuous-check
scenario; depth-14 unfolding beyond the evidence's 12) -- that
failed to refute the claim. The review's one label-precision
finding is applied (the prefix check's label states its
non-tautological content), and its from-scratch verifier is
retained verbatim under
[[theory/g2_divergence/c2/L432_level4_steered_witness/evidence/verify/_index|evidence/verify/]]
as a reviewer leg; no report, grade or other record of the review
(revision, scope, verdict) is retained there, so it confers no
tier.

## Roadmap

- [ ]
  [[research/g2_divergence/c2/level4_steered_witness_l432/doors/non_synthetic_witness/_index|non_synthetic_witness]]
  -- a positive-density lower bound for the true -1 tree over the {5,7} cycle in
  place of any searched schedule.
- [ ]
  [[research/g2_divergence/c2/level4_steered_witness_l432/doors/plus_native_modelhood/_index|plus_native_modelhood]]
  -- dormant: the +1 size law breaks the size-floor induction, and the L16
  transport already carries every stated consequence.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision, paths
  and verdict, graded by a separate grader. The review described in Standing
  left only its from-scratch verifier there.

**Next:**
1. Attack the non_synthetic_witness route -- a true-system density
   bound would feed the missing-ingredient analysis (L151) a data
   point no synthetic witness can supply.
2. Hunt better schedules through L164's
   [[research/g2_divergence/c2/level4_barrier_bracket_l164/doors/tighten_the_ceiling/_index|tighten_the_ceiling]]
   door (filed there because the bracket endpoint is what moves).
3. Reopen plus_native_modelhood only with a deficit-tracking
   argument (certifying over the shifted variable 2s - 1 or pricing
   the deficit into the Perron vector) -- untried at any level.

## Research

Approaches and exploratory work concerning L432 are collected in
[[research/g2_divergence/c2/level4_steered_witness_l432/_index|its research collection]].
