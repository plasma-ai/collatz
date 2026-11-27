---
name: theory/g2_divergence/b2/L49_two_track_witness
desc: |
  L49 (two-track witness): explicit class-A members built by
  conjugating two copies of the genuine shortcut map onto a
  partition of Z+ -- S_W at (1, 4, 2) with bad-set lower density
  >= 1/5 and uniform O(1) itinerary discrepancy, the Ax-P variant
  S_W' at (1, 6, 8), and the family S_W(m) at (1, 11m, 2) with
  lower density >= 1 - 1/(2m). Meta-corollary: Ax1-Ax3 (+Ax-P)
  prove NO nontrivial density bound on the bad set. Proved; map:
  model members of class A (shortcut-form; kind-3 bad sets).
tags: []
sources:
  - https://doi.org/10.4064/aa-30-3-241-252
id: L49
statement: |
  Let A be the class of (2,3) parity systems S = (X, T, s, pi) with
  constants (C0, C1, C2) satisfying Ax1 (counting), Ax2 (branch
  geometry), and Ax3 (itinerary equidistribution with N^(1/2) slack),
  as defined on L32, and let T0 be the genuine shortcut map on Z_{>=1}
  (T0(n) = n/2 for n even, (3n+1)/2 for n odd). For a member S with
  s = id write B(S) := {x in X : the T-orbit of x never contains 1}
  (the model-internal bad set). Then there is an explicit member
  S_W = (Z_{>=1}, T, id, pi) of A with (C0, C1, C2) = (1, 4, 2) such
  that, unconditionally: (a) (positive density)
  #(B(S_W) cap [1, N]) >= floor(N/5) for every N >= 1, so B(S_W) has
  lower natural density >= 1/5 and lower logarithmic density >= 1/5.
  (b) (all derived statistics hold) S_W is a member of A, so every
  consequence of Ax1-Ax3 holds in it -- in particular L32's Terras-type
  density-1 finite stopping time with the exp(-k/200) tail and
  Korec-type a.e. dip below s^0.97; the set {sigma = infinity} has
  natural density 0 in S_W. (c) (O(1) discrepancy) S_W satisfies Ax3
  in the strong uniform form |count(w, N) - N 2^(-k)| <= 2 for ALL
  N >= 1, ALL k >= 1, and ALL w in {0,1}^k -- no N^(1/2) slack and no
  depth restriction. (d) (parity-preserving variant) There is a second
  member S_W' with properties (a)-(c) at constants (1, 6, 8) that
  additionally satisfies Ax-P: pi(x) = s(x) mod 2 for all x. So adding
  Ax-P does not restore density control on B. (e) (density arbitrarily
  close to 1) For every integer m >= 3 there is a member S_W(m)
  satisfying Ax-P and uniform O(1) discrepancy (C2 = 2, independent of
  m; constants (1, 11m, 2)) with lower natural density of B(S_W(m))
  >= 1 - 1/(2m), in particular >= 1 - 1/m. Meta-corollary: for a
  member S of A define B_S := {x : the T-orbit of x is disjoint from
  s^{-1}(1)}. No statement derivable from Ax1-Ax3 alone, nor from
  Ax1-Ax3 + Ax-P, proves that B_S is null in natural or logarithmic
  density for every member, nor even that its lower density is
  uniformly bounded below 1: for every epsilon > 0 the member S_W(m)
  with 2m > 1/epsilon has lower density of B >= 1 - epsilon.
  (Quantifier order: for each epsilon some member beats 1 - epsilon;
  no single member with density-1 bad set is claimed. Scope: says
  nothing about inputs outside Ax1-Ax3/Ax-P and nothing about the
  genuine bad set.) [map: T0 is the genuine shortcut map
  T0(n) = n/2 (n even), (3n+1)/2 (n odd); S_W, S_W', S_W(m) are
  model members of class A assembled from two conjugated copies of
  T0; every bad set named here is model-internal (kind 3) -- the only
  statements about the genuine map are meta-statements about proofs]
status: proved
tier: 0
lean: Collatz.L49.claim
depends_on:
  - L32
created: 2026-07-23T20:50:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g2_divergence/b2/L49_two_track_witness

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L49_two_track_witness/_proof|_proof]]: Proof of L49 (two-track witness): the Terras parity-word bijection
re-proved from scratch, the two-track construction with the order
isomorphism g(n) = (5n - r)/4, positive density via F-track
invariance (floor(N/5), no Collatz input), class-A membership at
(1, 4, 2) with the uniform C2 = 2 word count, the parity-preserving
matching h for the Ax-P variant at (1, 6, 8), the S_W(m) family at
(1, 11m, 2) with bad-set density 1 - 1/(2m), and the meta-corollary
via truth-in-every-member.

[[theory/g2_divergence/b2/L49_two_track_witness/evidence/_index|evidence/]]: Machine evidence for L49: exact-integer certification of the
relabeling maps g, h, phi_G, phi_F with displacement bounds, track
invariance and both cycles for all three witnesses, the
itinerary-equals-parity-word identity, the Terras bijection,
exhaustive Ax3 word counts (uniform C2 = 2 for S_W and S_W(m),
8 for S_W-prime), Ax2 in integer form, Ax-P, the bad-set counts,
and an exact-rational certificate for the logarithmic density.

