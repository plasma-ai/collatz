# First-cycle adversarial verification: corridor packages

**Outcome: Disproved.**  Both pinned lots are **refuted-as-stated** on their
artifact/claim surfaces.  The mathematical constructions and their named
analytic conclusions survived; the refutations are false reproducibility and
evidence-gating claims, plus an overbroad consequence in Lot 2.  Surviving
fragments are itemized below and are not promoted by this report.

## Frozen vehicle and artifact

- Verify vehicle: `main.collatz.verify_corridor_packages` (non-author,
  fresh-context verify steward).
- Branch: `main.collatz.verify_corridor_packages`.
- Parent branch: `main.collatz`.
- Pinned commit: `009a3af42b189bd38eb6cf0a99a102c5c69b9313`.
- Frozen claim page (both lots):
  `math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/_index.md`.
- Frozen evidence tree read in full:
  `math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/`,
  comprising `_index.md`, `main.py`, `deep_checks.py`,
  `full_entropy_tools.py`, `full_shift_check.py`,
  `named_exclusion_driver.py`, and `named_exclusion_report.json`.
- Frozen row context: `math/lemmas.md`.  There is no separate proof page; the
  analytic arguments are sections of the lead page.
- Every frozen byte above was extracted with `git archive` from the pin into
  node-local scratch.  No claim or evidence byte was read from a working-tree
  copy.

## Independence

The four isolation results, read from command output, were:

1. `git status --porcelain=v1 --untracked-files=no` printed nothing;
   `git rev-parse -q --verify MERGE_HEAD` printed nothing; and
   `git log --merges --format=%H main.collatz..HEAD` printed nothing.  Thus the
   tracked worktree was committed-clean, no merge was in progress, and this
   branch carried no merge commit beyond its parent.
2. `git merge-base HEAD main.collatz` printed
   `009a3af42b189bd38eb6cf0a99a102c5c69b9313`, equal to the first-iteration
   baseline.
3. `git rev-parse 009a3af42b189bd38eb6cf0a99a102c5c69b9313^{commit}` printed
   `009a3af42b189bd38eb6cf0a99a102c5c69b9313`.
4. `git archive 009a3af42b189bd38eb6cf0a99a102c5c69b9313 -- math/lemmas.md | tar -tf -`
   printed `math/` and `math/lemmas.md`; the complete extracted inventory was
   exactly the frozen row file, lead page, and seven evidence files listed in
   the header.

`fractal radio subs` printed only its header
`sub_id,node,target,channel,created_at`: the subscription table was empty.
The radio-first inbox listing printed `0 unread (0 total; --all shows
everything)` and `[]`; no UUID arrived, and no inbox body was opened.  The
initial two auto-wired parent subscriptions had been removed by PREPARE before
any feed read, as recorded in `memory/isolation.md`.

## Lot 1 — full_entropy_corridor: w_FE floor package

### (a) Restatement

The pinned tier-0 lead presents the following package as **candidate proofs
awaiting independent adversarial audit**.  For every plateau `q>=1`, put
`d_q=6q+24`, enumerate all `u in {0,1}^q`, and append

`1^{d_q} 0 phi(u 0^{m_i-q})`, with `phi(0)=100`, `phi(1)=010`,

where `m_i` is the largest nonnegative integer satisfying the displayed exact
power comparison.  The claim includes existence (`m_i>=2q+9`), the boundary
band `1<=P_{N_i}<8/3`, and both strict cell-count bounds.

For every block, with current depth `d`, next depth `d'`, and cell count `m`,
the page claims the exact anchor drop
`delta_i=5d+2+6m-3d'>0`, every gap score is strictly below the next anchor,
and the pd set is exactly the anchor offsets `j` with `0<=j<d` and
`5j<=delta_i`.  Pd times are infinite, and for every depth bound `V` there is
an index after which **every** pd time has depth greater than `V`; this is the
strong, non-vacuous H1 quantifier, not merely an unbounded subsequence.

