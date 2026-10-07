---
name: theory/g2_divergence/c1/L56_anchored_ray_family
desc: |
  L56 (anchored ray family): the depth-graded family of odd
  ancestors of 1 -- backward depth well-defined and complete,
  depth-1 closed forms (A_1 = {(4^j - 1)/3 : j >= 2}, exact counts),
  exact leaf recursion at every depth, per-depth polylog word bound
  with all d-dependence explicit; PROVED: positive density forces
  depth >= c log x / log log x. The missing ingredient --
  depth-uniform, value-pinned anchor control -- is stated exactly,
  not crossed. Proved; map: C, 3n-1 mirror in-statement.
tags: []
sources: []
id: L56
statement: |
  Let C be the charter map on Z+ (C(n) = n/2 for even n, 3n + 1 for
  odd n) and Anc(1) = {n : C^k(n) = 1 for some k >= 0}. For odd
  m in Anc(1), the DEPTH d(m) is the number of odd values in the
  C-orbit of m up to and excluding its first entry into
  {2^k : k >= 1} (m itself counts). A_d = {m odd in Anc(1), m != 1 :
  d(m) = d}; F_d = {m in A_d : 3 | m} (the depth-d leaves);
  u_j = (4^j - 1)/3 for j >= 1. Then:
  (a) GRADING WELL-DEFINED AND COMPLETE: every odd m in Anc(1)\{1}
  has a unique finite depth d(m) >= 1, with d(m) = 1 iff 3m + 1 is a
  power of 2 and d(m) = 1 + d(oddpart(3m + 1)) otherwise; the odd
  nodes on the unique backward path from the powers of 2 to m have
  depths 1, ..., d(m) in order; every non-terminal one is a unit
  (3 does not divide it); each consecutive (parent u, child v) pair
  satisfies v = (2^e u - 1)/3 with e >= 1 and e even iff u == 1
  (mod 3); the breadth-first enumeration by that relation generates
  each A_d soundly and completely; and {odd m in Anc(1)} = {1}
  disjoint-union (UNION over d >= 1 of A_d).
  (b) DEPTH 1, CLOSED FORM: A_1 = {u_j : j >= 2}, u_j == j (mod 3),
  F_1 = {u_{3t} : t >= 1} = {21, 1365, 87381, ...}; and exactly,
  with L = floor(log_2(3x + 1)): #(A_1 intersect [1, x]) =
  max(0, floor(L/2) - 1) and #(F_1 intersect [1, x]) = floor(L/6).
  (c) EXACT LEAF RECURSION at every depth: the odd children of a
  unit u in A_d are the rotation orbit v_{t+1} = 4 v_t + 1 (t >= 0,
  v_0 = (2^{p(u)} u - 1)/3, p(u) = 2 if u == 1 (mod 3) else 1), all
  in A_{d+1}; in every 3 consecutive children exactly one is a leaf,
  at offset t_0(u) in {0, 1, 2} determined by v_0 mod 3; and with
  e_0(u) = 2 t_0(u) + p(u), for every d >= 1 and x >= 1:
  #(F_{d+1} intersect [1, x]) = SUM over {u in A_d : 3 does not
  divide u, 2^{e_0(u)} u <= 3x + 1} of
  (floor(floor(log_2 q_u)/6) + 1), q_u = floor((3x+1)/(2^{e_0(u)}u))
  -- an exact finite-sum identity. The summand set A_d depends on d;
  NOTHING here is uniform in d.
  (d) PER-DEPTH POLYLOG WORD BOUND, all d-dependence explicit:
  (i) every odd u has at most floor(log_2(3x + 1))/2 + 1 odd
  children <= x, uniformly in u; (ii) for every d >= 1 and x >= 3,
  #(A_d intersect [1, x]) <=
  (floor((d + floor(log_2 x))/2) + 4)^d. For every FIXED d the
  truncation UNION over d' <= d of A_{d'} (and its ray closure) has
  counting function polylog in x, hence natural density 0.
  (e) RESIDUAL OBSTRUCTION -- the exact statement of the gap (the
  characterization sentence is frame-grade interpretation): if a
  subfamily drawn from depths <= D(x) has lower density delta > 0,
  then D(x) >= c log x / log log x eventually, for an absolute
  c > 0 -- PROVED forcing. Any positive-density anchored family --
  a fortiori an exact cover -- must draw anchors from depths growing
  essentially like log x, so it needs anchor-membership control
  UNIFORM IN DEPTH at that growth rate: a depth-uniform,
  VALUE-PINNED (+1-specific, anchored at the orbit of 1, not at its
  residue class) control of unit-anchor membership. This clause
  states the gap; it proves nothing beyond the forcing and claims
  nothing about how to cross it.
  (f) SIGN MIRROR: under the 3n - 1 cousin Cm the construction
  mirrors verbatim with swapped parities: trunk odd preimages exist
  at 2^k for k ODD, value (2^k + 1)/3; mirror depth-1 anchors
  (2^{2j+1} + 1)/3, j >= 1, all reaching 1 under Cm; child relation
  v = (2^e u + 1)/3 with e even iff u == 2 (mod 3); rotation
  4x - 1; the same one-in-three leaf law. Membership facts do NOT
  transport between the maps: 5 = u_2 is a depth-1 C-anchor but is
  Cm-periodic (5 -> 14 -> 7 -> 20 -> 10 -> 5). [map: C; 3n-1 mirror
  in-statement]
