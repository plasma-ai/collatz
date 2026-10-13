---
name: theory/g2_divergence/zeta/L270_ef_reduction_window_landing
desc: |
  L270 (EF reduction and truncation error): for j >= A the survivor
  count S_d(j; A, L) is exactly the total window-landing count of
  the 2^A branch fixed points x_d(V) mod 2^j, as a partition -- the
  truncated explicit formula's realization content is pure landing
  data. For j > L the landings split atoms + near + far: proved
  near cutoff 2^j <= 3|Delta(V)|2^L, far support only on the
  near-critical cells |2^A - 3^k| < 3^k 2^{A-L-1}; F == 0 verified
  A <= 12, L = 16. Proved; map: shortcut T_d on Z_2.
tags: []
sources: []
id: L270
statement: |
  Work in the shortcut frame, named in-statement: for d in
  {+1, -1}, T_d(n) = n/2 (n even), (3n + d)/2 (n odd) on Z_2; W(y)
  is the parity itinerary of y; for V in {0,1}^A with k ones,
  C(V) = SUM_i v_i 3^{sigma_i} 2^i (sigma_i = #ones of V at indices
  > i), Delta(V) = 2^A - 3^k (odd), x_d(V) = d C(V)/Delta(V) in
  Z_2; ell*_A(y) is the self-agreement of L440 and S_d(j; A, L) =
  #{ y in [1, 2^L] : ell*_A(y) >= j }; "y == x_d(V) (mod 2^j)"
  means v2(y - x_d(V)) >= j in Z_2, and such a y is a landing of V.
  Then: (a) [EF reduction] for every d, A >= 1, L >= 1 and every
  j >= A: S_d(j; A, L) = SUM_{V in {0,1}^A} #{ y in [1, 2^L] :
  y == x_d(V) (mod 2^j) }, and the landing sets of distinct V are
  disjoint, so the right side partitions the survivor set. The
  hypothesis j >= A cannot be dropped: for j < A the right side can
  strictly over-count (machine witness (A, L) = (11, 7), every j in
  {8, 9, 10}; hand witness d = -1, A = 2, j = 1, where y = 5 lands
  on both V = (1, 0) and V = (1, 1)). (b) [T-EF decomposition] Call
  V a window atom if x_d(V) is an integer in [1, 2^L]; near if
  |x_d(V)| <= 2^{L+1} as a real number and V is not a window atom;
  far otherwise. For j > L with j >= A, grouping the sum in (a)
  accordingly gives S_d(j; A, L) = N_d^{win}(A, L) + G_d(j; A, L) +
  F_d(j; A, L), where: (i) every window atom contributes exactly
  one landing (the point x_d(V) itself) at every such j, and
  N_d^{win}(A, L) = # window atoms = # elements of realized
  positive T_d-cycles of period dividing A lying in [1, 2^L];
  (ii) [near cutoff, proved] a landing y != x_d(V) on a near V
  forces 2^j <= 3 |Delta(V)| 2^L; hence G_d(j; A, L) = 0 whenever
  2^j > 3 * 2^L * max over near V of |Delta(V)|, and in particular
  whenever 2^j >= 3^{A+1} 2^L; (iii) [far support, proved] far V
  exist only on cells (A, k) with |2^A - 3^k| < 3^k 2^{A-L-1}
  (near-critical cells), so F_d == 0 identically whenever no k in
  {0, ..., A} satisfies that inequality -- which holds, and
  F_d == 0 is re-verified exactly, for all A <= 12 at L = 16, both
  signs. No bound is claimed on G_d between L and the cutoff beyond
  (ii), and none on F_d when near-critical cells activate (A large
  relative to L): those two bounds are open. [map: shortcut T_d on
  Z_2; branch words are parity words]
status: proved
tier: 0
depends_on:
  - L438
  - L440
  - L268
created: 2026-07-23T23:25:00Z
updated: 2026-10-07T22:41:35Z
---

# theory/g2_divergence/zeta/L270_ef_reduction_window_landing

[[theory/g2_divergence/zeta/_index|..]]

[[theory/g2_divergence/zeta/L270_ef_reduction_window_landing/_proof|_proof]]: Proof of L270: (a) the EF reduction from the halo law -- landing
mod 2^j equals agreement length >= j, and for j >= A the prefix
is pinned, giving a partition of the survivor set; (b) the T-EF
split with the near cutoff and far support by integer size
bounds, and window atoms identified with cycle elements via the
itinerary isometry.

[[theory/g2_divergence/zeta/L270_ef_reduction_window_landing/evidence/_index|evidence/]]: Machine evidence for L270: the EF reduction checked by two
independent routes (letter-by-letter itineraries vs modular
residue-class counts) at every (d, A, j) in range, both
necessity witnesses, the exact T-EF classification with the
per-landing near cutoff and empty far support, the measured
collapse data with its pinned straggler, and a corruption probe.