The same word is claimed to satisfy DIV*: `P_N>=1` at every position, one
deposit greater than `1/8` occurs per block, and therefore
`P_N(1+S_N)->infinity`.  Its factor complexity obeys
`p_w(K)>=2^{floor(K/3)}` for every integer `K>=3`.  Universally in `N`,
`H_w^*(N)<=2^16(N+2)^{23/5}`.  Universally in `K>=1`, every length-`K` factor
first starts before plateau `2K`, hence
`R_w(K)<=E_{2K}<288 K 4^K`.  Consequently, separately for every fixed real
`A>=0`,

`K^A log2(H_w^*(R_w(K)+K))/p_w(K) -> 0`.

All claims are positional: no positive-integer realizer and no L527, L529,
TIF*, or Collatz consequence is asserted.  The final retained fragment is a
**conditional candidate corollary (tier 0, own chain)**: conditional on the
two constructions and their bounds, `nu(w_FE)` and `nu(w_FS)` are not
nonnegative integers.  It is explicitly a consistency result, not an
enemy-class reduction.

The finite tables are **Computational evidence** only at their printed ranges:
plateau 9 for `main.py`, complete plateau 12 plus one witness block for
`deep_checks.py`, and the eight named lower-bound rows for the exclusion
driver.  The literature paragraph is a **Partial result**: it identifies the
shared internal mechanism and says novelty is owed, never established.

### (b) Checklist verdicts

1. **Almost all upgraded to all — not applicable.**  No almost-everywhere
   theorem is invoked; the universal block and factor claims are proved from
   the construction.
2. **Termination-presupposing induction — passes.**  Induction only maintains
   a boundary band across finite block prefixes.  Existence of each next block
   follows from the exact maximal `m_i` formula and its lower bound, not from
   Collatz termination.
3. **Heuristics or averaging presented as proof — passes.**  The analytic
   claims reduce to strict integer-power inequalities; finite tables are
   labeled computational evidence.
4. **Circular use of a Collatz-equivalent statement — passes.**  L527/L529 and
   TIF* are targets or scope fences only.  No no-divergence or integrality
   theorem is assumed.
5. **Exceptional sets dropped from density — not applicable.**  DIV* uses one
   explicit deposit in every block; there is no density-exception argument.
6. **2-adic shift/integer misuse — passes for the mathematical fragment.**  The
   main result is explicitly positional.  The conditional corollary uses only
   the compatible prefix residues and the elementary integer realization
   implication, with integrality itself denied rather than inferred.
7. **Finite verification overreach — passes in the page.**  Every measured
   range is fenced and the cap is derived analytically.  No finite table is
   used to establish the infinite quantifiers.
8. **Relaxed/averaged dynamics substituted for an orbit — not applicable.**
   No actual positive orbit is asserted.
9. **Model-class transport instead of entailment — not applicable.**  The word
   construction is direct and makes no certificate-class classification.
10. **Finite instances asserted uniform — passes.**  Uniformity in `q`, `K`,
    and fixed `A` follows from displayed inequalities.  The constants do not
    depend on an unmentioned sampled parameter.
11. **Consequence sentences — mathematical consequences pass.**  The entropy,
    stabilization, cap, positional-only, and conditional-exclusion readings
    follow with their stated fences.  Comparative strata prose is context, not
    a premise of the construction.
12. **Sequence quantifiers/inventory bounds — passes.**  The inventories are
    all blocks on plateaus `q>=1`, all factors of a stated length, and all pd
    positions; the eventual H1 bound covers every late pd position.
13. **Reproducibility notes — refuted.**  The frozen `main.py:4-5` instructs
    `python3 construction_check.py`, but no such file exists; the filename
    rerun exited 2 with “can't open file”.  The actual leg is `main.py`.
    Moreover `named_exclusion_driver.py:4-5,83-85` and its generated JSON
    claim that the universal proof is in `NAMED_EXCLUSIONS.md`, which is absent
    from the frozen artifact; the proof is instead a section of `_index.md`.
    The JSON's unconditional-looking verdict also exceeds its own explicitly
    finite scope.  These are false pinned claim surfaces.
