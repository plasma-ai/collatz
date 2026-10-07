---
name: research/g2_divergence/b1/bad_set_structure_l9/leads/alien_tree_majorant
desc: |-
  Open lead: the density-zero door's former premise that nothing
  bounds alien predecessor trees from above was contradicted at
  leaf-count grade by the held Applegate-Lagarias 1995 tree-search
  paper: the upper inequality in Theorem 2.1's proof bounds the
  level counts of every pruned backward tree from above,
  root-uniformly and effectively, and the
  majorant-Chernoff bounds on heavy-weight leaves count the
  small-value descendants the door's within-window re-aim piece
  asks to bound. The S3 excursion wall is untouched.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T22:30:56Z
---

# research/g2_divergence/b1/bad_set_structure_l9/leads/alien_tree_majorant

[[research/g2_divergence/b1/bad_set_structure_l9/leads/_index|..]]

***

**Status: open.** The door's premise is quoted as its former
wording, and the majorant inequality is located in Theorem 2.1's
proof rather than its statement (corrected 2026-10-07).

**The contradicted premise.** The
[[research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|density_zero_via_tree_bounds
door]] once grounded its target's difficulty in the sentence "All
known predecessor-tree machinery (Krasikov-Lagarias,
Applegate-Lagarias, Wirsching) bounds the tree of 1 from BELOW;
nothing bounds alien trees from ABOVE." At leaf-count grade the
second half of that sentence was contradicted by the very paper it
names. The door instead says that this machinery "does not supply
the root-dependent, uniform summable upper bounds on alien trees
required here", which stands: the majorant half bounds level counts,
not the door's summable counting-function form. David
Applegate and Jeffrey C. Lagarias, *Density bounds for the 3x+1
problem. I. Tree-search method*, Mathematics of Computation 64
(209) (1995), 411-426, works both halves of its tree statistics:
the minorant half is the familiar pi_a(x) >= c_a x^0.65 lower bound,
and the majorant half -- the upper inequality
N*_{jk+l}(a) <= N^+(k)^{j+1} (0 <= l < k) in the proof of
Theorem 2.1 (printed p. 416), which gives the theorem's
limsup_j N*_j(a)^{1/j} <= g^+(k) in (2.14), with Table 2.2
supplying g^+(30) = 1.358386 -- bounds the level counts of every pruned
backward tree from above, alien roots included (any root
a != 0 mod 3), root-uniformly and effectively.
[[../library/applegate_lagarias_1995_density_bounds_1/_index|The analytic shelf holds the
paper as its Applegate-Lagarias part I tree-search card]]; tier-0
context, as all literature: a published theorem the corpus cites,
never verification.

**The within-window machinery.** Level counts alone are not the
door's currency; the paper's section 3 is. Its majorant-Chernoff
machinery -- the majorization (3.10), the leaf-count bound (3.11),
the Chernoff evaluation of Lemma 3.2, tabulated as the chi*_k
column of Table 3.1 -- bounds from above the number of HEAVY-weight
leaves N*_j(a; alpha) of any pruned tree. By the weight ledger
(2.4), l <= 3^{-weight(l)} 2^k a, heavy-weight leaves are
small-value descendants of the root, and (2.5),
l = (1 + o(1)) 3^{-weight(l)} 2^k a for weight(l) <= (6/10)k, makes
the value-weight correspondence two-sided up to a (1 + o(1))
factor -- the within-window
members that piece (1) of the door's live re-aim asks to bound.
The paper itself performs the value-window-to-weight conversion
when it counts preimages of Korec's "bad elements": leaves
l <= x at height j = log x/log 2 in the tree of a root y ~ x^beta
correspond to weight fraction alpha >= 1/2, the count is bounded
by the chi*_k data, and its footnote states the rigor debt (a few
light leaves, alpha < 1/2, creep in because T^{-1} has (2x-1)/3
instead of 2x/3; a rigorous variant of (2.5) can be used to show
their contribution is asymptotically negligible).

**The paper quantifies its own fence, in the door's currency.** The
section-1 remark states that this upper-bound approach improves
Korec's beta_c = log 3/log 4 "only if a certain threshold is
exceeded, and it is not reached by tree depth k = 30" -- made
exact at (3.16): effectiveness needs chi_k < .171331, against
chi*_30 = .268692 in Table 3.1. A published datum for where the
within-window bound starts to bite, and a warning that the
majorant tables as printed do not yet clear it.

**The chain and the wall.**
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]](d)'s
decomposition B = union over m in S_V of PredTree(m) is the sole
bridge from stopping-time theorems to the bad set, and a
within-window upper bound on alien trees is one of the two named
pieces of the door's live re-aim toward density(B) = 0. The door's
S3 wall -- excursion escape -- is untouched, exactly as the door
already records: piece (1) is known insufficient alone by S3 but
still unproven, and this lead supplies candidate machinery for
piece (1), never the whole closure; piece (2), the
excursion-control invariant, gains nothing here. One map caution:
the paper's trees are backward trees of the shortcut map T, while
PredTree(m) reads C-orbit passage -- L9(0)'s value-set bridge is
the in-corpus conversion, and counts transfer in value windows,
never step counts. The corpus home for the same backward-tree
counting mathematics is
[[theory/g2_divergence/b1/_index|the b1 program's C-native
predecessor-pressure ladder]].

**Upgrade condition.** Derive the door's counting-function-form
within-window bound #{n <= x in PredTree(m) : chain stays <= x}
from the majorant tables -- converting depth-graded heavy-leaf
counts to value windows via the ledger (2.4), carrying the
footnote's rigor debt for light leaves -- with the uniform-x_0
quantifier the door demands. The door's premise sentence already
reads as the narrower summable-bound claim; citing Theorem 2.1's
majorant half there is a door edit for its owner, outside this
lead's mandate.