***

**Significance.** This is the lane's reduction lemma: the depth-j
truncation error of the truncated explicit formula
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]]
-- the survivor count S_d(j; A, L) past the blind range -- is
EXACTLY a 2-adic window-landing count of the 2^A branch fixed
points x_d(V). Nothing analytic is lost in the reduction: all
realization content of the truncated object is carried by where the
fixed points sit mod 2^j, and the whole remaining difficulty of any
analytic program over the realization zeta of
[[theory/g2_divergence/zeta/L269_realized_zeta_atomicity/_index|L269]]
(whose dormant door prices exactly that program) becomes visible in
this one arithmetic quantity. Part (b) then makes the truncation
error a theorem with elementary explicit constants: window atoms
persist (and are exactly the realized cycle elements of period
dividing A), near fixed points die at the proved per-word cutoff
2^j <= 3 |Delta(V)| 2^L, and far fixed points are confined to the
near-critical cells of log2 3. Wherever no near-critical cell is
active (every A <= 12 at L = 16, for instance) F vanishes and only
the G transient between L and the cutoff remains; what it does NOT
give -- a sharp collapse rate for G and any F bound once
near-critical cells activate (A >> L being the regime that matters)
-- is confined to the two named open doors. The cell condition is
continued-fraction convergent territory only when A - L - 1 is
negative enough to bind (L well above A); once A - L - 1 >= 0 it
admits every k with 3^k(1 + 2^{A-L-1}) > 2^A, so in the A >> L
regime the far support carries no Diophantine restriction.

**The citable interface.** The compressed form of this page, for consumers
outside the lane: the EF truncation error at (A, L) is the window-landing count
of the branch fixed points; beyond the proved near cutoff its support is
confined to the near-critical cells |2^A - 3^k| < 3^k 2^{A-L-1}. Where that
condition binds (A - L - 1 negative enough, the convergent territory of
log2 3), a Diophantine result bounding the near-critical cell inventory converts
directly into truncation control for the realization zeta through this
interface, with no operator machinery needed to consume it; in the A >> L
regime the condition admits nearly every k and the F bound needs input beyond
the cell inventory (see the door
[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime/_index|f_bound_deep_regime]]).

**Dependencies.** The proof engine is
[[theory/g2_divergence/zeta/L438_blind_main_term/_index|L438]]'s _proof.md
(depends_on): the halo law v2(Delta(V) y - d C(V)) =
ell(W(y), V^infinity) powers every step of part (a), and the
itinerary isometry identifies window atoms with cycle elements in
(b)(i). The survivor-count conventions and the deep-range theorem
this page refines are
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]]
(depends_on: its j*(A, L) cutoff is recovered by (b)(ii) up to one
letter, and its part (c) supplies the census-certified values of
N_d^{win}). The atom lists behind those values are the census pins
of
[[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]]
(depends_on: certified to Syracuse depth r <= 26).

**Statement repair (recorded).** The T-EF display in (b) requires
j >= A alongside j > L. An earlier circulated display read "for
j > L" alone, silently assuming part (a)'s hypothesis; it is
refuted at (A, L) = (11, 7) for j in {8, 9, 10}, where the V-side
over-counts. In the regime A <= L the extra hypothesis is
automatic (j > L >= A); it bites only in the A > L corner, and the
statement above carries it explicitly. `evidence/main.py`
reproduces the refutation.

**Proved vs measured (honesty).** Parts (a) and (b)(i)-(iii) are proved for all
parameters under their stated hypotheses, by the self-contained argument in
[_proof.md](_proof.md). Two adjacent facts are NOT theorems and are kept
separate: "F_d == 0 at A <= 12, L = 16" is exact machine verification of an
emptiness condition (base-case data, never evidence toward an infinite
statement), and the observed sharp collapse of S_d(j) to N_d^{win} by j ~ A + L
is MEASURED DATA ONLY (23 of the 24 swept (d, A) pairs collapse by A + L; the
straggler (-1, 6) collapses at A + L + 2, with the exact witness pinned on the
door page and in the evidence) -- the proved cutoff (b)(ii) only reaches
j ~ L + A log2 3. The gap between them is the open door
[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse/_index|sharp_g_collapse]].

**Fence.** Nothing on this page excludes any cycle: the reduction
is an exact change of bookkeeping, and the T-EF split localizes --
it does not shrink -- the unproved content. In the scaling regime
an analytic continuation program would need (A >> L), the two open
bounds are exactly the unproved content of the lane, and the F bound
there is not a Diophantine cell-inventory question, since the cell
condition is binding only when A - L - 1 is negative enough; the machine
legs are calibration at their stated depths.