14. **Verdict-word ambiguity — passes here.**  This report uses only the full
    words `refuted-as-stated` and `refutation-failed` where applicable.
15. **Certified-bracket loud failure — not applicable.**  No capped enclosure
    routine carries the Lot-1 analytic verdict.
16. **Harness leg without a failing input — passes.**  The independent leg's
    `--m-shift=1` input exits 1 at exact boundary tuple
    `('boundary-band',1,0,67,12)`.
17. **Generalize every catch — executed.**  The false-filename and evidence-
    wording genre was queried against Lot 2 and found there independently.

The neighbouring deduplication rule is not applicable: no orbit ensemble or
significance test occurs.  The evidence-tests-its-own-clauses discipline is
addressed in the attacks below; the analytic claims have independent exact
legs, but the frozen documentation claims require repair.

### (c) Weakest steps re-derived

**Whole-future pd check (8).**  At a gap position `n_i+d+s`, direct subtraction
from the next anchor score gives

`a(n_i+d+s)-a(n_{i+1})=3v-2s-3d'+2+6m`.

For `s=0`, `v=0`; for `s>=1`, the equal-composition cells have isolated ones,
so `v<=1`.  With `m<5d/12+1` and `d'>=d`, the two cases are respectively
strictly below `8-d/2` and `9-d/2`, hence negative for `d>=30`.  Anchor scores
drop by `delta_i>0`; therefore the next anchor dominates its gap and every
later anchor/gap.  Inside the present anchor the score drops by exactly `5j`,
which yields precisely `5j<=delta_i`.  This closes the unexamined-future gap.

**Stabilization and (14).**  For `q>2K`, anchor and cell zones both exceed
`K`, so a `K`-window lies in one zone or crosses exactly one external
interface.  A cell-aligned window reads at most `ceil((K+2)/3)<=K` controls.
Plateau `2K` enumerates every `2K`-bit head and has more than `K` zero cells in
its tail, realizing every local datum, including the last-block and
head/tail-seam cases.  Hence all first starts precede `E_{2K}`.  Since a
plateau-`q` block has length less than `72(q+1)` and
`sum_{q<=Q}(q+1)2^q=Q2^{Q+1}`,

`R_w(K)<=E_{2K}<72(2K)2^{2K+1}=288K4^K`.

**Conditional integer exclusion.**  At a realized anchor of depth `d`, the
positive state is at least `2^d-1`.  From
`x_N=P_N(m+S_N)<=mP_N(1+S_N)` one gets
`m>=(2^d-1)/xhat_N`.  The hypotheses `P_j>=1`, `P_N<B` give
`xhat_N<B(1+N/3)`, and `N<144q2^q`, `d=6q+24` make the lower bound tend to
infinity.  No fixed integer can realize the word.

### (d) Strongest attack

The successful attack was the reproducibility-note mutation above.  Exact
rerun of the actual frozen legs nevertheless produced:

```text
main.py:
PASS word_length=164124 blocks=1023 pd_positions=66318 anchor_D3=1022
CHECKS=12 FAILURES=0

deep_checks.py 12:
word_length=1642606 blocks=8191 E_Q={1: 131, 2: 450, 3: 1193, 4: 2895, 5: 6731, 6: 15261, 7: 34043, 8: 75045, 9: 163937, 10: 355479, 11: 766094, 12: 1642377}
PASS eq(3) band 1<=P<8/3 at every boundary through plateau 12
PASS eq(9) pd set == direct suffix-max pd set (plateaus 1..12)
PASS eq(10) min pd depth per plateau > (3q+4)/5 and nondecreasing
PASS phi-injection p_w(3q) >= 2^q for q=1..12
PASS stabilization: zero length-K factors first appear at or after E_{2K}
PASS eq(14) R_w(K) < 288 K 4^K
PASS eq(13) E_Q < 72 Q 2^{Q+1}
PASS seam census: no factor from a plateau's LAST block is new after E_{2K}
PASS baseline mutation harness is clean
PASS MUTATION cell composition broken -> a named check fails
PASS MUTATION frozen anchor depth -> H1 depth divergence fails
PASS MUTATION non-maximal cell count -> boundary band fails
PASS MUTATION over-greedy cell count -> boundary band fails
PASS MUTATION shallow anchors -> a named check fails
CHECKS=14 FAILURES=0

named_exclusion_driver.py:
PASS named_exclusion_driver families=2 depth_mutations=1 CHECKS=4 FAILURES=0
```

