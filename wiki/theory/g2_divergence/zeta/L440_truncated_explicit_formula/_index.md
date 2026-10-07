---
name: theory/g2_divergence/zeta/L440_truncated_explicit_formula
desc: |
  L440 (truncated explicit formula): per y, the depth-A word side
  is a blind geometric main term plus ONE defect monomial; window
  counts are 2^{A+L-j} in the blind range; under A <= L, deep range
  j >= j*(A, L) survivors are exactly the realized cycle elements of
  period dividing A (counts = census values when also 2^L >= 136). The
  only sign-consuming term is the atom positivity bit; the +1 deep
  reading is equivalent to the cycle half of Collatz. Middle range:
  measured only. Proved; map: shortcut T_d on Z_2.
tags: []
sources: []
id: L440
statement: |
  Work in the shortcut frame, named in-statement: for d in
  {+1, -1}, T_d(n) = n/2 (n even), (3n + d)/2 (n odd) on Z_2; W(y)
  is the parity itinerary of y; for V in {0,1}^A with k ones,
  C(V) = SUM_i v_i 3^{sigma_i} 2^i (sigma_i = #ones of V at indices
  > i), Delta(V) = 2^A - 3^k, x_d(V) = d C(V)/Delta(V) in Z_2;
  ell(.,.) is the agreement length of letter sequences;
  ell*_A(y) = ell(W(y), (W(y)|_A)^infinity) >= A is the
  self-agreement of y's itinerary with its own A-periodization; for
  cap >= A, Z_A(t; y) = SUM_{V in {0,1}^A}
  t^{min(ell(W(y), V^infinity), cap)}. Then: (a) [per-y identity]
  for every d, y in Z_2, A >= 1, cap >= A: Z_A(t; y) =
  SUM_{m=0}^{A-1} 2^{A-1-m} t^m + t^{min(ell*_A(y), cap)} -- the
  main term is y- and d-blind and the entire defect is one monomial
  of degree >= A. (b) [window count, blind range] for L >= A and
  A <= j <= L: #{ y in [1, 2^L] : ell*_A(y) >= j } = 2^{A+L-j},
  identically for d = +1 and d = -1. (c) [deep range = atoms only;
  hypothesis A <= L] with j*(A, L) = min{ j : 2^j > 2^{L+1} 3^A },
  for every j >= j*(A, L) the set { y in [1, 2^L] : ell*_A(y) >= j }
  equals the set of elements of realized positive T_d-cycles of
  period dividing A lying in [1, 2^L]; under A <= L and 2^L >= 136
  (136 = the largest twin-cycle element, evens included) the counts
  are N_{-1}(A) = 1[1|A] + 3[3|A] + 11[11|A] and
  N_{+1}(A) = 2[2|A], with the atom lists census-certified for
  A <= 26 and the set equality proved for all A <= L. The only
  sign-consuming term in (a)-(c) is the positivity bit "x_d(V) in
  [1, 2^L]" on the atom side; the statement "for every A, the
  d = +1 deep-range survivor set is {1, 2} for 2|A and empty
  otherwise" is equivalent to the cycle half of Collatz (no
  nontrivial positive cycles). Middle range L < j < j*(A, L): no
  theorem is claimed -- survivor counts there are measured data
  only. [map: shortcut T_d on Z_2; branch words are parity words]
status: proved
tier: 0
depends_on:
  - L438
  - L268
created: 2026-07-23T23:05:00Z
updated: 2026-10-07T22:41:35Z
---

# theory/g2_divergence/zeta/L440_truncated_explicit_formula

[[theory/g2_divergence/zeta/_index|..]]

[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_proof|_proof]]: Proof of L440: (a) the per-y identity by partitioning branch
words at their first difference from W(y); (b) the blind-range
window count via the halo law's single residue class per word;
(c) the deep-range collapse to cycle atoms via an integer size
bound, with the census pins supplying the atom lists.