status: proved
tier: 0
depends_on: [L13, L14, L55]
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T22:39:57Z
---

# theory/g2_divergence/c1/L56_anchored_ray_family

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L56_anchored_ray_family/_proof|_proof]]: Proof of L56 (anchored ray family): (a) by the odd-value chain of
the forward orbit reversed into the backward path, (b) by binomial
congruence and exact floor-log counting, (c) by the rotation law
and the mod-3 increment of children, (d) by the climb-and-exponent
word encoding, (e) by taking logarithms in (d)'s bound, (f) by the
mirror computations with swapped parities.

[[theory/g2_divergence/c1/L56_anchored_ray_family/evidence/_index|evidence/]]: Machine evidence for L56: chain and parity-law validation with the
depth recursion over the full range, exact BFS-vs-forward depth
agreement at depths 1-4, both depth-1 closed forms, the rotation
and one-in-three leaf law, the exact leaf-recursion identity for
F_2 and F_3 at multiple x, the per-depth word bound, and the 3n-1
mirror legs with the non-transport witness 5. Exact integer
arithmetic throughout.

***

**Significance.** The unit side of the decomposition of
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]], graded by
backward depth and priced exactly per depth. Clauses (b) and (c) together give
an explicit, congruence-structured family -- trunk anchors and rotation-orbit
windows -- every member provably reached from 1 by an explicit orbit word, whose
recursion is EXACT at every step: identities, never inequalities. What it is not
(yet): positive-density. Clauses (d) and (e) state exactly why and what would be
needed: each fixed depth is polylog, so positive density forces depths growing
like log x / log log x, and crossing that gap needs anchor-membership control
uniform in depth. The classical tree-growth literature counts the same tree with
inequalities that are uniform in depth but lossy per level; this page counts
exactly per depth but has no uniformity in d. The remaining problem of the
exact-cover program IS the exchange of those two quantifiers, isolated as clause
(e)'s gap -- see the
[[research/g2_divergence/c1/anchored_ray_family_l56/doors/depth_uniform_anchor_control/_index|depth_uniform_anchor_control]]
door for what is on record about that missing ingredient.

**Conventions.** C is the charter map, named in-statement. The backward
path, tree uniqueness, and the odd-children parameterization with its
rotation sigma(x) = 4x + 1 and one-in-three leaf law are those of the
backward-tree cluster (the ancestry graph structure
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]] and the
odd-children rotation
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]]); the
decomposition frame is
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]]. Every
statement carrying the depth parameter d names its d-dependence
EXPLICITLY: nothing on this page asserts uniformity in d, and clause (e)
is precisely about the impossibility of getting it for free.