The regenerated exclusion JSON was byte-equal to the pinned JSON.
`full_entropy_tools.py` is an imported library with no standalone entry point;
it was exercised by `main.py`, so a separate driver run is not applicable.

Exact commands from the repository root were:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python \
  .fractal/main.collatz.verify_corridor_packages/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/main.py \
  .fractal/main.collatz.verify_corridor_packages/tmp/execute/artifact_runs/main
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python \
  .fractal/main.collatz.verify_corridor_packages/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/deep_checks.py \
  12 .fractal/main.collatz.verify_corridor_packages/tmp/execute/artifact_runs/deep_checks_report.json
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python \
  .fractal/main.collatz.verify_corridor_packages/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/named_exclusion_driver.py \
  .fractal/main.collatz.verify_corridor_packages/tmp/execute/artifact_runs/named_exclusion_report.json
```

The structurally disjoint reproduction is preserved at
`harness/lot1/verify_lot1.py`.  The author increments `m` until failure and
uses a reverse suffix maximum; this leg uses monotone binary search and a new
quadratic forward scan for every pd position.  Rerun:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python \
  .fractal/main.collatz.verify_corridor_packages/harness/lot1/verify_lot1.py
```

It printed:

```text
PASS lot1_disjoint seed=5271061 word_length=355681 blocks=2047 quadratic_pd_positions=1160 pd_horizon=2895 gap_positions=1587 interface_checks=400
INJECTION_COUNTS=(2, 4, 8, 16, 32, 64, 128, 256, 512, 1024)
STABILIZATION_ROWS=((1, 2, 31, 450), (2, 4, 33, 2895), (3, 8, 249, 15261), (4, 13, 249, 75045), (5, 18, 249, 355479))
HEIGHT_HORIZON=15261 COMPLETED_BLOCKS=126
EXCLUSION_ROWS=((3, 30), (5, 39), (9, 58), (17, 97), (33, 176), (65, 335), (129, 654))
CHECKS=9 FAILURES=0
```

Scratch source mutations independently made all Lot-1 executable checks go
red: the `main.py` factor expectation failed at `q=1`; collapsing the two code
cells made `deep_checks.py` print `FAIL phi-injection`; changing the exclusion
depth to `q+24` failed its strict-growth assertion.  The checker-term audit
found no `n_i>p` early break: all relevant block gaps, including the block
containing a hostile position, are scanned.

Repair shape: change `main.py:5` to `python3 main.py`; point the exclusion
driver and JSON to `_index.md`'s named section (or add the file actually named),
and replace the generated unconditional verdict by a finite-audit statement
conditional on the analytic premises.  `deep_checks.py:5-9` should also say
“through `max_q` plus one witness block”; its pinned `max_q=12` run does not
perform the q=13 injection advertised in that docstring.

Citation shape is faithful: the page attributes the mechanism internally and
says the full-exponential novelty sweep is owed.  It asserts no novelty and
uses no Terras/Everett, Besicovitch–Eggleston, or Dubickas theorem in this lot.

### (e) Dependency check

