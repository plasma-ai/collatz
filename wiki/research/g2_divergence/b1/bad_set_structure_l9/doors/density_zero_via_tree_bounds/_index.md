---
name: research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds
desc: |
  Open door: prove density(B) = 0 through L9(d)'s predecessor-tree
  decomposition. Mazur gives upper natural density(B) <= 1-c and
  claims B empty or of positive lower density, so density zero would
  be the conjecture; it and the uniform alien-tree upper bounds remain
  open. The residue-class/scaled-cutoff format fails at three
  identified channels; the live re-aim is a within-window bound
  plus an excursion-control invariant, and the closing input must
  be +1-specific.
tags: []
sources: []
status: open
created: 2026-07-23T20:05:00Z
updated: 2026-10-07T19:43:11Z
---

# research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds

[[research/g2_divergence/b1/bad_set_structure_l9/doors/_index|..]]

***

**Status: open** (re-aimed; see below for what is closed inside it).

**The target.** "B has density zero" -- in any density notion, natural
or logarithmic, upper or lower -- is a TARGET, not a known constraint.
No known theorem supplies it: Terras/Everett kill
{n : sigma_T(n) = infinity} (natural density 0), not B, and the bridge
of [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]](d) passes only
through orbit minima; Krasikov-Lagarias's counting bound
#B(x) <= x - x^{0.84} is asymptotically trivial for this purpose; Tao's
almost-all result gives logarithmic density 0 for every moving
threshold f(n) -> infinity, and B is the constant-threshold case,
exactly out of its reach.
[[../library/mazur_2026_natural_density_log_time/theorem_1_1|Mazur's natural-density theorem]]
(claims checked; proof not verified) upgrades that conclusion to natural
density zero for the exceptional set of every moving threshold
f(N) -> infinity, within C_Coll log N raw steps with C_Coll < 436; B
remains the constant-threshold case outside its reach.

[[../library/mazur_2026_positive_density_log_time/theorem_1_1|Mazur's Theorem 1.1]]
gives a fixed c > 0 such that the set of positive starts reaching 1 has
lower natural density at least c. Since B is its complement among the
positive integers, B has upper natural density at most 1-c. This is a
nontrivial density bound, but it does not give density zero or the
root-dependent upper bounds required by this door. L9(0) identifies the
positive convergent starts for ordinary C and shortcut T; this use makes
no conversion of Mazur's ordinary-step time bound. The native
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
records the source theorem as an adaptation with a kernel proof and
independently graded whole-statement fidelity, tier 2.

[[../library/mazur_2026_positive_lower_density_predecessors/corollary_1_2|Mazur's
predecessor-density corollary]] (claims checked; an unrefereed preprint
whose Lean development is not built here) says that B is either empty
or of positive lower natural density. If it holds, density zero for B
in any of the four senses forces B to be empty, so this door's target
is as strong as the conjecture rather than a step toward it. The
missing inequality below keeps its shape; its conclusion would now
settle the whole problem.

**The exact missing inequality.** By L9(d),
B = union over m in S_V of PredTree(m) with S_V of natural density 0.
Closing the gap through this door means a theorem of the shape:
#(PredTree(m) cap [1, x]) <= h(m) * x for all x >= x_0, with x_0
UNIFORM over the candidate roots m (m > V, sigma_T(m) = infinity),
h summable over every admissible root set with sum < 1, and tail
control. Membership in PredTree(m) means the ORBIT passes through m --
excursions above x included, which is the structural sting. All known
predecessor-tree machinery (Krasikov-Lagarias, Applegate-Lagarias,
Wirsching) bounds the tree of 1 from BELOW; it does not supply the
root-dependent, uniform summable upper bounds on alien trees required
here. A caution that shaped the target: upper density is not
countably subadditive, so per-tree density bounds with a convergent sum
do NOT bound the union's density -- the counting-function form with
uniform x_0 is what a proof must produce.

**Closed inside this door.** The residue-classes-plus-scaled-cutoffs
bound format (the Krasikov-Lagarias shape, relaxed to upper bounds)
cannot certify the inequality; this failed at three independent
channels. (S1) Scale non-propagation: the honest system of that format
degenerates to trivial bounds. (S2) Blind-boundary inflation caps even
the unimplementable exact-total steelman of the format. (S3) Excursion
escape, the structural channel: the whole format bounds only the
within-scale count #{n <= x in PredTree(m) : chain stays <= x}, which
runs measurably short (roughly 40 percent, near-flat in x) of the
membership count the target needs -- and the shortfall is sign-blind
(near-identical on 3n-1). The sign-blind calibration is itself a wall:
3n-1's genuinely inhabited alien trees carry order-one membership
proportions, so any sign-blind smallness certificate with a small
threshold is refuted outright, and a true theorem here must consume
+1-specific input or push thresholds past every measured scale.
Separately, a model-class witness shows classical counting statistics
alone (Terras/Korec-shaped axioms) can never force any nontrivial
density bound on B: axiom-respecting models reach bad-set density
1 - 1/m for every m. These wallings are recorded judgments calibrated
by exact computation, not filed theorems.

**The live re-aim.** Two pieces, both open: (1) a within-window bound
-- the format target above restricted to chains staying <= x, known
insufficient alone by S3 but still unproven; plus (2) an
excursion-control invariant -- an upper bound on
#{n <= x in PredTree(m) : the odd chain from n to m exceeds x}. The
drift identity of L10 (parity words above the floor) is the natural
in-tree language for (2): an excursion is a positive-drift segment
above scale, and the window machinery prices its odd-step cost. The
candidate invariant is expected to be +1-specific -- the same
specificity that part (b) of L9 consumes as literature is what any
density-zero theorem must consume structurally.