***

**Significance.** This is the density half of the area's central no-go,
and the strongest of the witness suite.
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] proves that
Terras-grade and Korec-grade orbit statistics are theorems of the soft
axioms Ax1-Ax3;
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] shows those
axioms tolerate a nonempty (measure-zero) divergent set. This claim
closes the remaining hope: the axioms tolerate a bad set of positive
lower density -- indeed of lower density arbitrarily close to 1 -- while
every derived statistic continues to hold verbatim. The meta-corollary
is the punchline of the axiomatization program: the
Terras/Everett/Korec counting inputs, as axiomatized, CANNOT prove
d(B) = 0, or any nontrivial density bound at all. Any winning density
argument must consume input beyond this grade.

**The witness in one paragraph.** Split Z+ into the multiples of 5
(density 1/5) and the rest (density 4/5), and run a separate copy of
the genuine shortcut dynamics on each part: the F-track is T0 scaled by
5 on F = 5Z+; the G-track is T0 conjugated onto G by the order
isomorphism g(n) = the n-th non-multiple of 5. Both tracks are
forward-invariant, itineraries on each track are exactly the genuine
Terras parity words of the index, and 1 lives on the G-track -- so the
entire F-track never reaches 1 and sits inside the bad set, giving
lower density 1/5 outright. Because g moves each n by at most 1 from
5n/4, all three axioms hold with small constants, and because the
Terras cylinder structure is transported exactly (one residue class
mod 2^k per parity word, per track), the itinerary discrepancy is
uniformly O(1) -- far tighter than the N^(1/2) slack Ax3 grants. The
family S_W(m) is the same idea with the tracks re-weighted to densities
1/(2m) and 1 - 1/(2m).

**Statement notes (fidelity).** Part (e) delivers lower density
>= 1 - 1/(2m); the weaker reading ">= 1 - 1/m for every m >= 3" that
older summaries sometimes quote is implied. The m >= 3 fence itself is
conservative, kept to match the row of record: the S_W(m) construction
goes through verbatim for every m >= 1 (the review described under
Standing, which left no report, instantiated S_W(1) and S_W(2) in
its retained harness and ran the full battery -- structure,
Ax-P, Ax2, partition, C2 = 2, density floor -- clean), and the
meta-corollary needs only large m. Part (a) asserts LOWER
density bounds only: the natural density of B(S_W) need not exist, and
how much of the bad set is absorbed by the planted attractor versus the
relabeled genuine bad set is deliberately not determined -- B(S_W) is
exactly F union g(B0) with B0 the genuine bad set of T0, and this page
makes no claim about g(B0). The meta-corollary's quantifier order is
load-bearing: for each epsilon a member beats 1 - epsilon; no member
with a density-1 bad set is claimed (in fact each S_W(m) has a
positive-density good set around its copy of 1).