At verdict filing, `git show main.collatz:math/lemmas.md` printed L260/L261 as
proved tier 2, L527/L528/L529 as open with no tier, and L601 as proved tier 0.
L527/L529 are identification targets, not premises.  L601 supplies quoted
definitions (`P`, `S`, `DIV*`, `nu`) and vocabulary; the run identity and
prefix-realization step were independently derived above.  Neither this lot nor
its conditional exclusion consumes L601's L527/TIF* equivalence theorem.
Accordingly no tier-0 theorem is load-bearing under the charter's definitional-
material reading.  The internal strata references are comparative context and
are not premises of the `w_FE` construction.

### Independence

The global Independence section applies verbatim.  No Lot-1 artifact was read
before archive extraction, no inbox body was consumed, and no author audit or
grading record was read.

### Verdict

**refuted-as-stated.**  The frozen mathematical `w_FE` construction, exact pd
description, DIV*/entropy/height/stabilization/cap conclusions, and conditional
integer-exclusion corollary all survived the independent proof and computation.
The package nevertheless falls as pinned because its executable artifact makes
false reproducibility/proof-location claims.  This verdict does not demote the
surviving fragments to false; it requires the documentation/output repairs
above and a fresh whole-package pass.

## Lot 2 — full_entropy_corridor: w_FS ceiling

### (a) Restatement

The pinned tier-0 lead presents as a **candidate proof awaiting independent
adversarial audit** an explicit word `w_FS`.  On plateau `q>=1`, it enumerates
every raw gadget `u in {0,1}^q` in lexicographic order and appends
`1^{6q+24} 0 u 0^{z(u)}`, where `z(u)>=1` is the largest integer keeping the
block-end ratio at least one.  Every block start is claimed to satisfy
`1<=P<2`, and `P>=1` is claimed at every position.

For every block, with gap length `g`, the same pd grammar is claimed:
`delta=5d+2g-3d'>0`; every gap position lies strictly below the next anchor;
pd positions are exactly anchor offsets `5j<=delta`; and for every depth bound
`V`, all sufficiently late pd positions have depth greater than `V`, with the
uniform plateau floor `(38q+206)/25`.  Pd times are infinite.  One deposit
greater than `1/6` per block proves DIV*.

For every integer `K>=1`, every binary `K`-word occurs as the raw gadget on
plateau `K`, so `p_w(K)=2^K`.  Universally in `N`,
`H_w^*(N)<=2^16(N+2)^6`; universally in `K`,
`R_w(K)<(23K+80)2^K`; and separately for every fixed `A>=0`,
`K^A log2(H_w^*(R_w(K)+K))/2^K -> 0`.  The single-word topological entropy is
therefore exactly one.  The result is positional only and asserts no integral
realizer or Collatz consequence.  The final conditional candidate corollary
also excludes `nu(w_FS)` from the nonnegative integers, conditional on these
construction bounds.

The page further says that the full factor language makes `w_FS`
indistinguishable from the free shift to “appearance structure” and “factor
statistics of any kind”, and that no float decides any evidence verdict.  These
are claim surfaces and are part of the pinned lot.  The finite driver tables are
**Computational evidence** only through the stated plateau and factor caps;
disjunctivity is identified as standard prior art, while novelty of the joint
construction is explicitly owed rather than asserted.

### (b) Checklist verdicts

1. **Almost all upgraded to all — not applicable.**  Full language and H1 are
   derived for every stated `K` and every late pd position.
2. **Termination-presupposing induction — passes.**  The block recursion is
   explicit and the greedy tail exists by exact inequalities.
3. **Heuristics/averaging as proof — the core passes; the evidence prose is
   refuted.**  The construction is exact, but the categorical “no float” claim
   is false at the exit-determining density check.
4. **Circular Collatz-equivalent use — passes.**  No L527 or TIF* theorem is
   assumed.
5. **Exceptional density sets dropped — not applicable to the core.**  The
   density row is finite evidence, not the proof of DIV*.
6. **2-adic misuse — passes for the surviving fragment.**  The result is
   expressly positional, and the exclusion is conditional.
