---
name: theory/g2_divergence/b2/L34_ghost_ray_divergence
desc: |
  L34 (ghost-ray divergence): the witness S* -- genuine shortcut T
  plus one abstract ghost ray with sizes d_{i+1} = ceil(3 d_i / 2) --
  is a class-A member with (C0, C1, C2) = (10, 1, 12) whose ghost
  orbits diverge with constant itinerary 1^k. So Ax1-Ax3 and all
  their consequences are consistent with a nonempty divergent set.
  Robustness (d) holds with u-DEPENDENT constants only (uniformity
  refuted; counterexample u = 0^7 1^12). Proved; map: shortcut T on
  the N-part, abstract ghost ray.
tags: []
sources: []
id: L34
statement: |
  Let A be the class of (2,3) parity systems S = (X, T, s, pi) with
  constants (C0, C1, C2) satisfying Ax1 (counting), Ax2 (branch
  geometry), and Ax3 (itinerary equidistribution with N^(1/2) slack),
  as defined on L32. Let d_0 := 4 and d_{i+1} := ceil(3 d_i / 2), and
  define the ghost-ray system S* = (X, T, s, pi): X := Z_{>=1}
  disjoint-union G, where G = {g_0, g_1, g_2, ...} is a set of fresh
  abstract points; on Z_{>=1}, T is the genuine shortcut Collatz map
  T(n) = n/2 (n even), (3n+1)/2 (n odd), s = id, and pi = parity; on
  G, T(g_i) := g_{i+1}, s(g_i) := d_i, and pi(g_i) := 1. Then:
  (a) S* is a member of A with (C0, C1, C2) = (10, 1, 12).
  (b) Every ghost orbit diverges strictly monotonically:
  s(T^m g_0) = d_m with d_{m+1} > d_m and d_m >= 4 (5/4)^m ->
  infinity, and the ghost itinerary is constant: V_k(g_i) = 1^k for
  all i, k. (c) Consequently Ax1-Ax3 -- and every statement derivable
  from them, including L32's density-1 finite stopping time and
  almost-everywhere dip, both of which hold in S* -- are consistent
  with a nonempty divergent set; no argument valid across all of A
  proves "no divergent orbits" for the genuine map, so any
  no-divergence proof must consume input that genuine T has and S*
  lacks. (d) (Robustness; constants u-DEPENDENT.) For every finite
  word u in {0,1}^p with a ones and 3^a > 2^p, the ghost ray with
  sizes e_0 := 4, e_{t+1} := ceil(m_t e_t) (m_t = 3/2 on ones, 1/2 on
  zeros, following u cyclically) is divergent, has at most O_u(log N)
  points of size <= N with constant of order p / log(3^a 2^(-p)) --
  unbounded as 3^a 2^(-p) -> 1+, so no constants uniform in u are
  possible -- and adjoining it to the genuine map yields a member of
  A with u-dependent constants; the instance u = (1, 1, 0) is a
  member with explicit constants (C0, C1, C2) = (60, 1, 60). [map:
  the N-part is the genuine shortcut map T(n) = n/2 (n even),
  (3n+1)/2 (n odd); the ghost part is abstract, not arithmetic]
status: proved
tier: 0
depends_on:
  - L32
  - L33
created: 2026-07-23T20:35:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b2/L34_ghost_ray_divergence

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_proof|_proof]]: Proof of L34 (ghost-ray divergence): monotone divergence of the
ceil(3d/2) ray, class-A membership at (10, 1, 12) -- Ax2 by branch
arithmetic, Ax1 by log-sparsity of the ray with the (5/4)^9 >= e^2
certificate, Ax3 by Lemma M's tight j = 1 form plus the ghost count
-- the no-go via truth-in-every-member, and the repaired
u-dependent robustness clause with the (1,1,0) instance at
(60, 1, 60) and the preserved u = 0^7 1^12 refutation of the
original uniform form.

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/evidence/_index|evidence/]]: Machine evidence for L34: exact-integer certification of the
rational-power inputs ((5/4)^9 >= e^2, (9/8)^17 >= e^2,
3^12 > 2^19), the main ray's growth and Ax1/Ax2/Ax3 budgets for
(10, 1, 12) over sweeps of N, the u = (1, 1, 0) instance's
(60, 1, 60) budgets end-to-end, and the u = 0^7 1^12 negative
control -- exactly 3,689 ray points below 10^4, breaching the
uniform budget and forcing the u-dependent repaired form of
part (d).

