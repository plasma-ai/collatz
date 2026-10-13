---
name: theory/models_computation/L495_truncated_spectral_ladder
desc: |
  L495 (truncated spectral ladder): along the rung ladder of
  truncation heights E, the CF-convergent block products Q(p/q, E)
  of L494 carry per-rung exact Perron data with three strict
  certificates -- strict envelope r_E < R(p,q), strict rung
  monotonicity r_E < r_{E'}, and the per-rung per-step gap
  r_{3,E}^(1/65) < r_{5,E}^(1/7) at the flagships 41/65 vs 3/7 --
  plus exact placement of the certified true-word window brackets
  against the periodic intervals. Slope-only; sup_E stays open.
tags: []
sources: []
id: L495
statement: |
  Adopt the framework of L494 verbatim: T-form shortcut maps
  T_{m,b}(n) = n/2 (n even), (m n + b)/2 (n odd) at odd m >= 3,
  every object b-blind; theta' = log_m 2; truncated step matrices
  M_0^(E), M_1^(E) on excess states {0..E}; canonical Beatty block
  w(p/q); block product Q(p/q, E) with w_1 applied first; envelope
  R(p,q) = q^q / (p^p (q-p)^(q-p)); r_E the largest real root of
  the characteristic polynomial of Q(p/q, E). Fix the flagship
  convergents 41/65 (m = 3) and 3/7 (m = 5) with rung ladder
  E in {1, ..., 10, 16, 20}, and the spot convergents 1/2, 2/3,
  5/8, 12/19 (m = 3) and 1/2 (m = 5) with rungs E in {4, 8, 16,
  20}. Then, per rung and certified by exact integer and rational
  comparisons only: (i) the characteristic polynomial of Q(p/q, E)
  is monic integer of degree E+1, a dyadic interval [lo, hi]
  isolates r_E (Sturm count exactly 1, no roots above hi), and a
  primitivity exponent t with Q(p/q, E)^t entrywise positive exists
  at every listed rung, so r_E = rho(Q(p/q, E)) is the simple
  dominant eigenvalue; (ii) strict envelope: r_E < R(p,q) -- the
  polynomial is nonzero at R and has no roots in (R, hi0] for the
  Cauchy bound hi0; (iii) strict rung monotonicity: r_E < r_{E'}
  for consecutive rungs E < E' of every listed ladder, certified by
  separated isolating intervals hi_E < lo_{E'} (the non-strict
  r_E <= r_{E'} is L494's compression domination); (iv) per-rung
  gap: at every rung E shared by the two flagship ladders the
  per-step rates separate, r_{3,E}^(1/65) < r_{5,E}^(1/7),
  certified by the exact comparison hi_{3,E}^7 < lo_{5,E}^65;
  (v) slope-only: the constructor consumes (p, q, E) alone -- m and
  b never enter -- so the shared spot convergent 1/2 has one ladder
  serving both rigs; (vi) placement data rows, not a rate theorem:
  at every rung E of the 41/65 ladder shared with the certified
  m = 3 true-word window-bracket family at window length L = 512
  (E in {2, 4, 5, 6, 7, 8, 16}; brackets carried as statement
  data), the per-step bracket endpoints place strictly below
  respectively strictly above the periodic interval via exact 65th
  powers. No inequality between any periodic r_E or R(p,q) and the
  aperiodic m = 3 survival growth rate is claimed in either
  direction, and no sup_E or limit identity is claimed.
  [map: T-form shortcut; b-blind]
status: proved
tier: 0
depends_on: [L115, L494]
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T22:42:22Z
---

# theory/models_computation/L495_truncated_spectral_ladder

[[theory/models_computation/_index|..]]

[[theory/models_computation/L495_truncated_spectral_ladder/_proof|_proof]]: Proof of L495: each per-rung assertion reduces to a finite family
of exact integer or rational comparisons -- Sturm isolation and
primitivity give the simple dominant root (L494's Lemma D), zero
Sturm count above R gives the strict envelope, interval separation
gives strict rung monotonicity, cross-multiplied interval powers
give the per-rung gap, and the placement rows are exact 65th-power
comparisons of certified data.

[[theory/models_computation/L495_truncated_spectral_ladder/evidence/_index|evidence/]]: Machine evidence for L495: per rung, char polys by two independent
routes, Sturm isolation, primitivity at every rung with a
minimality guard, strict envelope via zero Sturm count above R,
strict rung monotonicity by interval refinement to separation with
a reversed-order guard, the per-rung m = 3 vs m = 5 gap by exact
interval powers with an exponent-swap guard, the one-ladder
slope-only check at 1/2, placement rows with a swap guard, and a
letter-swap mutation leg. Quick ~0.15 s, full ~31 s.

***

**Significance.** L494 establishes the CF-convergent spectral family
and its all-heights envelope; this claim runs the ladder itself. Per
rung it upgrades every comparison to a strict, individually
certified form: the envelope bound becomes strict at each E, the
structural monotonicity r_E <= r_{E'} becomes strict separation of
isolating intervals at every consecutive pair, and the m = 3 vs
m = 5 direction of the full survival gap is reproduced inside the
truncated family at every shared rung with exact per-rung constants.
The placement rows record exactly where the certified aperiodic
window brackets sit relative to each periodic interval -- the data
that makes the missing periodic-vs-aperiodic comparison mechanism
(the dormant program on
[[theory/models_computation/L494_cf_spectral_family/_index|L494]]) a
sharply posed question rather than a vague hope.

**Conventions.** Everything spectral is
[[theory/models_computation/L494_cf_spectral_family/_index|L494]]'s:
truncated step matrices (M_0^(E) drops the flow E -> E+1, M_1^(E)
keeps the excess-0 death), Beatty block, w_1-first block product,
envelope R(p,q), b-blindness. The rung ladders and the flagship/spot
split are part of this statement. All certificates are exact:
integer characteristic polynomials, dyadic isolating intervals,
rational envelopes and brackets; every strictness claim reduces to
an integer or rational comparison.

**Bracket data.** The certified true-word window brackets carried by
clause (vi) as statement data, one row per shared rung E (m = 3,
window length L = 512; derivation and certification at
[[theory/models_computation/L115_bounded_excess_fragments/_index|L115]]):

| E | lower | upper |
| --- | --- | --- |
| 2 | 5/3 | 7/4 |
| 4 | 9/5 | 28/15 |
| 5 | 28/15 | 17/9 |
| 6 | 15/8 | 243/128 |
| 7 | 15/8 | 39/20 |
| 8 | 17/9 | 39/20 |
| 16 | 19/10 | 39/20 |

**Scope.** The ladder measures the PERIODIC truncated systems only.
The placement rows in (vi) compare two families of certified bounds
-- the true-word window brackets (whose derivation belongs to the
bounded-excess fragment family claim
[[theory/models_computation/L115_bounded_excess_fragments/_index|L115]],
carried here as statement data) against the periodic intervals -- and
assert nothing about
the true aperiodic rate versus the periodic rate. r_E is
monotone along each ladder and sup_E r_E is bounded by R(p,q), but no
limit or sup identity is claimed. The old statement of this material asserted
primitivity only where an exponent was recorded; the certified runs
produce an exponent at every listed rung, so the statement here
asserts primitivity at every rung outright.

One structure verdict is on the record here because an audit of the
polynomial-impossibility claim
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]]
requested it: if the (3/2)^K
amplification of the m = 3 dynamics had a transfer-matrix image,
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]]
predicts it would act on a degree filtration stepping monotonically
down. In this construction the verdict is consistency in the strong
sense that no such image exists at all -- the matrices are constant
0/1 bidiagonal integer matrices with no polynomial entries and no
degree grading, the only filtration present is the excess band
(stepped bidirectionally, +1 under M_0's odd branch and -1 under
M_1's even branch), and the multiplicative amplification data lives
entirely in the driving word, i.e. in the cocycle, not in any single
matrix. The aperiodic growth is a Lyapunov quantity of a
Sturmian-driven cocycle, not a spectral datum of one matrix; this
formalism never represents the amplification polynomially. B-blind
like everything here; a remark about this rig, not about
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]]'s.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the survival-spectra lane this claim runs rung by
rung: the strict per-rung certificates between L494's family and
the open sup question]].

