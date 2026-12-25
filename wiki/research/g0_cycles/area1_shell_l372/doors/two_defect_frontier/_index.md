---
name: research/g0_cycles/area1_shell_l372/doors/two_defect_frontier
desc: |
  Both divisibility exclusions at area two hold at tier 0.
  L576 treats two distinct places and L587 treats a single
  place. Their common proof uses L15014. Independent grading
  of a uniform proof remains open. The staircase arguments
  and their separate finite checks are recorded here.
tags: []
sources: []
status: open
created: 2026-07-23T18:20:00Z
updated: 2026-12-24T11:56:11Z
---

# research/g0_cycles/area1_shell_l372/doors/two_defect_frontier

[[research/g0_cycles/area1_shell_l372/doors/_index|..]]

***

**The two mathematical assertions have proofs at tier 0.**
The question remains open at the verification standard below.
[[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]] proves a common denominator bound for both
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|the two distinct changes of L576]] and
[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|the size-two change of L587]]. It treats formal
words, identifies all the exceptions at level three and
uses no hypothesis on the sign of the conductor.

The staircase arguments have a separate record. The first
size estimate in Lemma SZ failed because
$40^{300}2^{55}>3^{1041}$ and $\log_3 15<2.474$. Its repair
uses the integer thresholds $49q_{j+1}$ and $16q_{j+1}$. In
checking the margins one must in particular test the first
monomial with two occurrences of $\theta$, for which
$40^{15}2^4<49^{15}$. The repaired lemma applies at $j\ge6$.
A separate review rejected the header $j\ge4$. The lower
levels use exact scans. The filed audit of the staircase
proof is ungraded. The adverse verdict on the two-shift
dossier of L587 concerns the scope of the retained checks and
the assertion at level 22. Neither review grades the deductions
from L15014.

**Target.** Extend the area-1 shell theorem to the metric area-2 shell at
convergent levels. Two +-1 height defects at distinct seams of a
rotation of s_j collapse, by the D_{j-1} (or, at a_j = 1, the
D_{j-2}) unit multiplication and the Wronskian ladder, to a
THREE-monomial integer (five signed 2-3-monomials with the unit
conductor expanded; a moving quotient if written as an equality)
whose non-divisibility by D_j must be certified uniformly in j.
The magnitude-2 single-defect component of the metric shell is a
separately named leg with its own collapse, not a sub-case.