***

**Significance.** This is the divergence half of the area's central
no-go. [[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] proves that
Terras-grade and Korec-grade orbit statistics are theorems of the three
soft axioms Ax1-Ax3; this claim exhibits a member of the same class
with an explicitly divergent orbit -- indeed an infinite divergent ray
on which the statistics' exceptional sets sit. The two together close
the route: no consequence of Ax1-Ax3, however cleverly combined, can
prove the genuine map has no divergent orbits, because every such
consequence also holds in S*. The companion witness on
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]] (the 3n-1
system with three disjoint cycles) does the same for the cycle
component of the bad set; jointly, no consequence of Ax1-Ax3 excludes
either component.

**The witness in one paragraph.** S* is the genuine shortcut Collatz
system with one abstract ray adjoined: fresh points g_0, g_1, ... whose
"sizes" grow by the odd-branch rule d_{i+1} = ceil(3 d_i / 2) from
d_0 = 4 and which all carry odd parity. The ray is invisible to the
axioms because it is logarithmically sparse -- only O(log N) ghosts
have size below N, well inside the N^(1/2) slack that Ax1 and Ax3
grant -- and it is divergent by construction, with constant itinerary
1^infinity. The N^(1/2) slacks of class A were chosen exactly generous
enough to admit such sparse modifications; S* is the proof that this
generosity has consequences.

**The repaired robustness clause (d) -- read this before citing.** An earlier
form of part (d) claimed the construction is robust with constants UNIFORM over
the driving word u: that claim was FALSE and is refuted by explicit
counterexample, preserved in [_proof.md](_proof.md) and re-run in
`evidence/main.py`. For u = 0^7 1^12 (ratio
3^12 / 2^19 = 531441/524288 ~ 1.0136), the ghost ray has 3,689 points of
size <= 10^4, far beyond the C0 N^(1/2) = 1000 budget of the (10, 1, 12)
constants from part (a). The corrected statement -- the only form this page
asserts -- makes the constants u-dependent, with the counting constant of order
p / log(3^a 2^(-p)), provably unbounded as the expansion ratio 3^a 2^(-p)
approaches 1 from above. The refuted uniform form and why every repair inside
Ax1-Ax3 fails is the walled door
[[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/uniform_robustness/_index|uniform_robustness]].

**What the ghost survives, and what kills it.** The ghost shape -- divergence
along an abstract ray with eventually periodic itinerary -- is killed by
arithmetic: [[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]]
proves that in Level-M systems (integer systems with 2-adic affine branches,
including genuine T) an eventually periodic refined itinerary forces an
eventually periodic orbit, so no Level-M member has a divergent orbit of
constant itinerary. The pair (this claim, L35) is the point of the
axiomatization: Ax1-Ax3 do not see the 2-adic affine integrality that kills the
shape. Beyond this area's claims, the recorded extension program locates the
boundary more finely: the ghost survives the full Tao-grade axiom extension
verbatim, while the ghost SHAPE dies class-wide at the backward-tree (BX) grade
-- the ladder is recorded as a dormant door
([[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/ghost_under_stronger_axioms/_index|ghost_under_stronger_axioms]])
with plain-text pointers to the carrying claims.

