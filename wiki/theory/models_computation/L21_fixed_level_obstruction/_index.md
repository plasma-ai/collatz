---
name: theory/models_computation/L21_fixed_level_obstruction
desc: |
  L21 (fixed-level obstruction, exact): for the shortcut map T,
  never-dipped residue classes mod 2^k are nonempty at every level
  k (all-ones class witness; exact DP counts to k = 40,
  N3(40) = 6,402,835,000), first dips occur exactly at the Beatty
  levels floor(a log2 3) + 1, and a dipped class certifies descent
  only for members above an explicit threshold — n = 1 realizes the
  obstruction. Proved; map: shortcut T at (3, +1).
tags: []
sources: []
id: L21
statement: |
  Fix the shortcut map T on Z_{>=1}: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n, with prefix data (a_j, rho_j) after j steps
  (a_j odd steps, T^j(n) = (3^{a_j} n + rho_j)/2^j). Call a residue
  class s mod 2^k never-dipped at level k if its parity word keeps
  3^{a_j} > 2^j for every j <= k (equivalently chi(n) > k for every
  member n, chi the coefficient stopping time). THEOREM: (i) for
  every k >= 1 the set S_k of never-dipped classes is nonempty —
  the all-ones class s = 2^k - 1 has a_j = j and 3^j > 2^j — so no
  fixed level k certifies descent for all classes; the exact counts
  N3(k) = |S_k| are computed by dynamic programming for k <= 40,
  with N3(20) = 27,328 (fraction of the 2^20 classes exactly
  truncated 0.02606201) and N3(40) = 6,402,835,000 (fraction
  truncated 0.00582334). (ii) A class surviving through level j - 1
  can first dip at level j only by appending parity 0, and only
  when 2^{j-1} <= 3^a < 2^j for the then-unique a; the equality
  case 2^{j-1} = 3^a occurs exactly at (a, j) = (0, 1). Hence first
  dips occur exactly at the Beatty levels
  j in {floor(a log2 3) + 1 : a >= 0} = {1, 2, 4, 5, 7, 8, 10, 12,
  13, 15, 16, 18, 20, 21, 23, 24, 26, 27, 29, ...}. (iii) A class
  first-dipping at level j with data (a_p, rho_p) and
  d_p = 2^j - 3^{a_p} > 0 certifies descent at j only for members
  n >= N_p = floor(rho_p / d_p) + 1; n = 1 realizes the
  obstruction: its class (1 mod 4, first dip j = 2, d = 1, rho = 1)
  has n d = rho exactly at n = 1. Scope: step data (3, +1); the
  survivor DP depends only on the multiplier, never on the additive
  constant. The density-1 complement (N3(k)/2^k -> 0) is classical
  (Terras 1976), cited as context, not asserted here. [map:
  shortcut T]
status: proved
tier: 1
depends_on: [L20]
created: 2026-07-23T16:45:00Z
updated: 2026-10-31T20:25:08Z
---

# theory/models_computation/L21_fixed_level_obstruction

[[theory/models_computation/_index|..]]

[[theory/models_computation/L21_fixed_level_obstruction/_proof|_proof]]: Proof of L21 (fixed-level obstruction, exact): the all-ones
witness and the survivor DP with its prefix-monotone invariant
for the exact counts, the two-line exact-integer dip law forcing
first descents onto the Beatty levels (with the j = 1 equality
case handled), and the threshold form N_p = floor(rho_p/d_p) + 1
with n = 1 as the realized obstruction.

[[theory/models_computation/L21_fixed_level_obstruction/evidence/_index|evidence/]]: Machine evidence for L21: the survivor DP recomputed from
scratch with exact count anchors and truncated fractions,
witness-first nonemptiness at every level, the dip law verified
structurally (append-1 never dips; realized levels equal the
Beatty set), an independent first-dip census, the threshold
audit at straddling members, and mutation probes. Exact
integers; quick ~0.07 s, full ~0.1 s.

***

