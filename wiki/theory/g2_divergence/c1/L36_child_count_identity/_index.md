---
name: theory/g2_divergence/c1/L36_child_count_identity
desc: |
  L36 (child count identity): the class-resolved child-count
  identity -- main term floor(T/3^h) plus a boundary indicator
  computed from phase data one 3-adic level up; full windows are
  equality-grade; and the closure obstruction: no finite modulus
  2*3^K computes the counts, and (residues, integer scale) does not
  self-propagate -- the missing datum is the fractional log2-phase.
  The Krasikov-Lagarias autopsy. Sign-blind verbatim under 3n-1.
  Proved; map: C (odd predecessors).
tags: []
sources: []
id: L36
statement: |
  Let C be the charter map on Z_{>=1} (C(n) = n/2 for even n, 3n+1
  for odd n). Fix odd u in Z_{>=1} with 3 not dividing u; its odd
  children are v_t = (2^{eps+2t} u - 1)/3, t >= 0, with eps = 2 if
  u == 1 (mod 3) and 1 if u == 2 (mod 3), satisfying
  v_{t+1} = sigma(v_t), sigma(x) = 4x + 1, sigma a single 3^h-cycle
  mod 3^h (L14). For x in Z_{>=1} define the integer scale
  L = L(u, x) = max{ k >= 0 : 2^k u <= 3x + 1 } (:= -1 if none), and
  for h >= 1 let dist_h(c -> a) be the number of sigma-steps from c
  to a mod 3^h. Then: (I) T(u, x) := #{ t >= 0 : v_t <= x } =
  floor((L - eps)/2) + 1 if L >= eps, else 0. (II) For h >= 1, with
  q = floor(T/3^h), r = T - q 3^h, c_0 = v_0 mod 3^h: for every
  class a mod 3^h, #{ t : v_t <= x, v_t == a (mod 3^h) } = q + B(a)
  with B(a) = 1 if dist_h(c_0 -> a) < r, else 0. Moreover c_0 and
  eps are determined by u mod 3^{h+1} (one 3-adic level up), and c_0
  is NOT determined by u mod 3^h, even jointly with eps (eps alone
  is determined by u mod 3). (III) If r = 0, every class receives
  exactly q = T/3^h children: full windows are equality-grade with
  zero boundary. (IV) (Closure obstruction.) (a) For every K >= 1
  there exist odd u == u' (mod 2*3^K), 3 dividing neither, and a
  common cutoff x whose class-count vectors at h = 1 differ
  (explicit witnesses for K <= 4; a uniform size mechanism for all
  K): no function of u mod 2*3^K computes the class-resolved or
  total child count at a shared cutoff. (b) At h = 1 the exact
  scale datum does not self-propagate: there are pairs
  u == u' (mod 2*3^2) with L(u, x) = L(u', x) but
  L(v_0(u), x) != L(v_0(u'), x); so the state
  (residues mod 2*3^{h+1}, own L) -- which by (I)+(II) determines
  u's own class counts -- fails to determine the children's scale
  data one generation down. The missing datum sits in the
  fractional part of log_2((3x+1)/u). (V) (Sign mirror.) Under the
  cousin map Cm(n) = n/2 for even n, 3n-1 for odd n, all of
  (I)-(IV) hold verbatim with eps_-(u) = 1 for u == 1 (mod 3), 2
  for u == 2 (mod 3), children w_t = (2^{eps_-+2t} u + 1)/3,
  rotation sigma_-(x) = 4x - 1, and L taken against 3x - 1. The
  identity is sign-blind. [map: C (odd predecessors); sign mirror
  to 3n-1 stated in (V)]
status: proved
tier: 0
lean: Collatz.L36.claim
depends_on: [L12, L14]
created: 2026-07-23T21:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g2_divergence/c1/L36_child_count_identity

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L36_child_count_identity/_proof|_proof]]: Proof of L36 (child count identity): the floor formula, the
class-resolved identity with its one-level-up determination and
non-determination witnesses, full-window equality, the closure
obstruction by explicit verified witnesses plus the uniform size
mechanism, and the verbatim sign mirror.

[[theory/g2_divergence/c1/L36_child_count_identity/evidence/_index|evidence/]]: Machine evidence for L36: floor formula and class-resolved counts
vs brute force on boundary cutoffs both signs, level-up
determination with the uniform sharpness witness, constructed full
windows, the K <= 4 closure witnesses, the scale-split witnesses
(including the cousin triple), and the tree-level composition
census with class split.

***

**Significance (the Krasikov-Lagarias autopsy).** Krasikov-Lagarias-style
difference-inequality systems at level 3^k drive the record lower bounds
for #{n <= x reaching 1}
([[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|the analytic shelf's Krasikov-Lagarias 2003 card is the record instance of the method class
this identity autopsies -- context, not a proof dependency]]), and that
whole method class works with counting
functions indexed by residue classes evaluated at scaled cutoffs. This
claim localizes what the method discards, as an identity: per node and per
class the exact count is q + B, and a difference inequality replaces B by
0 (lower systems) or 1 (upper systems) -- the discarded mass is exactly
the boundary indicator, node by node. The obstruction clauses make the
discard non-optional for that state class: by (IV)(a) no finite residue
modulus determines B, and by (IV)(b) even adjoining the integer scale L
fails one generation down. What is exactly regular is named too: full
windows (III) carry zero boundary, so the lossless skeleton of the tree is
its full-window sub-recursion, with the r != 0 boundary trackable as
first-class state rather than bounded away. Both endgame directions are
recorded as [[research/g2_divergence/c1/child_count_identity_l36/doors/_index|doors]].

