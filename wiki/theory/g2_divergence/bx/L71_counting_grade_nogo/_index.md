---
name: theory/g2_divergence/bx/L71_counting_grade_nogo
desc: |
  L71 (counting-grade no-go): nothing derivable from Ax1-Ax3, nor
  from Ax1-Ax3 + Ax-P, proves the model-internal bad set B_S null
  (natural or logarithmic density) or uniformly bounded below
  density 1: the two-track members S_W(m) of L49 satisfy every
  consequence of the axioms while their bad sets have lower density
  >= 1 - 1/m. The Terras/Everett/Korec counting inputs, as
  axiomatized, cannot give d(B_S) = 0. Retype of L49's
  meta-corollary; rises with L49. Proved; map: class-A shortcut
  systems.
tags: []
sources: []
id: L71
statement: |
  Let A be the class of (2,3) parity systems S = (X, T, s, pi)
  with constants (C0, C1, C2) satisfying Ax1-Ax3 (class A in the
  sense of L32), and let A_P := {S in A : pi(x) = s(x) mod 2 for
  all x} be the parity-coherent subclass (axiom Ax-P, as on L49).
  For a member S define its model-internal bad set
  B_S := {x in X : the T-orbit of x is disjoint from s^{-1}(1)}.
  (i) (Witness family.) For every integer m >= 3 there is an
  explicit member S_W(m) of A_P -- hence of A -- on X = Z_{>=1}
  with constants (C0, C1, C2) = (1, 11 m, 2): the itinerary
  discrepancy is uniform at C2 = 2 while the branch constant
  C1 = 11 m grows with the member (no m-uniformity of the full
  constant tuple is claimed or needed), and its bad set has lower
  natural density liminf_N #(B_{S_W(m)} cap [1, N]) / N
  >= 1 - 1/m. (ii) (No-go.) Consequently no statement derivable
  from Ax1-Ax3 alone, nor from Ax1-Ax3 + Ax-P, can prove --
  uniformly over members -- that B_S is null in natural density,
  or null in logarithmic density, or even that its lower density
  is bounded by any constant strictly below 1. Quantifier order:
  for each epsilon > 0 some member has lower density
  >= 1 - epsilon; no single member with a density-1 bad set is
  claimed. (iii) (Counting-grade consequence.) The Terras-type
  and Korec-type statistics are derived from Ax1-Ax3 (L32), each
  member satisfying them at its own finite constants; those
  statistics, and every other consequence of the same axioms, are
  therefore jointly consistent with a bad set of lower density
  1 - epsilon: the Terras/Everett/Korec-grade counting inputs, as
  axiomatized, cannot yield d(B_S) = 0 in any density notion.
  [map: class-A (2,3) parity systems in shortcut normalization;
  the witnesses S_W(m) are the two-track members of L49; nothing
  is asserted about the genuine map or the genuine bad set]
status: proved
tier: 0
depends_on: [L49, L32]
created: 2026-07-23T21:45:00Z
updated: 2026-10-07T20:16:54Z
---

# theory/g2_divergence/bx/L71_counting_grade_nogo

[[theory/g2_divergence/bx/_index|..]]

[[theory/g2_divergence/bx/L71_counting_grade_nogo/_proof|_proof]]: Proof of L71 (counting-grade no-go): the witness family cited
from L49, the two-line uniformity contradiction, the
Abel-summation reduction of logarithmic to natural lower density
(re-derived in full), and the counting-grade consequence with
the per-member constants discipline made explicit.

[[theory/g2_divergence/bx/L71_counting_grade_nogo/evidence/_index|evidence/]]: Machine evidence for L71: the second-route verifier harness only.
The claim itself carries no primary evidence by design (retype
discipline -- the witness family's canonical machine checks live
with L49), so the second route, which re-implements the
construction from the filed prose and simulates it end-to-end,
is the only machine check filed here.

***

**Significance.** This is the counting-grade no-go in first-class,
registry-facing form: the axiomatized content of the classical
Terras/Everett/Korec counting theorems -- everything derivable from
Ax1-Ax3, with or without the parity-coherence axiom Ax-P -- cannot
prove the model-internal bad set null, in natural or logarithmic
density, and cannot even bound its lower density uniformly below 1.
The claim is a retype: its entire mathematical load is carried by the
two-track witness family S_W(m) of
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]], and this page
adds no new construction -- only the
two-line inference layer, the logarithmic-density reduction, and the
standalone statement that lets the no-go be cited without unpacking
the witness construction. It sharpens the question this theme's
backward package answers structurally: the counting grade cannot
empty the bad set, so any input that does must be strictly beyond
Ax1-Ax3 -- the backward package
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] is exactly
such an input, and what it buys and still cannot buy is
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]] and
[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/_index|L98]].