[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/evidence/_index|evidence/]]: Machine evidence for L440: the per-y identity exhaustively at
modest depth, window counts and deep-range survivor sets over a
full window both signs, the F-1 boundary witness, the +1 mirror
check, and middle-range measurements clearly labeled as data.

***

**Significance.** This is the lane's explicit formula: for each y
the depth-A profile of agreement lengths against all 2^A branch
words splits into a geometric main term that carries *no*
information about y or the sign d -- the blind main term of
[[theory/g2_divergence/zeta/L438_blind_main_term/_index|L438]], whose
count 2^{A-j} this page re-partitions -- plus exactly ONE defect
monomial per y. Summed over a dyadic window the defect monomials
produce the blind-range window count 2^{A+L-j}, still sign-dead;
and past the explicit cutoff j*(A, L) the entire survivor set
collapses to the realized cycle elements of period dividing A --
the atoms. The sign of the system enters at exactly one place: the
positivity bit deciding which branch fixed points x_d(V) land in
the window. That localization is the point: the twin systems
d = +1 (conjecturally one cycle) and d = -1 (three known cycles)
share every other term, so the d = +1 deep-range reading -- {1, 2}
survivors for even A, none otherwise -- is a *reformulation* of the
cycle half of Collatz, not progress toward it.

**Dependencies.** The halo law and fixed-point itinerary powering
(b) and (c) are proved in
[[theory/g2_divergence/zeta/L438_blind_main_term/_index|L438]]'s _proof.md
(depends_on); the atom values quoted in (c) are the census pins
recorded on the page of
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]]
(depends_on: machine-certified data that L268 records beside its
claim, not part of its statement; certified to Syracuse depth
r <= 26, which covers shortcut periods A <= 26 since a period-A
cycle has r <= E = A).
The within-stratum separation of the branch constants feeding the
same lane is
[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/_index|L439]]
(sibling: the conductor leg; not consumed by this page's proofs).

**Hypothesis honesty (repaired display).** The atom-count display
in (c) requires BOTH A <= L and 2^L >= 136: 136 is the largest
twin-cycle element with evens included (91 is only the largest odd
one), and the size bound in the proof consumes A <= L. An earlier
display omitted A <= L and used 91; it is refuted at
(A, L) = (11, 7), where 2^7 = 128 >= 91 yet the 11-cycle element
136 exits the window (count 11, not 12). The set equality itself
held even there; the statement above carries the repaired
hypotheses.

**Schedule caveat.** A depth-A truncation sees only cycles of
period DIVIDING A: the 17-orbit (period 11) is invisible at A = 10
and present at A in {11, 22}; the trivial +1 atom needs 2 | A. The
divisibility brackets in N_d(A) encode this; "missing pole"
readings at non-multiples are an artifact of the schedule, not a
phenomenon.

**Middle-range honesty.** Between the blind range (j <= L) and the deep range
(j >= j*), the survivor counts are MEASURED DATA ONLY: they track the blind
extrapolation 2^{A+L-j} for a few letters past L, then collapse to the atom
count roughly 8-12 letters past L (measured at L = 16, A <= 12, both signs).
`evidence/main.py`, full mode, re-measures four points of that transient as
data: d = -1, A = 11 gives 1022 at j = 17 and 12 at j = 28; d = +1, A = 12
gives 2034 at j = 17 and 2 at j = 28. No decay theorem for this
transient is claimed; that gap is the open door
[[research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay/_index|middle_range_decay]]
(the door records why the gap is the load-bearing one).

**Fence.** (a)-(c) are proved for all parameters under their stated
hypotheses; the atom lists inside (c) are census-certified for
A <= 26, and beyond that depth the deep-range theorem still pins
survivors = periodic elements, with the atom lists then
conjectural. Nothing here excludes any cycle -- the +1 mirror is a
reformulation, and the machine legs are calibration at their stated
depths, never evidence toward infinite statements.

**How to verify.** [_proof.md](_proof.md): three short arguments --
a partition by first difference, a residue-class count, and a size
bound. `evidence/main.py`: the per-y identity exhaustively (quick
A <= 8), window counts and deep-range survivors over the full
window [1, 2^12] (quick) / [1, 2^16] (full), both signs, the F-1
boundary witness at (11, 7), the +1 mirror at all tested A, and the
middle-range measurements; `--quick` ~0.5 s, full ~12 s (documented
in the script).

**Fidelity and provenance.** This claim carries a minted id and
keeps the page group's name: it is the main theorem of the
bare-slug `truncated_explicit_formula` page group (lemma slug
zeta1_6, the Z1-EF section), which carried no registry row of its
own. The source's F-1 audit repair (the hypothesis 2^L >= 136 AND
A <= L, replacing a refuted 91-only display) is carried in the
filed statement and declared in the hypothesis-honesty prose with
its (11, 7) refutation witness. Nothing on this page inherits
external standing from the old record; the proof and evidence are
self-contained.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L440 as the truncated explicit formula of its zeta lane: the window
identity assembling the blind main term and the census pins]].

