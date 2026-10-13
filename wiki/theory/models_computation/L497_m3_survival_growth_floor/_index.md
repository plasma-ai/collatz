---
name: theory/models_computation/L497_m3_survival_growth_floor
desc: |
  L497 (m3 survival growth floor): certified all-k LOWER bounds on
  the never-dip survival counts -- N3(k) >= (19/10)^(k-512) and
  N5(k) >= (99/50)^(k-256) for every k >= 1, by the breakpoint
  partition of the circle (the L+1 interval blocks exactly cover
  all windows of the Sturmian driving word), shift monotonicity of
  window column sums, and one integer threshold inequality per rig.
  With L498 the m = 3 growth is pinned to [19/10, r3]. b-blind.
tags: []
sources: []
id: L497
statement: |
  Fix the T-form shortcut maps T_{m,b}(n) = n/2 for even n,
  (m n + b)/2 for odd n, at (m, b) in {(3, +1), (5, +1)}
  (equivalently b = -1: every object below is b-blind, L48).
  Survival is the coefficient-domination condition of L47: a parity
  word v_1 ... v_k in {0,1}^k with prefix ones-counts a_i survives
  through level k iff m^{a_i} > 2^i for every i <= k, and N_m(k) is
  the number of length-k survivor words -- equal, by the Terras
  bijection (L47 (iii)), to the number of never-dipped residue
  classes mod 2^k. Write theta' = log_m 2, f(j) = floor(j theta'),
  s_j = f(j) - f(j-1) in {0,1} (the driving word), and P(d) for the
  circle point {d theta'} in [0,1). Fix a window length L. Then:
  (i) for every j >= 1 the window (s_{j+1}, ..., s_{j+L}) is
  determined by P(j) via s_{j+i} = 1 iff P(j+i-1) >= P(-1), P(j)
  lies in the interior of one cell of the partition of the circle
  by the L+1 breakpoints P(0), P(-1), ..., P(-L), and the L+1
  interval blocks (one per cell) are an exact superset of the
  windows occurring anywhere in the word; (ii) with colsum_e(w) the
  number of surviving L-step extension paths from starting excess e
  over block w, colsum_e(w) <= colsum_{e+1}(w) for all e >= 0, and
  colsum_e(w) = 2^L exactly for e >= |w| (the ones-count of w);
  (iii) with B(m, L) = min over the L+1 interval blocks of
  colsum_0, N_m(k) >= B(m, L)^floor((k-1)/L) for every k >= 1, and
  the certified integer inequalities B(3, 512) * 10^512 > 19^512
  and B(5, 256) * 50^256 > 99^256 give N3(k) >= (19/10)^(k-512) and
  N5(k) >= (99/50)^(k-256) for all k >= 1, hence
  liminf_k N3(k)^(1/k) >= B(3, 512)^(1/512) > 19/10; (iv) combined
  with L498, (19/10)^(k-512) <= N3(k) <= r3^k for all k >= 1, where
  r3 = R^(1/65), R = 65^65 / (24^24 * 41^41), r3 < 1932/1000. Lower
  bound only on this row; the upper bound is L498's. No claim that
  lim N3(k)^(1/k) exists. [map: T-form shortcut; b-blind]
status: proved
tier: 1
depends_on: [L47, L48, L498]
created: 2026-07-23T17:05:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L497_m3_survival_growth_floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L497_m3_survival_growth_floor/_proof|_proof]]: Proof of L497: the word identity (jump levels = Beatty steps of
log_m 2), the breakpoint partition of the circle whose L+1
interval blocks cover every window of the driving word, shift
monotonicity of column sums by an injective path shift,
saturation at excess |w|, and the chaining step that converts the
worst-window floor B into N_m(k) >= B^floor((k-1)/L) for all k.

[[theory/models_computation/L497_m3_survival_growth_floor/evidence/_index|evidence/]]: Machine evidence for L497: the breakpoint partition and its
interval blocks rebuilt from exact integer power comparisons,
the containment sweep from the word's definition, column sums by
two independent implementations with monotonicity, saturation,
and strictness guards, both threshold inequalities in full, the
chaining instance against a brute-force-anchored local rebuild,
and mutation-falsifiability legs. Exact integer arithmetic;
quick ~0.10 s, full ~7.0 s.

***

**Significance.** The anti-descent half of the m = 3 survival
economics: the never-dip obstruction layer thins no faster than a
certified rational rate. On its own a survival LOWER bound proves no
descent; its value is the two-sided pinning it completes -- with
[[theory/models_computation/L498_m3_survival_upper_bound/_index|L498]] the
m = 3 survival growth is confined to the window [19/10, r3] with
r3 < 1932/1000, so the upper-bound analysis is certified tight to
within about 1.7 percent rather than vacuously loose. The
quantifier mechanism is the load-bearing part: the enumerated
interval blocks cover every window of the infinite aperiodic
driving word by a partition argument on the circle, so finitely
many column-sum computations yield a genuinely all-k bound.