**The tower and the phase.** The boundary data at level 3^h is (c_0, r):
c_0 needs u mod 3^{h+1} -- one level UP, so the tower never closes at a
finite level (the phase-tower doctrine seeded on
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]]); r needs the size
phase, whose dynamics is a perturbed irrational rotation -- each odd step
shifts the fractional part of log_2((3x+1)/u) by +log_2 3 (mod 1) up to an
explicit perturbation 0 < -log_2(1 - y) <= 2y at y = 2^{-(eps+2t)}/u,
decaying geometrically (a real-log remark, NOT part of the integer lemma).
An exact substitution system on residues alone cannot exist; an exact
system must carry the phase as a coordinate.

**Honesty: what is NOT claimed.** Clause (IV) rules out the two tested
state forms -- finite residue data alone, and residue data plus the
integer scale L. Whether *every* state built from residues plus some
bounded integer summary of the phase fails likewise is an explicit
conjecture OUTSIDE this lemma (see the
[[research/g2_divergence/c1/child_count_identity_l36/doors/_index|doors]]); it is not
claimed here, and nothing downstream may cite it as proved.

**Sign-blindness (falsifier discipline).** Clause (V) is the c1 family's
falsifier contract executed inside the claim: the identity and both
obstruction clauses hold verbatim under 3n-1 -- the same witness triple
(u, u', x) = (101, 119, 805) exhibits the (IV)(b) split for both signs.
Boundary terms cannot distinguish 3n+1 from 3n-1; only root/cycle
structure does (see
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]]'s cousin
contrast). Any exact-cover proposal built on this identity must consume
root-reachability separately or it falsifies on the cousin map.

**How to verify.** [_proof.md](_proof.md) derives (I)-(III) and (V) in
full and proves (IV) by explicit verified witnesses plus the uniform size
mechanism (an existential claim with a verified witness is a complete
proof). `evidence/main.py` checks (I) against brute enumeration on
adversarial boundary cutoffs for both signs; (II) against brute per-class
counts for h = 1, 2, 3; the level-up determination exhaustively at
h = 1, 2 and the uniform insufficiency witness for h <= 7; (III) on constructed full windows;
(IV)(a) at K = 1..4; (IV)(b) at five witnesses plus the cousin triple;
(V) verbatim at h = 1, 2; and a tree-level composition census -- summing
(I) over the odd tree above root 1 (with
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]]'s u = 1 self-loop
exception and
[[theory/g2_divergence/c1/L13_ancestry_graph_structure/_index|L13]](c) ray
absorption) reproduces a truncated-enumeration BFS census and its class
split exactly (a self-consistency check over a shared bound-truncated
node set, NOT a census of Anc(1) on [1, x]).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L36 as the counting lane's autopsy bench: the exact identity naming
what every difference-inequality bound discards, and the closure
obstruction that forces the phase to be carried as a coordinate]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), consuming
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]]
(parameterization, rotation, single cycle) and, through it,
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]].
Recorded by its author (tier 0). The declaration named in the `lean:`
field, `Collatz.L36.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide);
it states clauses (I)-(V) for both signs, including the setup facts taken
from L14, and re-derives those facts for both signs itself. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the tier stays as recorded. This card
describes a fresh-context
refutation review -- the filed clauses (I)-(V) diffed against the
registry row of record (faithful expansion, both prior wording repairs
retained, the (IV)(a) every-K quantifier warranted by the uniform size
mechanism), every load-bearing step re-derived by hand (the exact
integer equivalence, the cycle walk with order exactly 3^h from
L14(3), the level-up division of the congruence by 3, the uniform
witness valuation exactly h - 1, all (IV)(a) partners and (IV)(b)
parent/child and cousin scales recomputed exactly), both evidence
modes green with all five mutation probes convicting fast, and an
original attack from the statement alone (an independent
reimplementation with a different distance method, engineered r-edge
cutoffs r in {0, 1, 3^h - 1} at h <= 6 for u up to 10^50 both signs,
deterministic pseudo-random u to 10^12, degenerate probes, and (IV)(a)
partners at K = 5..8 beyond the filed K <= 4) -- that failed to refute
the claim, with zero discrepancies and no precision findings. The
review's second-route harness is retained verbatim under
[[theory/g2_divergence/c1/L36_child_count_identity/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Roadmap

- [ ]
  [[research/g2_divergence/c1/child_count_identity_l36/doors/bounded_summary_obstruction/_index|bounded_summary_obstruction]]
  -- the universal bounded-summary conjecture, explicitly outside the lemma.
- [ ]
  [[research/g2_divergence/c1/child_count_identity_l36/doors/full_window_waypoints/_index|full_window_waypoints]]
  -- the exact-cover endgame on the r = 0 skeleton, boundary as first-class
  state.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none; the reviewer harness retained there is
  a leg, not a report.

**Next:**
1. Decide the bounded_summary_obstruction kill-or-confirm: prove the
   universal form or exhibit a self-propagating bounded phase summary
   -- either outcome settles whether the phase must be carried exactly.
2. Push full_window_waypoints past the fixed-window sub-density cap:
   the live question is whether a growing-window or mixed schedule
   keeps equality grade.

## Research

Approaches and exploratory work concerning L36 are collected in
[[research/g2_divergence/c1/child_count_identity_l36/_index|its research collection]].
