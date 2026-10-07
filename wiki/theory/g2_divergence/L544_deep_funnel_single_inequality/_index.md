---
name: theory/g2_divergence/L544_deep_funnel_single_inequality
desc: |
  L544 (deep-funnel single inequality): proves the comparison
  3/(5a^3) < 1/(a+1) for integer a >= 2 and the bracket
  1.7095 < 1/(log2 3 - 1) < 1.7096; the deep-funnel residual, its
  round-4 constraint set, the AM-9 floor, the lambda >= 1 Baker
  fence and the repair rider are quoted, OPEN. Map: shortcut T on
  the plus lane.
tags: []
sources: []
id: L544
statement: |
  Work with the plus-lane shortcut map T and the depth
  d(x)=v_2(x+1) convention of L336; write L3=log2 3.
  (a) SINGLE-INEQUALITY ARITHMETIC.  For every integer depth a>=2
  the exact comparison 3/(5a^3)<1/(a+1) holds, equivalently
  3(a+1)<5a^3.
  (c) AM-9 CONSTANT BRACKET.  1.7095<1/(L3-1)<1.7096, so 1.7095
  is the four-decimal floor of the supercritical-supply constant
  1/(L3-1), also named by L402, and not its exact value.
  OPEN (not proved in this tree).  The symbols p_w, y*, lambda,
  and the constraints (R1)--(R5) below are vocabulary of the
  recorded deep-funnel inequality; their definitions and the five
  individual constraints are not present in this corpus, so every
  clause of this part is quoted at author-recorded standing.
  (a) SINGLE-INEQUALITY FORM.  The deep-funnel residual is recorded
  as depth-a hit density 1/(a+1) against available mass 3/(5a^3).
  (b) ROUND-4 CONSTRAINT SET.  The residual is restated against the
  constraints (R1)--(R5), recorded as proved, with exact margins.
  This card records the set's existence, grade, and role; it does
  not invent the absent list or supply a proof of it (none is
  filed in this corpus).
  (c) AM-9 COMPLEXITY FLOOR.  At recorded standing,
  p_w(N)>1.7095(N-log2 y*) kills every aperiodic word of complexity
  slope below 1.7095.  The quoted pages identify this slope with
  the constant 1/(L3-1) bracketed above.
  (d) BAKER-TRANSPARENCY FENCE.  The recorded lambda>=1 fence makes
  every Baker/EIM ride self-dark.
  (e) RIDER.  Until the two repair re-mints named by the deep-funnel
  bookkeeping land (the NR+/NR- closure attempt, refuted as worded
  with no repaired wording recorded here, and the pointwise strata
  floors, whose narrowed repair is
  [[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]]),
  no consumer may spend any certified margin from the quoted
  clauses (a)--(d).
  [map: shortcut T on the plus lane; depth and mantissa conventions
  per L336]
status: proved
tier: 0
depends_on:
  - L402
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T21:52:56Z
---

# theory/g2_divergence/L544_deep_funnel_single_inequality

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L544_deep_funnel_single_inequality/evidence/_index|evidence/]]: Exact-integer checks for L544's own arithmetic: the certified
1.7095/1.7096 bracket, density-versus-mass comparison, its a=1
boundary control, and the 123=3*41 arrival-premium identity.

***

**Significance.** This files the deep-funnel single inequality, the third
witness of the deep funnel in the superseded statement of
[[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]] and one of
the three directions used by the DEEP branch of the superseded statement of
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] (L418 and
L417, refuted as written, carry the same inequality).  Both successors were
refuted as stated by batch fresh-context verification and re-scoped in place;
neither re-scoped statement uses this inequality, and L566's standing keeps
only the scalar comparison of (a) as surviving arithmetic.  Its value is the
single-inequality target and its quantitative fences, not a new solution: the
inequality's record itself says which low-complexity and Baker-transparent
designs are already priced out.

**Exact arithmetic carried in-tree.** For every integer \(a\ge2\),
\[
 5a^3\ge20a>3a+3,
\]
which proves the comparison in clause (a).  The lower decimal certificate in
(c) is
\[
 17095(L3-1)<10000
 \quad\Longleftrightarrow\quad 3^{17095}<2^{27095},
\]
and the upper certificate is
\[
 17096(L3-1)>10000
 \quad\Longleftrightarrow\quad 3^{17096}>2^{27096}.
\]
Both are evaluated as exact integer powers by the evidence leg.

**Clause-level reconciliation.** The complexity-slope constant is the same
constant used by
[[theory/wall/wallb/connector/L402_am3_arrival_lock/_index|L402]]'s
canonicalization threshold, so it is cited rather than independently minted.
The slope 1.7095 cannot be the constant's exact value: the strict integer
certificates above place the exact constant between consecutive four-decimal
values.  No existing filed claim carries clauses (a), (b), (d),
or the AM-9 assertion of (c).