**Constraint-atlas entry.** What any winning density mechanism must NOT
be: derivable from size counting, two-branch drift geometry, and
itinerary equidistribution, even at uniform O(1) discrepancy and even
with the itinerary letter pinned to arithmetic parity (Ax-P). The
witness exploits relabeling-freedom -- nothing in Ax1-Ax3 ties T's
action to the additive/2-adic structure of the size labels, so genuine
dynamics can be conjugated into a residue class. This is a distinct
loophole from the pi-freedom that powers L34's ghost (variant (d) here
shows closing pi-freedom alone, via Ax-P, does not help). What kills
the two-track mechanism is the same separating input that kills the
ghost shape: 2-adic affine integrality. In a Level-M system
([[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]) the
branches act affinely on the actual integers, so tracks like 5Z+ are
not invariant ((3x + b)/2 leaves 5Z+) and no in-class relabeling
exists. But note the asymmetry, stated precisely: for
periodic-itinerary divergence, Level M provably EXCLUDES the shape
([[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]], a
theorem); for positive-density bad sets, Level M merely blocks THIS
construction -- no exclusion theorem is known, and none can be
sign-blind, because the 3n-1 system is a Level-M member whose bad set
is conjectured (not proven) to have positive density. Whether some
Level-M system has a provably positive-density bad set is open in both
directions; that question is recorded as the open door
q5_level_m_density_bad_set on
[[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]], the
claim that owns the Level-M/class-A boundary.

**What survives beyond this grade.** The recorded extension program
found that the two-track witnesses are robust far past Ax1-Ax3: the
family S_W(m) carries the Tao-grade axiom extension at theorem grade
uniformly in m, and S_W admits the full backward-tree package jointly
with its density->=-1/5 bad set -- so Tao-type log-density and
Krasikov-Lagarias-grade backward counting inputs, as axiomatized there,
still cannot force a density bound. Those results are carried by claims
outside this folder (the Tao-grade axiom cluster capped by
[[theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437]], and the bx/
and kl/ extension suites of this area); this page's own no-go is scoped
to Ax1-Ax3 (+ Ax-P) only.

**Doors.** One genuinely distinct open attack is recorded against the
uniform-O(1) boundary this witness populates: this claim settles the
positive-density component of the O(1)-discrepancy question, and the divergent
component narrows to exactly one open case -- does the uniform-O(1) class admit
an APERIODIC-itinerary divergent member? -- recorded as the open door
[[research/g2_divergence/b2/two_track_witness_l49/doors/q2_aperiodic_o1_divergence/_index|q2_aperiodic_o1_divergence]].

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained modulo one named input: the class definition with its
derived statistics
([[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]], consumed in
part (b)). The Terras parity-word bijection (one residue class mod 2^k
per length-k parity word) is re-proved from scratch in _proof.md by a
five-line induction, so it is an internal input here.
`evidence/main.py` re-runs every load-bearing computation in exact
integer arithmetic: the g, h, phi_G, phi_F displacement bounds, track
invariance and both cycles, the itinerary-equals-parity-word identity,
the parity-word bijection, exhaustive Ax3 word counts for all three
systems, the Ax2 budgets in integer form, the floor(N/5) density
count, an exact-rational harmonic-sum certificate for the logarithmic
density, Ax-P on S_W' and S_W(3), and the m = 3 instance end-to-end.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L49 as the density half of its statistics no-go: the two-track witness
holding O(1) discrepancy beside a bad set of lower density near 1]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The argument
uses no unproved input: the Collatz conjecture is not consumed anywhere
(membership of F in B needs only forward invariance of F, not knowledge
of where G-orbits go). The no-go is scoped honestly: it kills proofs
from Terras/Korec-grade statistics (+ Ax-P), not proofs consuming
Tao-grade or backward-tree inputs (carried by the extension suites),
and per the map convention it constrains nothing about the genuine
(kind-2) bad set. The declaration named in the `lean:` field,
`Collatz.L49.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); its proof uses the Lean proof of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] for part
(b). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and the tier stays as
recorded. Author-recorded (tier 0): no report, grade or
verification record of an independent review of this claim is
retained in this repository, so no tier is warranted; the consumed
class definition L32 reads tier 1 on the refutation review filed under
its `evidence/verify/`. Described scrutiny, none of it with a retained
record (revision, scope, verdict, grade): an independent fresh-context
refutation review confirmed statement fidelity to the row of record
including the post-correction items
(the meta-corollary retyped via B_S with the degenerate-empty-fiber
reading handled, part (e) at the tightened constant 1 - 1/(2m), whose
declared strengthening was re-proved real: the S_W(m) construction
delivers d(U_F) = (4m - 2)/4m exactly), re-derived every construction
hostilely (Lemma T's induction, the displacement table g = (5n - r)/4,
all four S_W Ax2 chains, all 16 h-offsets, the S_W(m) chains with
lambda(4m - 2) = 4m, the exact-initial-intervals Ax3 cancellation
floor(N/5) + M(N) = N, the S_W' sandwich, and the meta-corollary's
quantifier order), ran both evidence modes green with all four
construction-corruption mutants convicting fast, and mounted an
original attack (an exhaustive all-N extremal sweep over every
N <= 30000 at k <= 13 for S_W, S_W', and S_W(m) with m in {3, 4, 13}
-- suprema 4095/2048, 16379/8192, 16381/8192, all just under the
proof's strict-two-deltas ceiling, so the bound is sharp and holds; an
analytic residue-formula recount with zero orbit simulation matching
direct simulation at all k <= 10; small-N boundaries; the integer Ax2
form to 10^6) that failed to refute the claim. That review left only
its harness, retained (with one declared docstring edit) under
[[theory/g2_divergence/b2/L49_two_track_witness/evidence/verify/_index|evidence/verify/]]
as a reviewer leg without a report or grade; it confers no tier. The
review's two precision findings are folded at source: the
conservative m >= 3 fence is declared above, and the evidence's
rational lower bound for e is certified by the truncated
factorial series rather than hand-pinned.

## Roadmap

The delivered construction, the meta-corollary, the described
scrutiny, and the extension-suite robustness (Tao grade, BX grade --
claims outside this folder) are folded into the standing prose. The
record still owed, then the door:

- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the
  subject revision and paths, an independent fresh-context reviewer's
  report with its restatement, attacks and verdict, and a grade by a
  grader distinct from author and reviewer; the review this card
  recounts as history left only its harness there, a leg, not a
  report.
- [ ] Does the uniform-O(1) discrepancy subclass admit an aperiodic-itinerary
  divergent member? --
  [[research/g2_divergence/b2/two_track_witness_l49/doors/q2_aperiodic_o1_divergence/_index|q2_aperiodic_o1_divergence]].

**Next:**

1. Attack Q2, the lone surviving component of the O(1)-discrepancy
   boundary: the periodic case is excluded and the ghost costs
   Theta(log N), so either an aperiodic divergent construction
   spreading its excess across words, or an impossibility argument,
   closes the boundary.

## Research

Approaches and exploratory work concerning L49 are collected in
[[research/g2_divergence/b2/two_track_witness_l49/_index|its research collection]].