7. **Finite verification overreach — the analytic result passes.**  The page
   fences finite ranges.  The faulty density gate is reported as a gate defect,
   not promoted into an asymptotic proof.
8. **Relaxed dynamics substituted for an orbit — not applicable.**  No
   positive integer orbit is asserted.
9. **Model-class transport instead of entailment — not applicable.**  Full
   language is proved by direct occurrence, not inferred from a model class.
10. **Finite instances asserted uniform — passes for the construction.**  The
    strict tail, gap, depth, height, and appearance inequalities are uniform in
    `q`/`K`; the finite rows remain fenced.
11. **Consequence sentences — refuted as written.**  An unweighted factor set
    determines complexity, topological entropy, and the generated subshift,
    but not first-appearance positions or occurrence frequencies.  The phrase
    “appearance structure ... factor statistics of any kind” is therefore too
    broad.  The independent plateau-10 prefix has exact one-density
    `168925/267739`, exhibiting an extra statistic not fixed by the language.
12. **Sequence quantifiers/inventory bounds — passes.**  All blocks, all gap
    positions, and every late pd position are covered; strong H1 is not reduced
    to a growing subsequence.
13. **Reproducibility notes — refuted.**  `full_shift_check.py:34` instructs
    `python3 resolve_r2_full_shift.py`, a nonexistent filename; the filename
    rerun exited 2.  More seriously, `_index.md:365` and the driver docstring
    say no float/integer-only decisions, while `full_shift_check.py:421-425`
    constructs a float and uses tolerance `1/100` to determine a check.
14. **Verdict-word ambiguity — passes here.**  Full verdict words are used.
15. **Certified-bracket loud failure — not applicable.**  No capped bracket
    routine carries the core proof.
16. **Harness leg without failing input — refuted for the pinned density leg,
    passes for the new legs.**  The exact input `631930/1000000` falsifies the
    asserted six-place equality but is accepted by the pinned predicate.  The
    new word leg fails on `--shallow`; the new density probe fails on the
    non-counterexample `--candidate-count=630930`.
17. **Generalize every catch — executed.**  Filename/provenance mismatches were
    queried across Lot 1; the loose evidence-gate genre was queried across every
    Lot-2 check.  No other silent-green predicate was found in scope.

The deduplication rule is not applicable.  The evidence-tests-its-own-clauses
rule is precisely where the density gate fails.

### (c) Weakest steps re-derived

**Tail bound and block-length sum.**  If `a<=q` is the gadget's ones count and
`b` is the logarithm immediately before the tail, the start band gives

`b<lambda d+a log2(3)-q<=lambda(d+q)`.

Thus `z=floor(b)<lambda(d+q)<3(d+q)/5`, equivalently
`2^{z+d+q}<3^{d+q}`.  Hence a block length is less than
`(56q+197)/5`.  Exact summation gives

`E_Q<((112Q+282)/5)2^Q-282/5<(23Q+80)2^Q`.

Because every `K`-word occurs on plateau `K`,
`R(K)<=E_K<(23K+80)2^K`.

**Gap-domination worst case.**  With `g=1+q+z`, the tail bound gives
`g<(26q+77)/5`, so `3d'-2g>(38q+206)/5`.  Every gap run has length at most
`q`; therefore

`a(gap)-a(next)<=3q-(3d'-2g)<0`.

This is strict for every gap point, including the last gap of a plateau.

**Strong H1.**  A lower tail estimate gives `g>lambda d-1>4d/7-1`; in the
worst transition `d'=d+6`,
`delta>=22d/7-20>0`.  The pd set is thus exactly the anchor offsets, and every
such offset on plateau `q` has depth greater than `(38q+206)/25`.  Given `V`,
choose one plateau after which that rational floor exceeds `V`; every pd time
thereafter is covered.  Anchor starts supply infinitely many pd times.

### (d) Strongest attack