**Significance.** The exact form of the classical coefficient-stopping wall:
per-class descent certificates at any fixed 2-adic level k must leave a nonempty
set of classes entirely uncovered — at every k, forever — and cover the dipped
classes only above explicit member thresholds. This is the theorem-grade reason
no fixed-level certificate layer over the
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]] descent automata can
close descent for all n: the obstruction is not an artifact of any particular
construction but an exact property of the survivor tree. Part (ii), Terras's
dip law in exact-integer form (see Literature below), pins where descent can
begin at all — only at Beatty levels floor(a log2 3) + 1, the levels where a
power of 3 falls inside a dyadic octave — and part (iii), his threshold form
with explicit integer thresholds, quantifies the residual per-class gap,
realized already by n = 1. The counts N3(k), exact
through k = 40, are calibration data for the survivor-growth bounds of the
sibling cluster (L497's all-k floor and L498's all-k upper bound);
the density-1 complement itself is Terras 1976, cited as context and
deliberately not re-derived on this page (see the
[[research/models_computation/fixed_level_obstruction_l21/doors/survivor_density/_index|survivor_density]]
door).

**Literature.** Attribution only: the proof re-derives every fact it uses and
consumes nothing from the source.
[[../library/terras_1976_stopping_time_problem/_index|Terras 1976 holds the dip
law, the survivor recursion and the threshold form that this page restates in
exact integers]]. Clause (ii)'s level set is his Theorem 2.1 in its interval
form ((a) iff (b), pp. 247-248): a first dip appends 0, the ones-count is the
integer in [(j - 1) log_3 2, j log_3 2], and his proof's word of that many 1s
followed by 0s realizes the level. His Table B lists the levels through 111,
and his Corollary 2.5 gives the same set from a greedy sequence. The proof's
Step 1 survivor DP is his modified binomial recursion (Theorem 1.14 with
Corollary 1.16), whose Table A values 2F(k) agree, to the printed digits, with
2 N3(k - 1)/2^(k - 1) at k = 10, 20, 30 and 40. The threshold form in (iii) is
his Proposition 1.7, with Theorem 1.9 for the eventual threshold. He also
records tau(1) = 2 with chi(1) infinite (pp. 241 and 248), which is the n = 1
obstruction in his notation, and the density-1 complement is his Theorem 1.17.
This page's own content is three things: the exact integer counts N3(k) for
k <= 40; the exact-integer dip law with its j = 1 equality case (his printed
form (c) of Theorem 2.1 is strict and fails at k = 1, where 3^0 = 2^0); and
the explicit threshold N_p = floor(rho_p/d_p) + 1, with the tight data
d = rho = 1 at n = 1. The credited statements are claims checked on the Terras
card; their proofs are not verified there.

**Conventions.** Map convention: shortcut T at step data (3, +1);
sigma(1) is undefined. Class and word data are read in the cluster
convention pinned on
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]]
(LSB-first canonical base-2; classes s mod 2^k correspond to
length-k parity words by the Terras bijection). All inequalities in
the statement and proof are exact integer comparisons; no floating
point appears anywhere (Beatty levels are computed as
bit_length(3^a), the integer form of floor(a log2 3) + 1).

**Scope.** Fixed finite levels only: nothing here bears on the Collatz
conjecture itself. The statement asserts exact counts to k = 40 as counts to
k = 40 — no asymptotic claim is made. Survival depends only on the multiplier m,
never on the additive constant b, so the (3, +1) and (3, -1) survivor counts
coincide by construction; the multiplier-5 cousin anchors N5(20) and N5(40) are
checked as contrast data by the evidence, and the asymptotic claim attaches in a
sibling cluster — L493's all-k floor N5(k)/2^k >= c5 > 0 and L492's assembled
3-vs-5 contrast (see the
[[research/models_computation/fixed_level_obstruction_l21/doors/cousin_survivor_contrast/_index|cousin_survivor_contrast]]
door).

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the fixed-level wall this claim makes exact: the
theorem-grade reason no fixed-level certificate layer in the area
closes descent for all n]].

**How to verify.** `python3 evidence/main.py` (full: about 0.1 s) or
`python3 evidence/main.py --quick` (about 0.07 s). The evidence
recomputes the survivor DP from scratch (independent of any
committed table), checks the count anchors and exact truncated
fractions, verifies nonemptiness witness-first at every level,
re-proves the dip mechanism structurally (appending 1 never dips;
realized first-dip levels equal the Beatty set exactly), audits the
threshold form on every first-dip class in range against the exact
orbit value, and runs mutation-falsifiability probes. Exact integer
arithmetic throughout.