**Honesty.** Clause (e)'s forcing computation is proved; its characterization
sentence -- the missing ingredient is depth-uniform, value-pinned anchor control
-- is frame-grade interpretation riding on (d) and on obstruction results proved
elsewhere, and is marked as such in-statement. It states the gap exactly; it is
not a result crossing it, and nothing on this page claims a route across. The
word bound (d)(ii) is deliberately crude (base
floor((d + floor(log_2 x))/2) + 4): its role is the explicit d-dependence, not
sharpness -- the
[[research/g2_divergence/c1/anchored_ray_family_l56/doors/sharp_per_depth_asymptotics/_index|sharp_per_depth_asymptotics]]
door holds the refinement program. No density statement is made anywhere:
density-1 of Anc(1) is open.

**Sign discipline.** The counting skeleton -- grading, closed forms,
recursion, bounds -- is sign-blind: clause (f) proves the verbatim mirror
under the 3n-1 cousin with swapped parities. The membership content is
per-map orbit facts and does NOT transport (witness: 5 is a depth-1
C-anchor and Cm-periodic). The +1 enters this claim exactly once: WHICH
map's trunk the family is anchored to -- value-pinned anchoring. A cover
claim built on this family consumes the sign through the anchor orbit
words and NOWHERE else; that joint is where any falsifier should attack.

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: the chain construction, the closed forms by binomial
congruence and exact floor-log counting, the leaf recursion from the
rotation law, the word bound by the climb-and-exponent encoding, the
forcing by taking logarithms, and the mirror computations.
`evidence/main.py` validates parent chains, checks BFS-vs-forward depth
agreement exactly on a bounded range, verifies both closed forms and the
leaf-recursion identity at multiple x, checks the word bound per depth,
and runs the mirror legs including the non-transport witness.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L56 as the exact-cover program's pricing theorem: each backward depth
priced exactly, positive density forced to depth log x / log log x, and
the missing depth-uniform anchor control stated as the gap]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full
modes. Recorded by its author (tier 0). This card describes a
fresh-context refutation review -- the filed clauses (a)-(f) matched
to the row of record with exact constant agreement everywhere (the
word-bound base, #F_1 = floor(L/6), the forcing constant, the
frame-grade marking carried in-statement), the whole proof re-derived
by hand (the chain construction with the j >= 2 first-hit argument,
the binomial congruence u_j == j (mod 3), both closed-form counts, the
child depth increment, the one-in-three law, the leaf-recursion
summand, the climb bound, word injectivity, and the D <= L + 8 / D > L
case split), both evidence modes green with all five mutation probes
convicting fast (the undersized-BFS-cap mutant confirming the
set-equality check catches completeness bugs), and an original attack
(a raw forward-simulation depth oracle against BFS, set-exact at
depths 1..5 -- one beyond the shipped evidence -- at X = 20001; closed
forms probed exactly at anchor boundaries x = u_j -+ 1 up to j = 30;
the leaf recursion pushed to F_4; per-node tightness control; and a
mirror-anchor BFS whose every member reaches 1 by raw simulation while
5 is never generated) -- that failed to refute the claim with zero
discrepancies and no precision findings. The review's second-route
harness is retained verbatim under
[[theory/g2_divergence/c1/L56_anchored_ray_family/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Roadmap

- [ ]
  [[research/g2_divergence/c1/anchored_ray_family_l56/doors/depth_uniform_anchor_control/_index|depth_uniform_anchor_control]]
  -- the missing ingredient clause (e) prices: depth-uniform, value-pinned
  unit-anchor control.
- [ ]
  [[research/g2_divergence/c1/anchored_ray_family_l56/doors/sharp_per_depth_asymptotics/_index|sharp_per_depth_asymptotics]]
  -- dormant refinement of the word bound, awaiting a consumer.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  paths, the date and its verdict, graded by a separate grader. The review
  described in Standing has none; the reviewer harness retained there is
  a leg, not a report.

**Next:**
1. Push depth_uniform_anchor_control -- the exchange of the exactness
   and uniformity quantifiers is the remaining problem of the
   exact-cover program; the door records why every cheap substitute
   fails and where the barrier-side fence posts stand.
2. Open sharp_per_depth_asymptotics only when a consumer appears (a
   composition priced in (e)'s constant c); until then the crude
   explicit-d bound is preferred.

## Research

Approaches and exploratory work concerning L56 are collected in
[[research/g2_divergence/c1/anchored_ray_family_l56/_index|its research collection]].