**How to verify.** [_proof.md](_proof.md): the reduction is a
four-line consequence of the halo law plus a prefix-uniqueness
partition; the T-EF bounds are integer size bounds. Machine:
`evidence/main.py` checks the reduction equality by two genuinely
independent routes (letter-by-letter itineraries on the y side,
modular residue-class counts on the V side) at every (d, A, j) in
range, reproduces both necessity witnesses, classifies every V
exactly (Fractions) and re-proves the partition, asserts the near
cutoff at every landing, verifies far-support emptiness and
F == 0, and re-measures the observed collapse as labeled data;
`--quick` ~0.2 s, full ~0.8 s (documented in the script).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L270 as the reduction step of its zeta lane: the explicit formula cut
to windows with the landing bookkeeping exact]].

**Standing.** Proved for all parameters under the stated
hypotheses by the self-contained argument in [_proof.md](_proof.md);
the F == 0 range and the collapse point are recorded as data at
their stated depths. The statement is an
expansion of the row of record: part (a) is the row (the EF
reduction); part (b) folds in the old companion truncated-EF
window-landing content -- including its j >= A display repair and
the corrected collapse data -- and this sentence declares that
fold.

Author-recorded (tier 0): the warrant on this page is the self-contained proof
in [_proof.md](_proof.md) and the machine evidence under `evidence/`; the
premises L438, L440 and L268 read tier 0 in the live ledger. This card describes
a fresh-context refutation review that matched part (a) exactly to the row of
record and audited part (b) as a faithful fold including both declared repairs
(the j >= A display repair with its (11, 7) refutation, and the collapse-data
repair pinning the (-1, 6) straggler at A + L + 2 with the witness
-179*46865 + 227 = -2^23 re-verified by hand); re-derived the proof line by line
(the dictionary, the partition, the hand witness, the window-atom/cycle
identification, the near cutoff 3|Delta|2^L, the C(V) geometric bound, and the
far-support cell derivation, with the consumed lemmas P2'/Lemma I verified at
their source in L438's _proof.md); found both evidence modes green with two
mutation probes convicting red and fast; matched both open doors to the record's
two named open bounds; and mounted an original attack the filed evidence never
runs -- a deep-corner sweep in the A > L regime with activated near-critical
cells (14 (d, L, A) triples with genuine far words, 13 slots with real far
landings), on which the full statement holds non-vacuously -- that failed to
refute the claim. The review's boundary finding is recorded honestly: at every
(A, L) the filed sweeps reach, the far-classification branch is dead code (a
near/far boundary mutant stays green), so the far branch is exercised only by
the deep-corner regime above -- and that regime is preserved runnable: the
review's harness is filed verbatim under
[[theory/g2_divergence/zeta/L270_ef_reduction_window_landing/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, closing the coverage gap. It carries no report, grade or
subject revision, so it confers no tier: no verification record of an
independent review of this claim is retained in this repository. As of
2026-09-17 the card read tier 1 on that description alone.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject date, paths
  and verdict, graded by a separate grader, with the premises L438, L440
  and L268 reading tier at least 1 at filing (all three read tier 0 in the
  live ledger). The review described in Standing left only its harness there.
- [ ]
  [[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse/_index|sharp_g_collapse]]
  -- the measured collapse at j ~ A + L vs the proved cutoff j ~ L + A log2 3:
  an equidistribution theorem with power savings.
- [ ]
  [[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime/_index|f_bound_deep_regime]]
  -- any F bound in the A >> L regime; a Diophantine convergent-gap bound
  consumed through this page's interface controls the cell inventory only
  where the cell condition binds (A - L - 1 negative enough).

**Next:**

1. [[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/f_bound_deep_regime/_index|f_bound_deep_regime]]
   -- source a convergent-gap bound on the near-critical cell inventory and
   consume it through the citable interface where the cell condition binds
   (A - L - 1 negative enough; no operator machinery needed; proving one
   in-lane would be linear-forms creep); in the A >> L regime the condition
   admits nearly every k, and the F bound there needs another input. The door names the
   in-corpus sources holding the demanded forms:
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective measure
   with its CF-denominator control]], sharpened within ladder range by
   [[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188's exactly attained
   anchor floors]].
2. [[research/g2_divergence/zeta/ef_reduction_window_landing_l270/doors/sharp_g_collapse/_index|sharp_g_collapse]]
   -- attack equidistribution of {x_d(V) mod 2^j} on A < j <= A log2 3; the
   pinned (-1, 6) straggler is the boundary datum any proof must respect.

## Research

Approaches and exploratory work concerning L270 are collected in
[[research/g2_divergence/zeta/ef_reduction_window_landing_l270/_index|its research collection]].