**Standing.** Proved at tier 1 (see [_proof.md](_proof.md)); the proof is
self-contained given the threshold form of one descent event, which is
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]]'s machine-verified
step. Machine evidence green in quick and full modes: DP anchors and fractions,
nonemptiness at every k <= 40, append-1-never-dips with zero exceptions across
all survivor states, realized dip levels exactly the Beatty set, per-class
threshold audit against exact orbit values, the n = 1 tight-point data, and
mutation probes (a parent-level survival test and a shifted Beatty law are both
caught). The whole statement survived an independent fresh-context
refutation-charge review as of 2026-09-18 (reviewer: a fresh-context
reviewer, Claude Fable 5.1; verdict **refutation-failed**), graded **PASS** by a
separate fresh-context grader (Claude Fable 5.1), distinct from
author and reviewer; the record is retained under
[[theory/models_computation/L21_fixed_level_obstruction/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, the legs with their rerun lines and the dependency
reading. The review restated all three clauses with their quantifiers, ran
thirteen attacks, re-derived by hand the dip law with its b = 1 and equality
cases, the threshold form and the realization of every Beatty level, reran
the author evidence in both modes (14 and 17 checks, exit 0), and rebuilt the
claim by routes sharing no primitive with this page: N3(k) for every k <= 20
by orbit enumeration under the actual map T with no parity-word DP, N3(k) to
k = 40 by a backward memoized recursion on the `bit_length` primitive, and
the partition identity 2^k = N3(k) + sum_j FD(j) 2^{k-j} to k = 40, all
agreeing on 27,328 and 6,402,835,000 and on both exact truncations; the dip
law exhaustive over states to j = 400 and the general realization witness to
a = 3000; the threshold form on every first-dip class to j = 14 (142 classes)
with T^j(n) computed by iterating the map, n = 1 the only tight member found;
the Terras bijection at k = 20 under (3, +1) and at k = 16 under (3, -1); the
(3, +1) and (3, -1) never-dipped counts at k = 16, which coincide (2114) while
no residue mod 2^16 is never-dipped under both; and ten planted controls on the
author harness. The grader reran the author evidence, the reviewer's legs and
the planted controls, and checked the claim by its own pure-Python script
iterating T: a brute-force census over all 2^k classes for every k <= 14 against
the recursion, the dip law to j = 300, the witness to a = 1500 and the threshold
form on all 57 first-dip classes to j = 12. Six findings, none a counterexample
or an unproved load-bearing step: the never-dipped definition "for every j <= k"
literally admits j = 0, where 1 > 1 fails, while the statement's own gloss
chi(n) > k, the proof's Step 1 and the evidence's DP all fix the reading
1 <= j <= k, under which every clause holds (F1, wording); the proof page argued
the realization direction of "exactly" in (ii) only "in the computed range" (F2,
closed by the general witness now on the page); the evidence's straddle leg
fixes N_p only to within the class spacing 2^j, a +1 shift of the threshold
passing all 791 classes to j = 16 because N_p is never itself a member, the
exact formula resting on the re-derived algebra (F3); two harness legs are
arithmetic identities no DP state can falsify (F4); L20 is the one consumed
premise, definitional plus a one-line algebraic consequence, both re-derived,
and L22, L492 and L493 are context only (F5); and the evidence index's `main.py`
row carries no description (F6). The grade's PASS is the tier-1 acceptance: this
card cites the grade (`grade.md`) and the report (`report.md`) and asserts no
tier of its own. Per the grade's first condition the current text of
[_proof.md](_proof.md) differs from the reviewed text as of 2026-09-18 by
exactly one addition: the parenthesis closing Step 2 ("the dipping a exists and
the survivor count f_{j-1}(a) at that a is positive in the computed range") is
replaced by the general realization witness 1^a 0^{j-1-a} with
j = bit_length(3^a), valid for every a >= 0, which the report supplied and the
grade re-derived; the statement field, the Conventions and Scope paragraphs,
`evidence/_index.md` less its generated `verify/` row and `updated:` stamp, and
`evidence/main.py` are the reviewed bytes
(since that date this folder has changed only in that addition and the
`updated:` stamp of `_proof.md`, this card's tier line, `updated:` stamp and
body, the `verify/` row and `updated:` stamp of `evidence/_index.md`, the
added `verify/` pages and record, and one wording repair in the Scope
paragraph: it said the counts N5(k) are recorded as contrast data in the
evidence output, where the evidence checks only the anchors N5(20) and N5(40);
the repair names those anchors and leaves the acceptance in force). The
wording repairs the review recommends are not made here. F1's repair at the
proof's opening definition ("for every 1 <= j <= k" in [_proof.md](_proof.md))
and the F6 description of the `main.py` row are corrections to reviewed bytes
outside the `statement:` field, which the grade's first condition names; each
is to be disclosed on this line when made and leaves the acceptance in force.
The same F1 wording in the `statement:` field would make the repaired
statement a new frozen subject: the record warrants no tier for it, and the
card would stay author-recorded, disclosing the repair and the grade's
condition, until a fresh blind review of the repaired statement. Until then
the frozen statement stands under the operative reading 1 <= j <= k that the
grade ruled. Dependency reading:
`depends_on: [L20]`; L20 read proved, tier 1, no stale mark as of 2026-09-18 and
reads the same in the live ledger at this filing; the proof takes from L20 the
Terras bijection (definitional) and the threshold form n d_p > rho_p (a one-line
consequence of the affine identity), both re-derived in the report and by the
grader, so the acceptance holds under either classification of that citation. No
excluded material reached the reviewer; the grade records no exposure. A
refutation program against the dip law and the count table is recorded walled at
the
[[research/models_computation/fixed_level_obstruction_l21/doors/refute_beatty_dip_law/_index|refute_beatty_dip_law]]
door. The [[../library/dynamics_symbolic|symbolic shelf's Ostrowski-automata
cards name this page's Beatty dip law as the substrate they would ground]] —
a prospective hook through
[[research/models_computation/congruence_covering_partition_l68/doors/ndk_growth_law/_index|L68's
ndk_growth_law door, which this dip law feeds]], not grounding consumed by this
proof. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved on [_proof.md](_proof.md): all-ones witness and survivor
  DP for the exact counts to k = 40, the two-line exact-integer dip
  law pinning first dips to the Beatty levels, and the threshold form
  with n = 1 as the realized obstruction.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` — the subject by
  date and paths, the fresh-context reviewer's report with its
  restatement, attacks and verdict refutation-failed, the reviewer's legs and
  planted controls with recorded outputs, the grader's check, and the grade
  PASS by a grader distinct from author and reviewer.
- [ ] The review's recommended wording repairs: the never-dipped definition
  should read "for every 1 <= j <= k" at the proof's opening definition (F1),
  and the evidence index's `main.py` row should carry a description (F6),
  each an edit to a reviewed byte outside the `statement:` field, to be
  disclosed on the standing line when made. The same F1 wording in the
  statement field refreezes the statement and needs its own review. None
  affects the verdict.
- [x] Machine evidence green in both modes with mutation probes; refutation
  program walled at
  [[research/models_computation/fixed_level_obstruction_l21/doors/refute_beatty_dip_law/_index|refute_beatty_dip_law]].
- [ ] Survivor density (N3(k)/2^k -> 0) cited here as classical, not
  derived on this page; the sibling claim L498 derives it in-corpus with
  an explicit geometric rate (N3(k)^65 <= R^k, R < 2^65), and the door
  keeps only its own ballot-refinement proof shape:
  [[research/models_computation/fixed_level_obstruction_l21/doors/survivor_density/_index|survivor_density]].
- [x] Multiplier-5 contrast recorded as data, its asymptotic claim
  proved in the sibling cluster (L493's all-k floor, L492's
  assembled contrast):
  [[research/models_computation/fixed_level_obstruction_l21/doors/cousin_survivor_contrast/_index|cousin_survivor_contrast]].
- [ ] No Lean declaration exists for this claim in this tree.

**Next:**
1. Open the survivor_density door's remaining target: a self-contained
   ballot-refinement proof of the decay N3(k)/2^k -> 0 with an explicit
   rate, calibrated against the exact counts to k = 40 (an explicit
   geometric rate is already L498's all-k bound; the door sketches the
   large-deviation / ballot-refinement shape).

## Research

Approaches and exploratory work concerning L21 are collected in
[[research/models_computation/fixed_level_obstruction_l21/_index|its research collection]].
