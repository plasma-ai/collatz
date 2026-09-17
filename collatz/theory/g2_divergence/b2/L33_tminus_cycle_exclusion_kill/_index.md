---
name: theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill
desc: |
  L33 (T-minus cycle-exclusion kill): Lemma M -- every mixed-offset
  arithmetic system of Level M (with nondegeneracy) lies in class A
  with the tight no-loss form of Ax3 -- and the 3n-1 system is a
  member with three disjoint cycles and an infinite non-reaching-1
  set, so no consequence of Ax1-Ax3 excludes nontrivial cycles or
  forces a unique attractor. Proved; map: Level-M shortcut systems;
  T and T-minus are members.
tags: []
sources:
  - https://arxiv.org/pdf/math/0309224
id: L33
statement: |
  Fix j >= 1 and a map b from the odd residues mod 2^j to odd
  integers. The mixed-offset system T_b : N -> N is T_b(n) = n/2 for
  n even and T_b(n) = (3n + b(n mod 2^j))/2 for n odd, subject to
  (WD): T_b(n) in Z_{>=1} for all n, and, when j >= 2, to (Nd)
  nondegeneracy: r |-> (3r + b(r mod 2^j))/2 mod 2^j is injective
  from the odd residues mod 2^{j+1} to Z/2^j. Level M is the class
  of such systems, with structure maps s = id, pi(n) = n mod 2.
  Then: (a) (Lemma M) every Level-M system is a (2,3) parity system
  in the sense of L32, with C0 = 1, C1 = (1 + max_r |b(r)|)/2,
  C2 = 2^j + 1, and Ax3 holds in the strong form |count(w, N) -
  N 2^(-k)| <= 2^j + 1 for ALL k -- no depth restriction, no N^(1/2)
  loss. (b) T_minus (j = 1, b = -1; the 3n-1 system in shortcut
  form) is a member with three pairwise-disjoint cycles in Z_{>=1}
  -- {1}, {5, 7, 10}, and the 11-cycle {17, 25, 37, 55, 82, 41, 61,
  91, 136, 68, 34} -- and its non-reaching-1 set B(T_minus) is
  infinite (it contains {5 2^m : m >= 0}). (c) Consequently, no
  statement Q that holds in every member of class A entails, over
  members whose point set lies in Z_{>=1} and contains 1, that the
  non-reaching-1 set is empty, nor that the system has a unique
  cycle -- refuted at the single member T_minus, where every such Q
  holds while B(T_minus) is infinite with three disjoint cycles. In
  particular the derived statistics L32(i)-(ii), which DO hold for
  T_minus, cannot exclude nontrivial cycles for the genuine map.
  [map: Level-M mixed-offset systems in shortcut normalization;
  genuine T (j = 1, b = +1) and T_minus (j = 1, b = -1) are members]
status: proved
tier: 0
depends_on:
  - L32
created: 2026-07-23T20:40:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill

[[theory/g2_divergence/b2/_index|..]]

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_proof|_proof]]: Proof of L33: Lemma M by finite-level maps (well-definedness,
per-parity bijectivity via (Nd), the 2^j word-count induction,
axiom bookkeeping with the tight all-depths Ax3), the 3n-1
witness by exact orbit arithmetic, and the no-go consequence by
entailment at the single member T_minus.

[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/_index|evidence/]]: Machine evidence for L33: exhaustive Lemma-M word counts on
residues for T, T_minus, and mixed (Nd) systems at j = 2 and j = 3
(all depths to 9), the degenerate negative control breaking without
(Nd), the three T_minus cycles and the {5 * 2^m} non-reaching-1
family by exact orbit arithmetic, and the tight Ax3 checked
directly on integer ranges against the level-map prediction.

***

**Significance.** This is the witness half of the class-A no-go for the
CYCLE component of the bad set, and the area's formalization of the
cousin test. [[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] proves
Terras/Korec-grade statistics from Ax1-Ax3 alone; this claim exhibits an
honest arithmetic member -- the 3n-1 system, not an abstract
construction -- that carries all those statistics while owning three
disjoint cycles and an infinite non-reaching-1 set. The consequence (c)
is the constraint-atlas entry: any mechanism whose inputs are
consequences of Ax1-Ax3 is sign-blind (it cannot tell +1 from -1), and
sign-blind mechanisms provably cannot exclude nontrivial cycles. A
winning cycle-exclusion argument must FAIL on 3n-1 -- it must consume
the sign of the offset, which is exactly what the Diophantine cycle
machinery does and what fixed-level congruence data provably do not.

**The tight Ax3 is the separating datum.** Lemma M gives Level-M
members Ax3 with constant error 2^j + 1 at EVERY depth -- no N^(1/2)
loss, no depth window. Arithmetic members are therefore far inside the
class boundary; the N^(1/2) slack of L32's Ax3 is consumed only by the
area's synthetic witnesses (the ghost ray of L34, the two-track member
of L49). This tight form is also what powers the rigidity theorem on
L35 (periodic itinerary forces periodic orbit in Level M), whose proof
consumes 2-adic affine integrality -- a Level-M resource invisible to
class A.