**Standing.** Proved for all parameters under the stated hypotheses by the
self-contained argument in [_proof.md](_proof.md) (atom lists census-certified
to A <= 26); machine-checked at the stated depths. Author-recorded (tier 0):
that proof and the machine evidence under `evidence/` are the warrant on this
page; the premises L438 and L268 read tier 0 in the live ledger. This card
describes a fresh-context refutation review that verified fidelity to the
source's Z1-EF section display for display, including the carried F-1
hypothesis repair with its (11, 7) refutation witness recomputed (survivor
count 11 = 1 + 10, the 136 element exiting the 128-window), the twin-balance
localization, the +1-mirror equivalence, the schedule caveat, the measured-only
middle-range fence, and the middle-range data points reproduced exactly;
re-derived the proof (the first-difference partition with its bucket count, the
residue-class count with disjointness from j >= A, the size chain consuming
A <= L, and the census-depth covering argument), with deps verified on their
home pages (L438 engine; L268 census pins); found both evidence modes green with
the census-constant mutant convicting red and fast; matched the one open door to
the old priced gap; and mounted an original four-leg attack -- per-y identity
closed over ALL residues at three cap choices including the boundary,
blind-range counts at small windows including the L = A edge, the deep range
checked against an independent orbit-closure cycle finder consuming no census
list, and an A > L corner survey outside the claimed hypothesis on which the set
equality held at every surveyed corner -- that failed to refute the claim. The
review's band-wide finding (no on-page minting declaration) is folded above as
the fidelity-and-provenance paragraph, so the reviewed text differs from the
current page and no record fixes the revision it read; its harness is preserved
verbatim under
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report, grade or subject revision, so it confers
no tier: no verification record of an independent review of this claim is
retained in this repository. As of 2026-09-17 the card read tier 1 on that
description alone.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject date, paths
  and verdict, graded by a separate grader, with the premises L438 and
  L268 reading tier at least 1 at filing (both read tier 0 in the live
  ledger). The review described in Standing left only its harness there.
- [ ] Middle-range decay theorem for L < j < j*(A, L) -- the transient collapse
  is measured data only:
  [[research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay/_index|middle_range_decay]].
- [ ] Atom lists inside (c) are census-certified only for A <= 26;
  beyond that depth the deep-range set equality still holds but the
  lists are conjectural.

**Next:**

1. Push
   [[research/g2_divergence/zeta/truncated_explicit_formula_l440/doors/middle_range_decay/_index|middle_range_decay]]:
   the equidistribution question the door isolates (A-prefix residue classes
   longer than the window still meeting [1, 2^L]) is the missing quantitative
   content of the formula.
2. Extend the atom-list certification depth by deepening the census
   pins of
   [[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]]
   past r <= 26 -- the only conjectural ingredient in (c).

## Research

Approaches and exploratory work concerning L440 are collected in
[[research/g2_divergence/zeta/truncated_explicit_formula_l440/_index|its research collection]].