**Conventions.** T-form shortcut map throughout; survival, the
excess vocabulary, and the never-dip class reading of N_m(k) are
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47's (the
survival cocycle, whose driving word and step matrices the window
blocks compress)]], with the driving word s_j and the
step matrices M_0 (g'(e) = g(e) + g(e-1)) and M_1
(g'(e) = g(e+1) + g(e), mass at excess 0 shed) acting on the excess
ladder from the base g_1 = [1]. b-blindness -- the identity of the
b = +1 and b = -1 counts at every level -- is
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]]; both certified
bounds hold verbatim for 3n-1 and 5n-1. No floats appear anywhere
in this folder: every circle comparison P(d) vs P(e) reduces to the
exact integer comparison of 2^{d-e} against m^{f(d)-f(e)}, with
equality impossible by parity.

**Scope.** Density side of the wall: the claim bounds how slowly
the never-dipped fraction of residue classes can decay; it says
nothing about any individual orbit, cycles, or divergence. The
m = 5 bound is the mandatory cousin-rig output of this mechanism,
not the best known m = 5 lower bound: the positive-fraction bound
N5(k) >= c 2^k of
[[theory/models_computation/L493_m5_survival_lower_bound/_index|L493]]
(rate exactly 2) is strictly stronger
asymptotically. The pair's residual gap is explicit: the certified
window [19/10, r3] has B(3, 512)^(1/512) sitting between 2^(476/512)
and 2^(477/512) (display approximation ~1.905, versus r3 ~ 1.932),
and neither endpoint is claimed to be the true rate -- no limit
existence is claimed on either row of the pair.

A separate
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|author argument identifies the entropy rate and sharp polynomial correction]].
It also proves non-C-finiteness. Those asymptotic results have author
standing; the finite, explicit inequalities on this row stand at tier 1
(see Standing) and remain useful as effective certificates.
The same research argument's
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/effective_bounds|effective refinement proves the all-length floor (193/100)^(k-23)]]
at author standing. It also supplies explicit boundary-excess mass for
the window method. These additions do not change this row's statement
or standing.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the survival-spectra lane this claim floors from
below: the anti-descent half of the m = 3 growth-window pinning]].