The strongest attack succeeded against the evidence gate.  The preserved exact
leg `harness/lot2/density_gate_probe.py` models the pinned predicate with
rationals.  Rerun:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python \
  .fractal/main.collatz.verify_corridor_packages/harness/lot2/density_gate_probe.py
```

Printed output:

```text
PASS density_gate_counterexample count=631930 denominator=1000000 accepted_by_artifact=True rounded_six=631930 required_rounded_six=630930
CHECKS=2 FAILURES=0
```

A scratch mutation added `floor(N/1000)` to the density ledger but changed no
other word datum.  The actual pinned driver then printed

```text
PASS density_to_log3_2: density at N=1239917: 0.631929 (log3 2 = 0.630930)
...
CHECKS=22 FAILURES=0
```

Thus the check accepts a falsification of the clause it purports to gate.

The unmodified frozen driver rerun was otherwise:

```text
built w_FS: plateaus 1..12, length 1239917, blocks 8190
PASS tail_positive: min z = 15
PASS band: violations: []
PASS p_ge_1: checked every position < 267739; violations []
PASS anchor_run_exact
PASS anchor_desc: min delta = 80, max = 340
PASS delta_identity
PASS gap_dom: min margin a(next anchor) - a(gap) = 56
PASS gap_dom_last_analytic: 3q = 36 < 156
PASS pd_closed: computed 500866 pd positions; closed form 500866
PASS depth_floor: per-plateau min pd depth vs (38q+206)/25: q=1:12>=9.8; q=2:13>=11.3; q=3:14>=12.8; q=4:16>=14.3; q=5:18>=15.8; q=6:19>=17.4; q=7:20>=18.9; q=8:22>=20.4; q=9:24>=21.9; q=10:25>=23.4; q=11:27>=25.0; q=12:28>=26.5
PASS h1_strong_monotone: minima: [12, 13, 14, 16, 18, 19, 20, 22, 24, 25, 27, 28]
PASS factor_full: p(K) = 2^K for K = 1..12
PASS appearance: R(K) <= E_K for all K; rows (K, p, R, E_K): [(1, 2, 31, 96), (2, 4, 47, 331), (3, 8, 78, 882), (4, 16, 715, 2150), (5, 32, 1955, 5016), (6, 64, 4794, 11406)]
PASS height_poly: H_N <= 2^16 (N+2)^6 at every N < 267739
PASS s_growth: S at N=267739 exceeds blocks/6 = 2046/6
PASS cap_table: K=2: p=4 R=47 log2H*(h) in [18,19] K^3-ratio<=38.000; K=3: p=8 R=78 log2H*(h) in [19,20] K^3-ratio<=67.500; K=4: p=16 R=715 log2H*(h) in [28,29] K^3-ratio<=116.000; K=5: p=32 R=1955 log2H*(h) in [33,34] K^3-ratio<=132.812; K=6: p=64 R=4794 log2H*(h) in [38,39] K^3-ratio<=131.625; K=7: p=128 R=11157 log2H*(h) in [43,44] K^3-ratio<=117.906; K=8: p=256 R=25229 log2H*(h) in [48,49] K^3-ratio<=98.000
PASS density_to_log3_2: density at N=1239917: 0.630930 (log3 2 = 0.630930)
PASS mutation_shallow_fires_gap_dom
PASS mutation_no_tail_fires_band: first violations [(1, 1, 32, 47), (2, 0, 64, 96)]
PASS mutation_over_greedy_fires_p_ge_1: first violations [48, 97]
PASS mutation_no_sep_fires_anchor_run_exact: some anchor run merged with its gadget
PASS mutation_gadget_ones_fires_factor_full: distinct 4-factors: 13 < 16
PASS word_length=1239917 blocks=8190 pd_positions=500866
CHECKS=22 FAILURES=0
```

Exact command:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python \
  .fractal/main.collatz.verify_corridor_packages/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/full_shift_check.py \
  .fractal/main.collatz.verify_corridor_packages/tmp/execute/artifact_runs/full_shift 12 10
```