**Boundary context.** The no-go is one rung of the input-grade
ladder. The rung above it on the statistical side (full Tao grade)
also admits ghost-style and two-track witnesses, and the backward
(Krasikov-Lagarias) grade admits the S_W family too -- the full
backward package with both attractors floored -- so the no-go
extends beyond bare counting; those extensions are their own claims
(the Tao-grade side on
[[theory/g2_divergence/b2/L437_tao_grade_boundary/_index|L437]], resting
on the compliance verdicts of L435; the backward side ids L99 and
L100) and are out of scope here. What dies at the BX rung is the
log-thin ghost SHAPE
([[theory/g2_divergence/bx/L98_bx2_ancestry_structure/_index|L98]](iv)),
not the positive-density bad set: no proven rung of the ladder
excludes S_W(m).

**How to verify.** [_proof.md](_proof.md) carries the complete
inference layer, including the Abel-summation reduction of
logarithmic to natural density (re-derived in full). The witness
family's construction and its machine checks are L49's: this claim
deliberately consumes the family as a cited dependency (retype
discipline -- one canonical construction, one page owning its
verification), so it rises exactly with L49 and its evidence subtree.
This page carries no primary evidence of its own: every
machine-checkable computation in the statement is the family's, and
duplicating those checks here would fork their canonical home.

**Honesty.** Nothing here says anything about the genuine bad set B
of the genuine map: B_S is the model-internal (kind-3) notion, and
the quantifier order is per-epsilon-member -- no single member with a
density-1 bad set exists in the family, and none is claimed. The
no-go concerns input GRADES, not methods: it does not say counting
arguments are useless (they prove real density statements per
member), only that no consequence of the axiomatized counting inputs
can be "B_S is null" uniformly over class A or A_P. Constants
context: the tuple (1, 11 m, 2) is as recorded with the witness
family; the load-bearing facts here are only A_P-membership, the
uniform C2, and the 1 - 1/m density floor.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L71 as the counting-grade verdict of its no-go program: the retype
naming what the whole class of counting statistics cannot certify]].

**Standing.** Proved by the inference layer in [_proof.md](_proof.md)
over the cited witness family.
Statement cross-checked against the registry-of-record row.
Dependencies:
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]]
(the two-track witness family S_W(m), whose page owns the
construction and its machine verification; this claim rises only
with it) and
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (the class-A
interface, Ax1-Ax3, and the derived Terras/Korec-type statistics
named in (iii)). Author-recorded (tier 0): the retained evidence is
the inference layer in [_proof.md](_proof.md), the cited L49
subtree, and the reviewer's re-implementation harness under
[[theory/g2_divergence/bx/L71_counting_grade_nogo/evidence/verify/_index|evidence/verify/]]
-- a leg, not a report. This card describes a fresh-context
refutation review -- statement fidelity against the row (constants,
uniform C2 = 2, quantifier order, the per-member constants
discipline in (iii)), the two-line uniformity contradiction and the
Abel-summation reduction (lower log density from lower natural
density) re-derived exactly, the no-evidence-by-design structure
checked against the corpus law with the cited L49 subtree green as
it stands, and an original attack (an end-to-end RE-IMPLEMENTATION
of S_W(m) from the filed construction prose alone, not L49's
evidence code, at m = 3, 4 on [1, 40000]: exact track partition and
phi inverses, literal Ax-P, planted cycle verified, bad set by
direct orbit simulation, C2 = 2 discrepancy checked at
block-unaligned offsets with worst deviation 1.625) -- that failed
to refute the claim. The review also discharged the flagged
L71<->L49 constants-reconciliation duty: the interface HOLDS as
filed, with the row-level 1 - 1/m (here) vs 1 - 1/(2m) (L49) floor
difference a genuine a-fortiori weakening declared on both pages,
C1 = 11m untouched, and measured bad densities landing exactly on
the 1 - 1/(2m) floor. No record of that review (revision, scope,
verdict, grade) is retained, so it confers no tier. The
re-implementation is preserved as the second-route check under
[[theory/g2_divergence/bx/L71_counting_grade_nogo/evidence/_index|evidence]] --
it would catch any silent constant or construction drift between the
two pages.

## Roadmap

Nothing mathematical is open: a retype whose mathematical load is
L49's (further work lands there), with the delivered inference
layer, the described scrutiny, and the reconciled L71<->L49
constants interface folded into the standing prose. The
verification record remains:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject revision, paths and verdict, graded by a separate
  grader, with the premises L49 and L32 reading tier at least 1 at
  filing (L49 reads tier 0 and L32 tier 1 in the live ledger). The review
  described in Standing has none; the retained reviewer harness
  under `evidence/verify/` is a leg, not a report.