**Constraint-atlas entry.** What any winning no-divergence mechanism
must NOT be: expressible in Ax1-Ax3 (size counting, two-branch drift
geometry, itinerary equidistribution at square-root slack). Positively:
it must consume an input genuine T has and S* lacks -- the known such
input at this grade is 2-adic affine integrality (L35's rigidity),
which is exactly what the ghost ray's fiat sizes refuse to carry.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained modulo the two named inputs: the class definition with
its derived statistics
([[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]], consumed in part
(c)) and Lemma M's tight j = 1 equidistribution form
([[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]],
load-bearing in the N-part of the Ax3 budget). `evidence/main.py`
re-runs every load-bearing computation in exact integer arithmetic:
the two rational-power certificates ((5/4)^9 >= e^2 and
(9/8)^17 >= e^2 against a rational upper bound on e), the ghost-count
budgets for parts (a) and (d) over sweeps of N, per-step Ax2 errors,
the u = (1, 1, 0) instance end-to-end, the u = 0^7 1^12
counterexample as a negative control (exact count 3,689 > 1,000), and
the dip-recurrence and drift bounds behind part (d)'s non-uniformity
argument, exact on the counterexample word.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L34 as the divergence-face witness of its statistics no-go: the
ghost-ray member whose sparse divergent ray the class-A axioms cannot
see]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). Part (d) is
asserted only in the repaired, u-dependent form; the original uniform
form is refuted (walled door, counterexample preserved). The no-go of
part (c) is scoped honestly: it kills proofs from Terras/Korec-grade
statistics, not proofs consuming Tao-grade or backward-tree inputs --
that boundary lives on the dormant door. The claim is recorded by its
author (tier 0). This card describes a fresh-context refutation review
-- the filed statement audited clause-for-clause against the row of
record (the repair declaration confirmed complete; d_0 = 4 an
explicitization, not drift), every load-bearing constant re-derived by
hand ((5/4)^9 and (9/8)^17 against e^2, the ghost-count and block-growth
budgets, the (1, 1, 0) arithmetic to (60, 1, 60)), the depends_on edges
(L32, L33) checked for circularity, the evidence's negative control
confirmed firing on the exact 3,689-point count, and four original
attacks (an independent recount of the counterexample ray by direct
iteration; a boundary probe at the untested near-degenerate word u =
0^31 1^53, ratio ~ 1.00209, which obeyed the repaired u-dependent bound
while independently confirming non-uniformity on a fresh word; the (1,
1, 0) instance pushed to N = 10^8, two decades beyond the evidence
sweep; a load-bearing-condition probe confirming the non-expanding word
(1, 0) stays bounded, so 3^a > 2^p is necessary) -- that failed to
refute the claim. The review's two precision findings are folded in:
part (d)'s general non-uniformity argument, which the filed proof had
compressed to the upper-bound blow-up plus one breach, is now carried in
full (the Theta_u(log N) lower bound via ceiling-drift control, and the
explicit per-budget breach via the dips of zeros-first words, both
machine-checked exactly on the counterexample word), and a slack
constant in the (1, 1, 0) instance is tightened to the derived value (+3
for +4, propagated through the evidence). A follow-up mutation pass
confirmed the harness's teeth (an exact-count mutant fails red) and
surfaced one more finding, also folded: a construction-corrupting mutant
(ceil -> floor in the ray step) could hang the count loop rather than
fail red, so the enumeration loops now fail fast on a non-increasing
block start -- the signature of that corruption class. No record of that
review (revision, scope, verdict, grade) is retained under
`evidence/verify/`, so it confers no tier.

## Roadmap

Nothing mathematical is open on this claim itself: the repaired no-go, the
described scrutiny, and both run-to-answer doors
([[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/uniform_robustness/_index|uniform_robustness]]
walled by exact counterexample;
[[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/ghost_under_stronger_axioms/_index|ghost_under_stronger_axioms]]
dormant, resolved off-page in both directions) are folded into the standing
prose. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.

## Research

Approaches and exploratory work concerning L34 are collected in
[[research/g2_divergence/b2/ghost_ray_divergence_l34/_index|its research collection]].