The mandatory independent word rebuild is preserved at
`harness/lot2/verify_lot2.py`.  It imports no author code, finds tails by
monotone binary search rather than bit-length closed form, and decides each pd
position by a fresh forward future scan rather than one reverse suffix array.
Rerun:

```sh
.fractal/main.collatz.verify_corridor_packages/tmp/venv/bin/python \
  .fractal/main.collatz.verify_corridor_packages/harness/lot2/verify_lot2.py
```

It printed:

```text
PASS lot2_disjoint seed=5272061 word_length=267739 blocks=2046 quadratic_pd_positions=832 pd_horizon=2068 min_gap_margin=56 gap_positions=808 seeded_gap_checks=500
PD_MINIMA=((1, 12), (2, 13), (3, 14), (4, 16))
FACTOR_ROWS=((1, 2, 31, 96), (2, 4, 47, 331), (3, 8, 78, 882), (4, 16, 715, 2150), (5, 32, 1955, 5016), (6, 64, 4794, 11406), (7, 128, 11157, 25506), (8, 256, 25229, 56343), (9, 512, 56039, 123292), (10, 1024, 122961, 267739))
HEIGHT_HORIZON=25506 BLOCK_STARTS=254
EXCLUSION_ROWS=((3, 32), (5, 41), (9, 61), (17, 100), (33, 179), (65, 338), (129, 657))
ONE_DENSITY_NUM_DEN_AND_BIAS=(168925, 267739, 70111)
CHECKS=10 FAILURES=0
```

The failing input `--shallow` inspected all relevant gaps until it found
`('gap-domination',5,30,1179,0)` and exited 1.  Scratch source mutations also
made the factor-language check go red.  No containing-block early-break defect
was found.

Repair shape: rename the driver in its Usage line to `full_shift_check.py`;
replace the density decision by an exact integer/rational predicate tied to the
actual stated precision (or remove the check and weaken the measured clause);
remove the categorical no-float statement unless every exit-determining check
is exact; and restrict the free-shift consequence to invariants determined by
the unweighted factor set, expressly excluding frequencies and first-appearance
data.

Citation shape is faithful: “disjunctive word” is identified as the standard
genre, and the potentially novel conjunction is explicitly left for a future
literature sweep.  No novelty is claimed.  The other named literature rows in
the commission (Terras/Everett, Besicovitch–Eggleston, Dubickas) do not occur in
this pinned lot and are not applicable here.

### (e) Dependency check

The live ledger reading is the same as Lot 1.  L527/L529 are targets/context;
L601's tier-0 theorem is not consumed.  Definitions and the run identity were
rebuilt directly.  No external tier-0 assertion is load-bearing for the
surviving `w_FS` construction.  The density comparison to the later family page
is contextual and, in any case, is not needed for the construction proof.

### Independence

The global Independence section applies verbatim.  The independent builder was
written only after the attack list was fixed and imports no frozen module.

### Verdict

**refuted-as-stated.**  The construction, exact pd/strong-H1 result, DIV*, full
factor language, appearance ceiling, polynomial height, arbitrary-fixed-
polynomial cap, and conditional integer exclusion survived.  The pinned lot
nevertheless falls because (i) its no-float claim is literally false, (ii) its
density checker silently accepts inputs contradicting the claimed six-place
display, (iii) its Usage filename is nonexistent, and (iv) its factor-statistics
consequence is overbroad.  These are exact repairable defects, not a refutation
of the retained mathematical core.

## Lot 3 — PENDING

Not adjudicated in this iteration.

## Lot 4 — PENDING

Not adjudicated in this iteration.

## Lot 5 — PENDING

Not adjudicated in this iteration.

## Cross-lot consistency — PENDING

The two-page citation, strata-row, and Lot-5 fidelity-seam checks are reserved
for the next dependency-ordered iteration, exactly as the current plan states.