**The constant's other names.** Together with L402's canonicalization
threshold, the constant of (c) is met on every kill front: on the cycles
front as the lower edge of
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116(C)'s residual window after
any total tower kill, K > 1.7095 m — the sole m-growing floor in the SdW
range anatomy]]; on the tower front as
[[theory/g1_tower/L379_break_rewrite_dissolved/break_ledger|the twin mean-depth
floor D/W > 1/(L3-1) on L379's break ledger, whose certified 41/24 repair
(3^41 < 2^65) rounds the same constant downward]]; on the divergence front
as the coefficient of
[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_index|the gap floor
g > (j-1)/(L3-1) that L546(a) forces at expensive down-windows (excess >= 2,
an antecedent unwitnessed through its level-23 census), carrying the same
strict bracket]].  All four names are the supercritical word-supply rate
1/(L3-1), so a margin instrument beating the rate on one front names its
target shape on the others; the clause-(c) bracket is the one reusable
certificate.  These are naming edges, not inputs; the bracket is
unconditional integer arithmetic, so citing it spends nothing under the
rider (e).

**Sign-site.** The \(+1\) enters the pinch through the depth
\(a=v_2(x+1)\) whose hit density is priced in (a).  In the quoted ledger the
deciding tax gap is \(123=3\cdot41\), explicitly identified as the \(+1\)'s
arrival premium on the
[[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/doors/v3_pre_repay_recurrence/_index|v3 pre-repay recurrence page]].
The evidence leg checks that integer identity; it does not pretend to
reconstruct the five absent constraints.

**Standing and provenance.** Recorded by its author; tier 0.  This proposition
is quoted from the superseded statements of L566 and L567 (L417 and L418
carry the same inequality) and from the v3 pre-repay recurrence page, which
records clauses (b)--(d), the rider and the \(123=3\cdot41\) premium; all
record it at author-recorded standing, and no proof of it is filed in this
repository.  The card records the quoted clauses, not a proof of them.  Only the
elementary decimal and density arithmetic is re-derived here.  L402 supplies the
already-filed occurrence of the shared named constant and stands at tier 0.
The statement text was reworded to remove predecessor identifiers and stale
standing glosses; its mathematical content is unchanged; there is no
verification record to update because the claim has had no independent
verification.  On 2026-10-07 clause (c)'s closing gloss was corrected: the
quoted pages call 1.7095 the constant's four-decimal floor, not an equality,
so the clause now says only that a decimal equality would be false.  On
2026-10-07 the statement was re-scoped in place from five quoted clauses to
the two proved here, the comparison \(3/(5a^3)<1/(a+1)\) for integers
\(a\ge2\) of (a) and the bracket \(1.7095<1/(L3-1)<1.7096\) of (c), both
proved above and certified by `evidence/main.py`, with the residual of (a),
the set (b), the AM-9 floor of (c), the fence (d) and the rider (e) moved
into a part marked OPEN (not proved in this tree).

**How to verify.** Read clauses (a)--(e) as a two-register statement:
the density inequality and decimal bracket are own-voice arithmetic, while
the residual, the existence and margins of (R1)--(R5), the meanings of
\(p_w,y^*,\lambda\), their closures, and the rider are quotations.
`evidence/main.py` checks the two power certificates, scans the rational
density comparison through \(a=100000\) behind the displayed all-\(a\)
domination, checks the \(a=1\) reversal as a boundary control, and verifies
\(123=3\cdot41\).  A machine leg cannot add definitions or proof to the
quotation-only clauses, so it does not claim to check them.

**What this claim does not assert.** It does not enumerate (R1)--(R5), define
the quotation-only complexity objects, spend a certified margin, or prove the
deep-funnel residual.  It gives no pointwise or windowed coset-minimum bound;
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s missing clause
remains missing.  The rider is part of the proposition, not a roadmap item
that this filing clears.

## Roadmap

- [x] The quoted single-inequality, constraint-set, AM-9, Baker-fence, and
  rider clauses are present with the quotation-only vocabulary fenced.
- [x] Every own-voice arithmetic display has an executable exact-integer leg.
- [ ] Independent fresh-context adversarial verification and the two repair
  re-mints remain open; tier 0 is the only standing warranted here.

**Next:**

1. Recover the definitions and exact list (R1)--(R5) from an admissible source
   before any consumer attempts to spend their margins.
2. Keep the repair rider (e) in force while auditing the single-inequality
   typing against the funnel identification superseded in L567.