**How to verify.** Run `evidence/main.py` (quick ~0.15 s: flagship
rungs {1..6}, spot rungs {2, 4}, placement at E in {2, 4, 5, 6};
full ~31 s: the statement's complete ladders): per rung the
characteristic polynomial by two independent routes, Sturm
isolation, primitivity at every rung with a minimality guard,
strict envelope via chi(R) != 0 plus zero Sturm count on (R, hi0],
strict monotonicity by interval refinement to separation with a
reversed-order guard, the per-rung gap by exact interval powers
with an exponent-swap guard, the one-ladder-for-1/2 slope-only
check, the placement rows with a swap guard, and a non-rotation
letter-swap mutation leg on the 41/65 block. See
[_proof.md](_proof.md) for why each finite certificate proves the
per-rung assertion.

**Standing.** Proved (see [_proof.md](_proof.md)); every assertion is
a finite family of exact integer or rational comparisons, executed
in full by the evidence in both modes. Machine evidence green in
quick and full modes. Author-recorded (tier 0): that proof and the
machine evidence under `evidence/` are the warrant on this page; the
premise L115 reads tier 0 in the live ledger from 2026-10-07 (its
statement was corrected that day and the review of the corrected
statement asserted no tier, a side clause of its part (ii) refuted as
stated with every theorem standing; it read tier 1 on the review filed
under its `evidence/verify/refutation_review_3/`), and L494 is consumed
at the standing on its own card. L115's statement was repaired on 2026-09-18
(the repaired statement is the subject of L115's second review, as of
2026-09-18T02:48:12Z) -- clause (ii)'s upper implication,
refuted-as-stated over num/den > 2 by the review recorded under
[[theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review/_index|L115's
evidence/verify/refutation_review/]], is narrowed to
1 < num/den <= 2 -- and the certified bracket rows this card carries
all have upper rates at most 2, inside the surviving range, so this
card's reading of L115 never relied on the refuted quantifier range
and carries no stale mark. This card describes an independent
fresh-context adversarial review that re-derived the full grid — all
44 rungs — on its own frozen engine (Berkowitz characteristic
polynomials, own Sturm isolation, primitivity exponent at every rung
including the E = 1 cells, justifying the tightened primitivity
clause), re-proved the strict envelope in a second form, re-checked
rung monotonicity by interval separation at every consecutive pair
and the per-rung gap at all 12 shared flagship rungs by the exact
65th/7th-power comparison, re-placed all 7 bracket rows against its
own intervals with a swap-guard control, and ran two original
extensions (interpolating rungs E = 11..15 on both flagships and a
53/84 spot ladder) on which every statement clause also holds. Its
two precision notes (bracket data carried on the statement surface;
the quick-mode smoke rung) are folded in. The review's checker
`l435.py` is preserved verbatim, with the engine `l434.py` it
imports (its checks unedited; one comment banner reworded on
2026-09-17), under
[[theory/models_computation/L495_truncated_spectral_ladder/evidence/verify/_index|evidence/verify/]]
as a reviewer leg covering clauses (i)-(v) and the two extensions,
with the disclosed defect in its mutation phase; the placement-row
re-check of clause (vi) is described here only. The leg carries no
report, grade or subject revision, so it confers no tier: no
verification record of an independent review of this claim is
retained in this repository. As of 2026-09-18T00:26:09Z the card read
tier 1 on that description alone. No Lean declaration exists for this
claim in this tree.

## Roadmap

- [x] Proved: per-rung strict certificates across every listed ladder --
  strict envelope, strict rung monotonicity, and the per-rung m = 3 vs
  m = 5 per-step gap at all shared flagship rungs -- plus the exact
  placement rows against the certified true-word brackets.
- [x] The described review re-derived all 44 rungs on its own frozen
  engine and ran two original extensions (rungs E = 11..15, a 53/84
  spot ladder) on which every clause also holds; precision notes
  folded in.
- [x] Evidence green in quick and full modes; second route preserved
  runnable under evidence/verify.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject's
  paths, the review date and its verdict, graded by a separate grader, with the
  premises L115 and L494 reading tier at least 1 at filing (both read
  tier 0 in the live ledger). The review described in
  Standing left only its checker and engine there.
- [ ] Identify sup_E r_E --
  [[research/models_computation/truncated_spectral_ladder_l495/doors/close_the_sup/_index|close_the_sup]]
  (dormant); the matrix-cocycles shelf lists
  [[../library/hare_morris_sidorov_theys_2011_finiteness_counterexample/_index|the JSR finiteness counterexample]] and [[../library/morris_2011_mather_sets_jsr/_index|the Mather-set structure theory]] as carded inputs for that program, unconsumed here.
- [ ] Carry the per-rung gap to the true aperiodic words --
  [[research/models_computation/truncated_spectral_ladder_l495/doors/transfer_the_gap/_index|transfer_the_gap]]
  (dormant).

**Next:**

1. Monotone convergence with a certified geometric tail bound on the
   rung defect (close_the_sup's first route) -- pinning the sup would
   already upgrade the placement rows.
2. Try the purely finite squeeze on the gap first: certify the m = 5
   true-word lower bracket above the m = 3 upper bracket at a common
   window length, recording which bracket refuses to tighten if it
   fails.

## Research

Approaches and exploratory work concerning L495 are collected in
[[research/models_computation/truncated_spectral_ladder_l495/_index|its research collection]].