**The object, exactly.** The area-1 proof kills each defect's reduced
integer by size or by a single valuation pin. With two distinct unit
defects, the collapsed object
([[theory/g0_cycles/L576_uniform_area2_exclusion/_proof|L576's Lemma C1]])
is a three-monomial integer C = W + D'(u_1 + u_2) — the Wronskian
monomial plus the two D'-multiplied defect monomials; expanding D'
gives five signed 2-3-monomials generically, and writing C = tD
introduces an unrestricted moving integer t. Two premises this door
carried before the family was attacked are repaired as unsupported:
the object is NOT a fixed-coefficient 4-term S-unit equation under
any normalization found, and the recorded "92.8/76.0 percent closed
by the single-unit mechanism at j = 7/8" pair has no runnable
derivation behind it and is not reconstructible under any census
convention tried (the reconstructions give 94.5/96.7 whole-cyclic;
notably every convention puts j = 8 ABOVE j = 7, so the recorded
falling pair is not a rounding of anything).

**Comparison with the staircase argument.**
The [[theory/g0_cycles/L576_uniform_area2_exclusion/_proof|staircase argument for L576]]
uses three normalizations (T2, X2 and H2), the size estimates
(S) and (V) of L372, residues modulo two, three and four, and
a two-step Wronskian identity at $a_j=1$. At level three the
four formal hits all have a zero gap. At levels four through
eight every formal word is excluded. At levels seven and
eight the checks cover every configuration by certificates
and compare a sample against direct divisibility. For a
single change of size at least two, one affected gap is
nonpositive at every level.

[[theory/g0_cycles/L15010_two_seam_shell_at_coprime_cells/_index|L15010]] proves the two-place assertion for $4\le j\le11$
by an exact census and rotation invariance. For $j\ge12$
it confines possible exceptions to three classes of total
size $6q_j-12$. The tests modulo eight and nine in L15014 (ii)
exclude all three.

**The bar (fixed; stated before any attack).** The door
passes when all four hold mechanically:

1. **Statement fidelity.** The door's object is the
   two-distinct-signed-unit-defect family plus the separately named
   magnitude-2 single-defect component (never silently inferred as a
   sub-case); the repaired premises above stay repaired.
2. **Fixed-level closure.** 100% exact-arithmetic closure of the
   whole cyclic census at j = 7 and 8 — met on both components:
   two-defect 186660/186660 and 883120/883120; magnitude-2
   single-defect 612/612 and 1330/1330 canonical (186660/883120
   redundant), each reproduced by independent implementations
   (L576's and L587's evidence). Census-convention note (binding on
   any count comparison): L576 counts absolute seam PAIRS,
   4·binom(q,2); the single-seam family's canonical census is 2q
   with redundant (rotation, interior seam, sign) count
   2q(q−1) = 4·binom(q,2) — an algebraic identity at every q, so the
   equal totals are neither a coincidence nor a shared convention;
   state both conventions wherever counts are compared.
3. **An audited uniform proof.** The exclusion must hold for
   every $j\ge4$ and for positive gaps at $j=3$. The only
   nonelementary input allowed is the effective bound in L328.
   L15013 cites Rhin's Proposition (7) directly. For this
   application the consequence in [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] also suffices.
   In fact, with $z=|\ell\ln2-k\ln3|$, it gives
   $z>(\ln2)/(360k^{13.3})>(2k)^{-13.3}$ since $\ln2>1/2$
   and $2^{13}>720$. Thus $1-e^{-z}\ge z/(1+z)$ gives the
   same comparison used in L15014. The two deductions are
   at tier 0. An independent grade remains necessary here.
4. **No silent scope creep.** Area 3 and the sign wall stay outside
   this door; Theorem M's m-band fence and Theorem S's area-4 sign
   wall stand unchanged — with the twin-area convention flagged: the
   3n-1 twin 17-cycle's word at (7, 11) has prefix-height area 4
   under the fixed representative and 3 minimized over rotations, so
   "area 4 exactly" is not used as a sharp fence until the
   convention is pinned.

**Two features of the staircase argument.**

1. The repaired size lemma gives exact integer predicates.
   Their audit is separate from the proof via L15014.
2. At level seven, of the 2772 pairs of signed changes in the
   straddle class, 2514 resist the common shift. They belong to
   the 7357 remaining configurations counted in
   [[research/spine_potential/no_nontrivial_t_cycles_l526/leads/straddle_class_frontier/_index|the
   straddle-class census]]. In [[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/_index|the separate three-shift checks of L576]],
   T2, X2 and H2 together cover all 7357. The mixed shift
   X2 suffices for the 2514 resisting straddles. These counts
   use the $4\binom q2$ signed pairs. The single-position count
   is $2q$. At level six the three shifts cover
   the 4628 remaining cases. At level five the direct scan
   finds no hits among the 3280 signed pairs.

**Protocol rulings on this door's bar (from recorded failures on this
ground; they bind every future pose here).**

1. **Rename tests compare PREDICATES, never families.** Disjointness
   of difference-vector families is automatic for distinct defect
   shapes and tests nothing; a rename test that "passed on family
   disjointness alone" has not run. The binding form: run the
   candidate mechanism's predicate AND the incumbent theorem's
   predicate (its own thresholds, its own constants) side by side on
   the same input set, and record both closure tables. (Recorded
   failure: the magnitude-2 pose's kill test (vi) argued the L372
   leg instead of running it; the run shows L372's own H/T/W
   predicate closes the magnitude-2 family at every Cond+ level —
   the mechanism was L372's, transported.)
2. **The pre-derivation sweep includes a mechanism-name pass.** The
   object-name regex is not enough: sweep regime names, condition
   names, and cover/shift/normalization vocabulary too, and a
   surfaced hit inside a barrier or boundary clause must be answered
   in writing before any derivation starts. (Recorded near-miss: the
   magnitude-2 sweep surfaced L372 clause (ii) — "the mechanism's
   true boundary is the two-defect corner/straddle 4-term S-unit
   family" — and the closure ledger, and the derivation proceeded
   anyway; caught at verification, at the cost of the pose's novelty
   claim.)

**Dead shortcuts, recorded (obituaries bind future work).**

- **The literal 2-adic mirror of the joint 3-adic pin is dead**:
  reducing a hit modulo 2^{min(r, a, p_{j-1})} caps the modulus at
  2^{p_{j-1}} while the quotient term carries 3^{q_j} — the gap is
  ~p_j - p_{j-1} bits, and the census fires on exactly 0 of 185440
  (j = 7) and 0 of 880464 (j = 8) base-interior configurations.
  Walling brick: prose judgment on the size ledger; the census is
  the evidence.
- **The joint 3-adic pin (J3) is not a mechanism for this door**: it
  is L372's regime W run on the two-defect collapsed integer, gated
  on the earlier defect lying in L372's window (v_1 >= p_{j-1} - 1
  at the base cut), and its coverage is the continued-fraction
  artifact (1 - q_{j-1}/q_j)^2 + o(1) — 68.4% at j = 7, 29.0% at
  j = 8, below 1/4 at every level with partial quotient a_j = 1,
  never tending to 1. Correct arithmetic, dead as a route to
  uniformity; its verified census stands as the coverage law's
  evidence.
- **Bajpai–Bennett's effective 4-term theorem does not reach this
  object**: the true wall is term count plus coefficient height —
  2024 work reaches five-term S-unit equations over |S| <= 3 places
  including infinity, so the place count alone is not the
  obstruction — but the collapsed object is a congruence C = tD
  with an unrestricted moving t, and its expanded form carries
  coefficients (|D'|, |D''|) that grow with j, outside any
  fixed-coefficient effective family. Hypothesis mismatch on term
  count and coefficient height, not a size problem.

**Scope of further work.** The complementary valuation test,
the finite partition of the tail and the bound on the quotient
are unnecessary for the deductions from L15014. They bear on
alternative proofs by the staircase method.