**Honesty and scope.** Statement (c) is about proofs FROM THE AXIOMS;
it does not restrict sign-sensitive arguments (3n-1's nontrivial cycles
mirror negative 3n+1 cycles, and the Diophantine cycle machinery
distinguishes the signs). The 5n+1 map is NOT a member of class A (its
odd branch violates Ax2's multiplier-3/2 geometry), so nothing here
speaks to it -- the class boundary itself encodes (2,3) vs (2,5). The
witness's exceptional set here is the cycle component of B; the
divergence component is the separate witness on L34 (ghost-ray
divergence). And the statistics are consistent throughout: L32 applies
to T_minus, whose nontrivial cycles live inside the finite-stopping-time
set (sigma(10) = 1 -- one step from 10 dips to 5). Finite stopping time
constrains size dips, not attractor membership; that is the precise
sense in which stopping-time statistics are blind to cycles.

**How to verify.** [_proof.md](_proof.md) proves Lemma M by three
finite-level steps (level maps tau_m, per-parity bijectivity, the 2^j
word-count induction) plus the axiom bookkeeping, then part (b) by
exact orbit arithmetic and part (c) by one-line entailment logic.
`evidence/main.py` checks the word-count claim exhaustively for T
(b = +1), T_minus (b = -1), and genuinely mixed j = 2 and j = 3 systems
satisfying (Nd), for all depths k <= 9; runs a DEGENERATE j = 2 control
(offsets colliding mod 4) and confirms the uniform count breaks -- so
(Nd) is not removable; verifies the three cycles, their disjointness,
the {5 2^m} family, and the direct-count form of Ax3 on integer ranges.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L33 as the cycle-face witness of its statistics no-go: the honest 3n-1
member that makes class-A mechanisms provably sign-blind]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The strongest
recorded attack -- hunting a Lemma-M break at depths and levels beyond
the machine-checked range -- is preserved as a walled door: the
induction is uniform in k and j, and the degenerate control shows the
(Nd) hypothesis is exactly where the theorem would break if it could.
The claim is recorded by its author (tier 0). This card describes a
fresh-context refutation review -- the statement audited
clause-by-clause against the row of record (the tight all-depths Ax3
confirmed as inherited, not silently strengthened; the depends_on [L32]
edge matched exactly), every proof step re-derived hostilely (level-map
well-definedness, both injectivity cases including the automatic j = 1
instance of (Nd), the word-count induction, the axiom bookkeeping, the
cycle arithmetic by hand, and the one-directional L32 consumption
checked for circularity), the evidence mutation-tested for teeth
(corrupted cycle element, degenerate table swap, and a shifted-offset
variant all caught; one surviving probe traced and shown a provable
semantic no-op), and four original attacks (exhaustive T_minus orbit
classification to 10^6 with stray-cycle detection, Lemma M at untested
mixed j = 3 and j = 4 systems by an independent full-period counting
method, a degenerate j = 3 teeth control, and L32's finite-N counting
display instantiated on T_minus at 10^6) -- that failed to refute the
claim. The review's one precision finding (machine coverage of mixed
systems stopped at j = 2) is repaired in the evidence as it stands: the
leg-1 sweep now includes a genuinely mixed j = 3 system. No record of
that review (revision, scope, verdict, grade) is retained under
`evidence/verify/`, so it confers no tier.

## Roadmap

Nothing mathematical is open: the no-go, the described scrutiny, and the
walling of its lone recorded attack
([[research/g2_divergence/b2/tminus_cycle_exclusion_kill_l33/doors/untested_level_break/_index|untested_level_break]],
(Nd) shown sharp by the degenerate control) are folded into the standing prose.
Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.

## Research

Approaches and exploratory work concerning L33 are collected in
[[research/g2_divergence/b2/tminus_cycle_exclusion_kill_l33/_index|its research collection]].