**How to verify.** Run `evidence/main.py` (quick ~0.10 s, full
~7.0 s): the partition and its interval blocks rebuilt from exact
integer comparisons, the containment sweep (every window of the
word regenerated from the definition found among the blocks),
column sums by two independent implementations (forward DP and
backward covector) with shift monotonicity, saturation, and
strictness guards, both threshold inequalities in full, the
chaining instance N_m(1 + L) >= B against a locally rebuilt and
brute-force-anchored survivor count, and mutation-falsifiability
legs. The all-k quantifier is carried by the proof's partition
argument, not by the finite sweep; see [_proof.md](_proof.md).

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is a
circle-partition argument plus an injective path-shifting lemma and
a chaining step, with all arithmetic reduced to integer power
comparisons. Machine evidence green in quick and full modes. Tier 1 on
the graded fresh-context refutation-charge review of the whole
statement, proof and evidence as they stood on 2026-09-18, filed under
[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/refutation_review/_index|evidence/verify/refutation_review]]:
the reviewer (fresh-context session, Claude Fable 5.1) returned
refutation-failed after re-deriving the block rule, the partition
coverage, shift monotonicity and the chaining step, rebuilding the
blocks, column sums, certificate constants and floors to k = 720 by
structurally different routes, and planting fifteen controls in copies
of the author evidence; the grader (separately spawned fresh-context
session, Claude Fable 5.1) graded the report PASS and asserted tier 1 on
the condition that L47 and L498 stand at tier 1 first. That condition is
met at this landing: L47, L48 and L498 moved to tier 1 on their own
graded records at the same subject revision, promoted in the order L47,
L48, L498, then L497, recorded here and on the record; the card asserts
no tier of its own. The tier covers the statement field, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` as they stood on
2026-09-18; on 2026-10-03 the statement field, `_proof.md` and
`evidence/main.py` were still byte-identical to that text, and
`evidence/_index.md` differed from it only by its generated `verify/`
row and `updated:` stamp. L48 stands in `depends_on` as the cited home
of b-blindness (the statement's b = -1 remark); the review classified it
as a scope remark whose content L47 (iii) already carries, so its tier
does not gate this row, and it was promoted before this row regardless.
The review's findings, none a counterexample or an unproved load-bearing
step, are recorded here and not applied to the reviewed bytes: the
proof's display conversion in (iii) is written for k >= L, the k < L
case closing by N_m(k) >= 1; the proof's interiority argument covers the
windows at j >= 1, the j = 0 window being the block of cell 0 by the
same right-continuity; `word_prefix` in `evidence/main.py` returns first
letter 1 where the statement's s_1 = 0, an index no check consumes; and
the Scope paragraph's display for B(3, 512)^(1/512) read ~1.907 and was
repaired at this filing to ~1.905 (exactly
1.905251 < B(3, 512)^(1/512) < 1.905252). That repair was made on
2026-09-18, the day of the filing, as the textual repair the grade's
condition 5 names ("~1.907" -> "~1.905" may be repaired in place, the
statement field unchanged, not required for the tier); the review read
the earlier display, which placed the value near 2^(477/512), and the
Scope paragraph lies outside the statement field, so the acceptance
stays in force. The commissioning extraction
carried, beyond the statement field and the Conventions and Scope
paragraphs, this card's Area frame, How to verify, Standing, Roadmap and
Research paragraphs; the reviewer disclosed the exposure and the grader
ruled it immaterial (committed content of the frozen page, none of whose
routes the review used) -- a defect in the commissioning extraction,
since repaired, the extraction now ending at the Conventions paragraph.
Also retained under
[[theory/models_computation/L497_m3_survival_growth_floor/evidence/verify/_index|evidence/verify]]
is the earlier second-route checker of a fresh-context refutation review
(`iv_l437.py`, its word-side DP `iv_survival.py` and the `N_counts.json`
counts) with its provenance page, which the graded review's read set
excluded: written from the statement text alone and frozen before any
author surface was opened, it rebuilt the circle-partition machinery
with its own breakpoint comparator and wrap-aware arc membership
(partition and interiority confirmed for m in {3, 5} across four window
lengths to j <= 1500, plus spot checks at the certificate lengths with
~550-bit exponent comparisons), verified colsum monotonicity and the
saturation equivalence including the strict tightness direction against
a naive path enumeration, recomputed both certificate constants B(3,512)
and B(5,256) from scratch (144- and 77-digit integers, exact match with
the page's machinery), confirmed the floors against its own DP counts to
k <= 600/700 and the backward-only consumption of L498, and
mutation-tested its own checkers -- nothing refuted; it is a leg without
a report or grade and confers no tier. No Lean declaration exists for
this claim in this tree.

## Roadmap

- [x] Proved: certified all-k floors N3(k) >= (19/10)^(k-512) and
  N5(k) >= (99/50)^(k-256), by the breakpoint partition, shift
  monotonicity, and one integer threshold inequality per rig; with L498
  the m = 3 survival growth is pinned to [19/10, r3].
- [x] An earlier fresh-context refutation review, described under
  Standing, rebuilt the circle-partition machinery from the statement
  text, recomputed both certificate constants from scratch, and confirmed
  the floors against its own DP counts -- nothing refuted; its checker is
  retained runnable under `evidence/verify/`, without a report or grade.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject by date and paths, the fresh-context reviewer's report
  with its restatement, its attacks and verdict refutation-failed, its
  runnable legs, fifteen planted controls and three equivalent-edit
  probes, and the grade by a grader distinct from author and reviewer,
  PASS with tier 1 asserted on the condition that L47 and L498 stand at
  tier 1 first, met at this landing in the order L47, L48, L498, L497.
- [x] Evidence green in quick and full modes.
- [x] The port of the m = 5 positive-fraction mechanism is refuted --
  [[research/models_computation/m3_survival_growth_floor_l497/doors/port_the_death_ledger/_index|port_the_death_ledger]]
  (walled; the brick is L498's theorem).
- [ ] Improve the explicit finite-window lower certificate above 19/10 --
  [[research/models_computation/m3_survival_growth_floor_l497/doors/beat_the_worst_window/_index|beat_the_worst_window]]
  (the asymptotic rate is separately identified at author standing;
  finite certificates remain bounded by the inherited upper rate r3).

**Next:**

1. Longer windows (the door's route 1): reuse the proved mechanism and
   certify any proposed improvement by its actual integer inequality.
2. Frequency-weight the blocks with certified rational cell-length
   bounds via three-distance structure (route 2) -- the honest form of
   the ergodic-frequency gain; the door names the in-tree certified CF
   ladder and zero-window data
   ([[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441]])
   this route would consume, and the deeper certified beta ladder --
   [[theory/g0_cycles/L188_ostrowski_anchor_dichotomy/_index|L188's 202-term
   ladder of log2 3, whose exact convergent-error enclosures mirror
   elementarily to the slope theta' = log_3 2]].

## Research

Approaches and exploratory work concerning L497 are collected in
[[research/models_computation/m3_survival_growth_floor_l497/_index|its research collection]].
