# First-cycle adversarial verification: corridor packages

**Outcome: Disproved.**  All five pinned lots are **refuted-as-stated** on
their artifact/claim surfaces.  The mathematical constructions and their named
analytic conclusions survived in every lot; the refutations are false
reproducibility and evidence-gating claims (the same false-filename /
false-proof-location genre in all five lots), plus an overbroad consequence in
Lot 2.  Surviving fragments are itemized below and are not promoted by this
report.

## Frozen vehicle and artifact

- Verify vehicle: `main.collatz.verify_corridor_packages` (non-author,
  fresh-context verify steward).
- Branch: `main.collatz.verify_corridor_packages`.
- Parent branch: `main.collatz`.
- Pinned commit: `009a3af42b189bd38eb6cf0a99a102c5c69b9313`.
- Frozen claim page (lots 1–2):
  `math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/_index.md`.
- Frozen evidence tree read in full (lots 1–2):
  `math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/`,
  comprising `_index.md`, `main.py`, `deep_checks.py`,
  `full_entropy_tools.py`, `full_shift_check.py`,
  `named_exclusion_driver.py`, and `named_exclusion_report.json`.
- Frozen claim page (lots 3–5):
  `math/spine_potential/L527_g1_tower_kill/leads/corridor_family_dimension/_index.md`.
- Frozen evidence tree read in full (lots 3–5):
  `math/spine_potential/L527_g1_tower_kill/leads/corridor_family_dimension/evidence/`,
  comprising `_index.md`, `main.py`, `h1_density.py`, `density_dim.py`,
  `desert_check.py`, `deep_checks.py`, `full_entropy_tools.py`, and
  `full_shift_check.py`.
- Frozen fidelity-seam and citation context (extracted from the pin for the
  lot-5 seam and the cross-lot check, read-only):
  `leads/reanchor_realizer_pinch/_index.md`, `leads/_index.md`,
  `leads/h1_appearance_floor/_index.md`,
  `leads/positional_height_complexity_fence/_index.md`, and the pinned
  `math/spine_potential/L527_g1_tower_kill/_index.md`.
- Frozen row context: `math/lemmas.md`.  There is no separate proof page; the
  analytic arguments are sections of the lead pages.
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
python3 \
  .fractal/main.collatz.verify_corridor_packages/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/main.py \
  .fractal/main.collatz.verify_corridor_packages/tmp/execute/artifact_runs/main
python3 \
  .fractal/main.collatz.verify_corridor_packages/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/deep_checks.py \
  12 .fractal/main.collatz.verify_corridor_packages/tmp/execute/artifact_runs/deep_checks_report.json
python3 \
  .fractal/main.collatz.verify_corridor_packages/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/named_exclusion_driver.py \
  .fractal/main.collatz.verify_corridor_packages/tmp/execute/artifact_runs/named_exclusion_report.json
```

The structurally disjoint reproduction is preserved at
`harness/lot1/verify_lot1.py`.  The author increments `m` until failure and
uses a reverse suffix maximum; this leg uses monotone binary search and a new
quadratic forward scan for every pd position.  Rerun:

```sh
python3 \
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
python3 \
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
python3 \
  .fractal/main.collatz.verify_corridor_packages/tmp/pin/math/spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/evidence/full_shift_check.py \
  .fractal/main.collatz.verify_corridor_packages/tmp/execute/artifact_runs/full_shift 12 10
```

The mandatory independent word rebuild is preserved at
`harness/lot2/verify_lot2.py`.  It imports no author code, finds tails by
monotone binary search rather than bit-length closed form, and decides each pd
position by a fresh forward future scan rather than one reverse suffix array.
Rerun:

```sh
python3 \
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

## Lot 3 — corridor_family_dimension: LEMMA A / THEOREM B / COROLLARY C

### (a) Restatement

The pinned tier-0 lead's rung block labels LEMMA A, THEOREM B with its
exact-value closure, and COROLLARY C **Proved (own chain, elementary)**, with
carriers `full_entropy_corridor`'s certificates and L601's prefix-compatible
cylinder residues.

**LEMMA A.**  Fix `w_FE`'s block geometry (`d_q = 6q+24`, one separator,
greedy-maximal `m_i` on the exact power inequality).  The sequence
`(d_i, m_i)`, hence every boundary `(N_i, O_i)`, is independent of the cell
choices; for **every** `c in {0,1}^N` assigning one of `{100, 010}` to each of
the `Sum m_i` cell slots — all of them free, not only the first `q` per block —
the word `w_c` satisfies (3), (7)–(10), DIV*, and (11)–(12) verbatim, so
`F := {w_c}` is a Cantor subset of `DIV* cap H1`.

**THEOREM B.**  With `d(x,y) = 2^{-min{n : x_n != y_n}}`,
`dim_H F = lambda/(2 log2 3) = 1/2 - 1/(2 log2 3) = 0.184535123...` exactly:
the floor by the mass-distribution principle on the uniform measure
(`2^{f(N)}` prefixes of length `N`, `f(N)` the cell slots begun before `N`),
the ceiling by the `2^{f(N)}`-cylinder cover along a minimising subsequence,
both meeting at `liminf f(N)/N = lambda/(gamma + 3 lambda)`, and
`gamma + 3 lambda = 2 log2 3`.

**COROLLARY C.**  L601's residues `R_N == -C_N 3^{-O_N} (mod 2^N)` are
prefix-compatible and depend exactly on `w[0..N)`; conversely `x mod 2^N`
fixes the first `N` parities; so `nu : {0,1}^N -> Z_2` is a bijective isometry
and `dim_H {nu(w) : w in DIV* cap H1} >= 1/2 - 1/(2 log2 3) = 0.1845...`.
The page identifies the image set as "the exact set of 2-adic seeds whose
orbit is positionally divergent and satisfies H1 — the set L601 reduces L527
to", appends the design-law row (no smallness instrument in
`(p_w, R_w, H*_w)` **or Hausdorff dimension** can thin the class to nothing),
and fences the honest limit: `Z_{>=0}` has dimension zero, so the dimension
channel closes as an obstruction, exactly where L66(5d)'s measure channel
does.  Scope: positional only; nothing closes L527/L529/TIF*/Collatz.

### (b) Checklist verdicts

1. **Almost all upgraded to all — not applicable.**  No almost-everywhere
   statement occurs; every quantifier is over all controls, all positions, or
   all cylinder scales.
2. **Termination-presupposing induction — passes.**  The only induction is the
   control-blindness induction on block boundaries, grounded in the fixed
   `(DeltaN, DeltaO) = (3, 1)` composition of both cells.
3. **Heuristics or averaging presented as proof — passes.**  Both directions of
   THEOREM B are covering/measure arguments; the measured `f/N` table is
   labelled measurement and is not load-bearing.
4. **Circular use of a Collatz-equivalent statement — passes.**  L527 is the
   target; the honest-limit paragraph explicitly denies any step toward it.
5. **Exceptional sets dropped from density — passes.**  The within-anchor dips
   of `f(N)/N` are handled by the explicit `O(log N)` block-length argument,
   re-derived in (c).
6. **2-adic shift/integer misuse — passes for the displayed mathematics.**  The
   isometry is derived from the residue calculus alone and integrality is never
   inferred.  See (d) for the reported consumption finding on the
   identification sentence.
7. **Finite verification overreach — passes.**  The finite legs (8 random
   controls x 120 blocks; plateau-12 free-bit density) are fenced as
   computational evidence at their stated ranges.
8. **Relaxed/averaged dynamics substituted for an orbit — not applicable.**
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances asserted uniform — passes.**  Uniformity over all
    controls is the content of LEMMA A's proof, not an extrapolation.
11. **Consequence sentences — pass with one reported wording finding.**  The
    design-law row and honest limit follow from B and C as stated.  The
    sentence "the set L601 reduces L527 to" (page desc and COROLLARY C's
    closing sentence) consumes L601's equivalence theorem (tier 0), which the
    rung block's carrier list ("L601's prefix-compatible cylinder residues")
    does not name — and L601's own row fences itself "an equivalence, never a
    reduction".  Reported, not adjudicated; repair shape in (d).
12. **Sequence quantifiers/inventory bounds — passes.**  "All cell slots free"
    is the lemma's explicit inventory; the pd inventory is every position
    before the last built anchor.
13. **Reproducibility notes — refuted.**  The frozen `main.py:20` instructs
    `Usage: python3 family_dimension.py [output.json]`, but no
    `family_dimension.py` exists in the frozen evidence directory; the
    documented filename exits 2 with "can't open file".  The actual leg is
    `main.py` (whose page-level `Run:` line is correct and was re-run green).
14. **Verdict-word ambiguity — passes here.**  Full verdict words only.
15. **Certified-bracket loud failure — not applicable.**
16. **Harness leg without a failing input — passes.**  The independent leg's
    `--phi1=110` input (a non-isolated-ones cell, breaking LEMMA A's
    hypothesis) exits 1 at exact tuple `('cell-zone-run', 'rng0', 34, 2)`.
17. **Generalize every catch — executed.**  The false-filename genre was
    queried against Lots 4 and 5 and found there independently
    (`resolve_r1_density_dim.py`/`RESOLUTION.md`; `resolve_r3_desert.py`).

### (c) Weakest steps re-derived

**THEOREM B, floor.**  `F` has exactly `2^{f(N)}` distinct length-`N`
prefixes: each cell slot begun before `N` contributes one independent visible
binary choice at its first letter (`100` vs `010` differ at offsets 0 and 1 of
the cell and agree at offset 2), and no other position varies — verified
exhaustively by the slot-flip check (31 single-slot flips; support of every
difference is exactly the flipped cell's first two letters).  The uniform
measure gives every length-`N` cylinder mass `2^{-f(N)}`; in this ultrametric
the ball `B(x, 2^{-N})` is the length-`N` cylinder; for any
`s < liminf f(N)/N` there is `N_0` with `f(N) > sN` for `N >= N_0`, so
`mu(B(x, r)) <= r^s` for all `r <= 2^{-N_0}`, and the mass-distribution
principle gives `dim_H F >= s`.

**THEOREM B, ceiling.**  `F` is covered by its `2^{f(N)}` cylinders of
diameter `2^{-N}`; along a subsequence with `f(N_k)/N_k -> liminf f/N` and any
`s > liminf f/N`, the `s`-sum is `2^{f(N_k) - s N_k} -> 0` while the mesh
`2^{-N_k} -> 0`, so `H^s(F) = 0` and `dim_H F <= liminf f(N)/N`.

**The limit.**  Block `i` has length `d_i + 1 + 3 m_i` and contributes `m_i`
slots, with `m_i = lambda d_i/gamma + O(1)` by the greedy band; hence
`f/N -> (lambda/gamma)/(1 + 3 lambda/gamma) = lambda/(gamma + 3 lambda)`, and
exactly, with `x = log2 3`: `gamma + 3 lambda = (3 - x) + 3(x - 1) = 2x`
(coefficient identity checked as exact `Fraction`s), and
`lambda/(2x) = (x-1)/(2x) = 1/2 - 1/(2x)`.  The liminf is not lowered inside
blocks: at plateau `q`, `d_q = 6q + 24` grows linearly while the position
grows geometrically in `q`, so the anchor stall at any position `N` has
length `O(log N)`, a vanishing relative dip.  My own leg measures
`f/N = 0.181417` at plateau 9 climbing toward `0.184535` with strictly
shrinking gap, monotone from below (matching the frozen driver's `0.182042`
at plateau 12).

**COROLLARY C, the isometry, exact.**  If `w, w'` first differ at index `n`,
then `R_n(w) = R_n(w')` (the residue is a function of `w[0..n)`), and the
next carry step differs by `2^n 3^{-(O_n+1)} (mod 2^{n+1})` — an odd multiple
of `2^n` — so `|nu(w) - nu(w')|_2 = 2^{-n}` exactly.  Surjectivity: `x mod
2^N` fixes the first `N` parities, and `nu(parity word of x) == x (mod 2^N)`
level by level.  Verified over 40 own-seed trials: prefix compatibility at
every cut, first-difference valuation exactly `n`, and the levelwise round
trip.

### (d) Strongest attack

**The refuting attack (claim surface).**  The frozen `main.py`'s usage line
documents a nonexistent executable:

```
sed -n '20p' <frozen>/evidence/main.py
  Usage: python3 family_dimension.py [output.json]
python3 <frozen>/evidence/family_dimension.py            # exits 2,
  can't open file '.../evidence/family_dimension.py'
```

This is a false pinned claim surface of exactly the genre that refuted Lots 1
and 2.  Repair shape (owner's pen): name the file itself (`main.py`) in its
usage line, or rename the file to match; no mathematical content changes.

**Attacks on the mathematics (all failed).**  (i) Try to break
control-blindness: any cell pair with unequal `(length, ones)` composition
shifts the boundary state and the greedy `m_i` — exhibited by the harness
firing input `--phi1=110`, which the certificates catch at the first
cell-zone run of depth 2.  With the pinned `{100, 010}` pair the geometry,
band, `P_N >= 1`, pd closed form (9), and the DIV* deposit were re-verified
for 10 members (8 own-seed random controls, all-0, all-1): geometry tuples
byte-identical, pd sets identical (2,667 positions), zero failures.  (ii) Try
to break the prefix-count `2^{f(N)}`: the slot-flip check shows each slot's
visible support is exactly its first two letters — no aliasing, no hidden
coupling.  (iii) Try to break the isometry at the first-difference index: the
carry-step difference `2^n 3^{-(O_n+1)}` is an odd multiple of `2^n`, so no
cancellation is possible; 40 own-seed trials confirm valuation exactly `n`.

**Reported findings (not adjudicated).**  (i) The L601-consumption finding of
checklist item 11: the identification sentence and the page desc consume
L601's equivalence theorem beyond the named residue carrier, and call it a
"reduction" against L601's own "an equivalence, never a reduction" fence.
Repair shape: extend the carrier list to name L601's equivalence for the
identification sentence, and reword "reduces L527 to" to L601's own language.
(ii) `main.py:2` and `main.py:128` carry campaign-stage vocabulary
(`CONVERGE 1.18 NEW WORK`, `{"stamp": "1.18", "seat": "CONVERGE new work"}`)
in committed bytes — session vocabulary, not timeless content.  Repair shape:
strip the stage strings.

**Harness leg (independent, structurally disjoint).**
`harness/lot3/verify_lot3.py` — own geometry builder (monotone binary search
on the power inequality, not increment-until-failure), own control streams,
own full-suffix pd scan that inspects every future position (no early break
at any block boundary), own residue calculus.  Exact rerun:

```
python3 \
  .fractal/main.collatz.verify_corridor_packages/harness/lot3/verify_lot3.py
PASS lot3_disjoint seed=33527106 members=10 blocks_lemmaA=62
  pd_positions=2667 slot_flips=31 isometry_trials=40
THEOREM_B blocks=1022 f/N=0.181417 target=0.184535 gap=0.003118
CHECKS=6 FAILURES=0                                        # exit 0
```

Failing input: `--phi1=110` exits 1 at `('cell-zone-run', 'rng0', 34, 2)`.

**Frozen legs re-run (checks, not verdict carriers).**  `python3
evidence/main.py <out.json>` printed `CHECKS=23 FAILURES=0` (15.8 s),
including the (8,3) whole-future pd certificate.  Mutation tooth confirmed:
widening the closed-form pd offset bound (`delta // 5` to `(delta + 5) // 5`)
makes the frozen driver fail loudly (`FAIL LEMMA A ... pd=symdiff=119`,
exit 1) on every control stream.

### (e) Dependency check

At verdict filing, `git show main.collatz:math/lemmas.md` printed the L527,
L601, L260, L261, and L66 rows byte-identical to the pinned rows (diff
empty).  L601 stands `proved`, tier 0 — the residue calculus this lot
consumes is definitional and was rebuilt here; the equivalence-theorem
consumption in the identification sentence is reported in (d), and its rung
(tier 0) is compatible with this tier-0 lead.  L66(5d) is quoted faithfully
(measure channel closes at Haar-null, never empty).  `full_entropy_corridor`
certificates consumed by LEMMA A are the surviving mathematical fragments of
Lots 1–2 of this report, re-verified independently by this lot's own leg.

### Independence

The global Independence section applies.  This iteration's additional frozen
extractions are listed in the header; all lot-3 reads were from `git archive`
of the pin.  One custody incident is disclosed in the global Independence
addendum below and was radioed to the commissioner at priority 8.

### Verdict

**refuted-as-stated.**  LEMMA A, THEOREM B (both directions, exact value),
and COROLLARY C's isometry and dimension floor survived every attack, at
their stated rungs.  The pinned lot nevertheless falls because its evidence
leg's usage line documents a nonexistent executable — a false
reproducibility claim surface, the same genre as Lots 1–2.  The
L601-consumption and stage-vocabulary findings are reported for the owner's
pen and do not carry the refutation.

## Lot 4 — corridor_family_dimension: DIV* density law, dimension ceiling, THEOREM D

### (a) Restatement

**R1 (candidate proof; the page says "elementary and complete").**  `DIV*(w)`
forces `liminf_N O_N/N >= 1/log2 3 = log3 2 = 0.6309297535...`, and the
constant is exact ("sharp"): `w_FE` and `w_FS` sit on the floor, with the
measured minimum prefix density beyond `N = 2000` printed as `0.630930` on
both.

**R1b (candidate proof; ceiling half self-contained; equality remark
conditional).**  `dim_H(DIV*) <= H(log3 2) = 0.9499555271883306... < 1`
(binary entropy), a fortiori `dim_H(DIV* cap H1) <= 0.94996`; with THEOREM
D's scheme floor the corridor's dimension is pinned to
`[0.576851..., 0.949956...]`.  The equality remark — `dim_H(DIV*) =
H(log3 2)` exactly — is **conditional on Besicovitch–Eggleston as a named
classical carrier, consumed, not re-proved in this tree**; only the floor
half rides the classical theorem.

**THEOREM D (candidate proof; the rung block states the general-`l` transfer
has had no independent audit and one member, `(8,3)`, is certified end to
end).**  Over `A(l,c)` (length-`l` words, `c` ones, ending in 0, so
`|A| = C(l-1, c)`): (i) every certificate transfers provided
`gamma_l = l - c log2 3 > 0` and `3 gamma_l > 2 lambda l`, i.e.
`rho = c/l < rho* = (5 - 2 log2 3)/(3 log2 3) = 0.3848829...`, with anchors
deep enough that `d(3 - 2 lambda l/gamma_l) > 5l - 3`; (ii)
`dim_H F(l,c) = lambda log2|A|/(gamma_l + lambda l)`; (iii)
`p_w(K) >= |A|^{floor(K/l)}`, entropy floor `log2|A|/l`; (iv) as `l -> inf`,
`c/l -> rho*`: entropy floor `-> H(rho*) = 0.961418`, dimension
`-> 0.576851`, both approached and neither attained, anchors occupying
exactly `2/5` of the tape.  The binding constraint is H1's gap-domination
inequality, not the height band.  Table rows `(3,1)`, `(8,3)`,
`(60,23)`, ceiling row; the swept table is computational evidence at its
stated range.

### (b) Checklist verdicts

1. **Almost all upgraded to all — not applicable.**
2. **Termination-presupposing induction — passes.**  R1's argument fixes `B`,
   waits for `H_N >= B`, and telescopes exact logarithms; no termination input.
3. **Heuristics or averaging presented as proof — passes with the page's own
   fence.**  The page labels the density limit and the scheme table as the
   only float comparisons; every structural verdict in the frozen drivers is
   integer/`Fraction`-decided, and my own leg replaces even the density-limit
   floats by exact integer power comparisons.
4. **Circular use of a Collatz-equivalent statement — passes.**
5. **Exceptional sets dropped from density — passes.**  The burn-in `N_B` and
   the `c_B/(N - N_B)` correction are explicit in the displayed bound.
6. **2-adic shift/integer misuse — not applicable.**  Everything is
   positional; the transfer to seeds is COROLLARY C's isometry (Lot 3).
7. **Finite verification overreach — passes.**  The covering-inequality grid
   (`N <= 1000`, three rationals) and the sweep (`l <= 60`) are fenced; the
   analytic ceiling is proved, not measured.
8. **Relaxed/averaged dynamics substituted for an orbit — not applicable.**
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances asserted uniform — passes.**  THEOREM D's uniformity
    claims are displayed inequalities; the `(60,23)` row is explicitly fenced
    as "astronomically presented" with only `(8,3)` certified end to end.
11. **Consequence sentences — pass with one reported wording finding.**  The
    desc says the scheme is "admissible **exactly when** `c/l < rho*`" while
    the body's (i) states the transfer direction ("provided") formally and
    argues necessity only in prose ("Why `rho*`").  For the scheme as defined
    (greedy-maximal `m_i`) the necessity direction is derivable, but the iff
    is not displayed as a theorem.  Reported as a desc/body rung-wording gap;
    repair shape: align the desc to "provided", or display the necessity
    half.
12. **Sequence quantifiers/inventory bounds — passes.**  "Every DIV* word
    eventually keeps `O_N >= rho N`" is derived from R1, and the covering is
    over all cylinders at every scale past `M`, with countable stability over
    `M` and rational `rho`.
13. **Reproducibility notes — refuted.**  The frozen `density_dim.py:4-5`
    claims "proofs in RESOLUTION.md and the staged draft"; no `RESOLUTION.md`
    exists anywhere in the frozen artifact (the proofs are sections of the
    lead page), and "the staged draft" is a session artifact outside the
    tree.  The frozen `density_dim.py:31` instructs
    `Usage: python3 resolve_r1_density_dim.py <output-dir>`; that filename
    exits 2 with "can't open file".  The carried `full_shift_check.py:34`
    repeats Lot 2's false usage filename (`resolve_r2_full_shift.py`).  The
    page-level `Run:` line is correct and was re-run green.
14. **Verdict-word ambiguity — passes here.**
15. **Certified-bracket loud failure — not applicable.**
16. **Harness leg without a failing input — passes.**  The independent leg's
    `--criterion-shift=1` input exits 1 at exact tuple
    `('criterion-mismatch', 5, 2, True, False)` — the near-miss pair whose
    classification the one-bit shift flips.
17. **Generalize every catch — executed.**  The proof-location genre was
    queried against Lots 3 and 5 (found: `family_dimension.py`,
    `resolve_r3_desert.py`) and against the page level (all four `Run:` lines
    correct).

### (c) Weakest steps re-derived

**R1's proof, exact.**  The height obeys `H <- (3H+1)/2` at ones, `H <- H/2`
at zeros; the three forms (`P(1+S)`, `(3^O + C)/2^N`, orbit recursion) agree
exactly — re-proved by my own leg as `Fraction` identities on 30 own-seed
words, including `H >= P` (since `S_N >= 0`), the step the equality remark's
self-contained half needs.  Fix `B >= 1` and `N_B` with `H_N >= B` past
`N_B`: a one multiplies `H` by at most `(3/2)(1 + 1/(3B))` (exact from
`H >= B`), a zero by exactly `1/2`; `log2 H_N >= 0` telescopes to
`0 <= c_B + O(lambda + eps_B) - (N - N_B - O)` with `O` the ones of
`[N_B, N)`, i.e. `O/(N - N_B) >= (1 - c_B/(N - N_B))/(1 + lambda + eps_B)`
— the page's display, re-derived.  `B -> inf` kills `eps_B` and
`1/(1 + lambda) = 1/log2 3` since `1 + lambda = log2 3`.

**R1's sharpness, made exact.**  Stronger than the frozen driver's six-place
float: on my own `w_FE` rebuild, `3^{O_N} >= 2^N` holds at **every** of the
163,937 positions (exact integer bit-length comparison) — so
`O_N/N >= log3 2` everywhere, not just beyond a burn-in — and
`3^{O_N + 1} < 2^{N+3}` at every one of the 1,022 block ends (the band's
upper contact), so `O_N/N < log3 2 + 3/N` infinitely often.  Together:
`liminf O_N/N = log3 2` **exactly** on `w_FE`.  (`w_FS` carries the same
band by Lot 2's verified construction; its floor contact is identical in
kind.)  The "sharp" label is thereby exact, not merely measured.

**The Besicovitch–Eggleston conditional, exact form.**  The page's wording:
equality is "conditional on a named classical carrier", the carrier is
consumed "not re-proved in this tree", and only the floor half rides it; the
rung block repeats the split (ceiling half self-contained).  The invocation
is faithful: B–E gives `dim_H {lim frequency = rho} = H(rho)`; the page needs
only the lower bound `dim_H {liminf density >= rho} >= H(rho)` (via the
exact-frequency subset), plus its own self-contained inclusion
`{liminf density >= rho} subset DIV*` for `rho > log3 2` (re-derived: then
`log2 P_N = O_N log2 3 - N -> inf` and `H >= P`), and `rho arrows log3 2`
with `H` continuous.  Every step checks; the conditional is honestly fenced
and correctly quantified.

**The covering bound, exact.**  For `rho in (1/2, 1)` and `m = ceil(rho N)`:
each retained term has weight `rho^j (1-rho)^{N-j} >= rho^m (1-rho)^{N-m}`
(as `rho/(1-rho) > 1`), so
`Sum_{j>=m} C(N,j) <= rho^{-m} (1-rho)^{-(N-m)}` follows from the binomial
identity — re-proved as the exact two-step `Fraction` chain on my own grid
(`N in {50, 137, 400, 803}`, own rationals `16/25, 7/11, 458/729, 13/20`),
with the per-letter rate below `H(rho)` and approaching it.

**THEOREM D's algebra, exact.**  `1 - rho* log2 3 = 2 lambda/3` (50-digit
check of the exact identity), so the scheme dimension limit is
`(3/5) H(rho*)` and the anchor fraction is exactly `2/5`.  Admissibility
`rho < rho*` reduces to the **exact integer comparison**
`3^{3c+2l} < 2^{5l}` — my own reduction — which agrees with the 50-digit
inequality on all 1,769 swept pairs (`3 <= l <= 60`).  The table rows
reproduce exactly: `|A| = 2, 35, C(59,23) = 14,420,954,992,868,970` (the
page's `1.44e16` display rounds faithfully), entropy floors
`0.333333/0.641160/0.894650`, dimensions `0.184535/0.378613/0.535441`, least
admissible depths `24/320/15819` from `d(3 - 2 lambda l/gamma_l) > 5l - 3`.
The `(60,23)` row is admissible with only ~0.44 bits to spare
(`189 log2 3 = 299.56 < 300`) — the exact criterion matters.

### (d) Strongest attack

**The refuting attack (claim surface).**  Two false pinned surfaces on the
lot's primary driver:

```
sed -n '4,5p' <frozen>/evidence/density_dim.py
  Machine layer for two analytic claims (proofs in RESOLUTION.md and the
  staged draft; this driver validates every ingredient the proofs consume):
git archive <pin> | tar -tf - | grep -c RESOLUTION.md      # no such file
sed -n '31p' <frozen>/evidence/density_dim.py
  Usage: python3 resolve_r1_density_dim.py <output-dir>
python3 <frozen>/evidence/resolve_r1_density_dim.py        # exits 2
```

The proofs actually live in the lead page's own sections; "the staged draft"
points outside the tree entirely.  Repair shape (owner's pen): point the
proofs line at the lead page, name `density_dim.py` in its own usage line,
and strip the stage vocabulary (`RESOLVE 1.18 driver R1`).

**Attacks on the mathematics (all failed).**  (i) Push the density law below
its floor: impossible on the witnesses — the exact integer comparisons above
leave zero slack (`P_N >= 1` is contact-tight at block ends).  (ii) Break the
covering bound at the fence: the two-step chain needs only `rho > 1/2`; my
own grid includes `rho = 16/25` and `13/20` above and below `log3 2` — all
exact.  (iii) Flip the admissibility criterion by one bit: the sweep
disagrees at `(5, 2)` immediately (the firing input).  (iv) Hunt a table-row
error: all twelve entries reproduce, including the least-depth column, which
I re-derived from the displayed inequality rather than trusting the page.

**Harness leg (independent, structurally disjoint).**
`harness/lot4/verify_lot4.py` — own `w_FE` rebuild, exact integer sharpness
(no float density anywhere), own covering chain, own 50-digit constants, own
integer admissibility criterion.  Exact rerun:

```
python3 \
  .fractal/main.collatz.verify_corridor_packages/harness/lot4/verify_lot4.py
PASS lot4_disjoint seed=44527106 wFE_length=163937 band_contacts=1022
  height_identity_trials=30 covering_cells=16 constants=6 sweep_pairs=1769
TABLE_ROWS={(3, 1): (2, '0.333333', '0.184535', 24), (8, 3): (35, '0.641160',
  '0.378613', 320), (60, 23): (14420954992868970, '0.894650', '0.535441', 15819)}
CHECKS=5 FAILURES=0                                        # exit 0
```

Failing input: `--criterion-shift=1` exits 1 at
`('criterion-mismatch', 5, 2, True, False)`.

**Frozen legs re-run (checks, not verdict carriers).**  `python3
evidence/density_dim.py <outdir>` printed `CHECKS=7 FAILURES=0` with
`H(log3 2) = 0.94995552718833063481` to 50 digits (two formulas agree; my own
60-digit computation matches).  Mutation tooth confirmed: perturbing the
carry recursion (`1 << i` to `2 << i`) fails the height-forms checks loudly
(`CHECKS=7 FAILURES=2`, exit 1).

### (e) Dependency check

Live rows byte-identical to pinned (diff empty, same reading as Lot 3).  R1
consumes L601's height forms definitionally (rebuilt here as exact
identities); R1b's equality remark consumes Besicovitch–Eggleston exactly as
fenced; THEOREM D consumes only the page's own certificates plus Lot 1's
surviving construction fragments.  No tier is overdrawn: every clause sits at
candidate or below except the fenced classical carrier.

### Independence

The global Independence section and the custody addendum below apply.  The
independent leg was written after the attack list was fixed and imports no
frozen module.

### Verdict

**refuted-as-stated.**  The density law's proof, its now-exact sharpness on
`w_FE`, the self-contained ceiling half, the faithfully-fenced
Besicovitch–Eggleston conditional, and every THEOREM D formula and table row
survived.  The pinned lot nevertheless falls because its primary driver's
docstring claims proofs in a nonexistent `RESOLUTION.md` and a session
"staged draft", and documents a nonexistent usage executable — false
reproducibility/proof-location surfaces, the Lot-1 genre.  The desc's
"exactly when" is reported as a wording gap beside the body's "provided".

## Lot 5 — corridor_family_dimension: THEOREM E and the desert word, plus the fidelity seam

### (a) Restatement

**THEOREM E (labelled Proved, own chain, from the L527 row's definitions
alone).**  Let `w` satisfy H1 in L527's strong reading (for every depth bound
`V` there is `K(V)` past which **every** pd time has depth `> V`; pd is the
suffix-maximum of `a(n) = 3v(n) - 2n`, `v(n)` the 1-run length starting at
`n`, zero at a zero).  Then there is `K` such that for **every** zero
position `n >= K` there is `t > n` with `v(t) > (2/3)(t - n)` — every zero
sees a 1-run of length `L` beginning within `(3/2)L` ahead — and
consequently the upper ones-density of every H1 word is `>= 2/5`.

**The dichotomy (candidate proof; filed with THEOREM E, never apart).**  The
desert word `w_D`: anchors `1^{d_i}`, `d_1 = 3`, `d_{i+1} = d_i^2`, deserts
`g_i = (3 d_{i+1} - 5 d_i + delta_i)/2`, `delta_i in {1,2}` fixed by parity.
`w_D` satisfies H1 in the strong, non-vacuous reading — pd times exactly the
anchor starts (`delta_i < 5`), depths `d_i` strictly increasing — and:
(a) `limsup O_N/N = 2/5` exactly (the `2/5` floor is attained: sharp);
(b) `liminf O_N/N = 0` (H1 alone forces no liminf floor); (c) the re-anchor
ratio `g_i/d_{i+1}` increases to `3/2`, so the `3/2` constant is optimal —
any smaller constant fails on `w_D`.  On `DIV* cap H1` the binding density
law is R1's `log3 2 > 2/5`.

**The fidelity seam (docket-ordered report item).**  The pinned sibling
`reanchor_realizer_pinch` consumes THEOREM E-adjacent pd/H1 conventions in
its THEOREM P; the two pages' definitions are compared in (d).

### (b) Checklist verdicts

1. **Almost all upgraded to all — not applicable.**
2. **Termination-presupposing induction — passes.**  THEOREM E's iteration
   chains windows forward with no termination input; each window ends at a
   zero position `>= K` by the run law.
3. **Heuristics or averaging presented as proof — passes.**  THEOREM E is
   fully displayed; the desert word's sketch is labelled sketch under a
   candidate rung, and its exact identities are machine-checked.
4. **Circular use of a Collatz-equivalent statement — passes.**
5. **Exceptional sets dropped from density — passes.**  Claim (a) is a limsup
   statement with peaks decreasing to the value; no exceptional-set slack.
6. **2-adic shift/integer misuse — not applicable** (purely positional; the
   pinch page's integer side is not this lot's surface).
7. **Finite verification overreach — passes.**  The frozen driver fences its
   audits as finite-prefix audits ("the theorem is proved above, not
   measured") and excludes the truncated last block.
8. **Relaxed/averaged dynamics substituted for an orbit — not applicable.**
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances asserted uniform — passes.**  The strict monotonicity
    claims (peaks, troughs, ratios) are proved from the exact fractions, and
    my leg re-verifies them as exact `Fraction` chains through block 12.
11. **Consequence sentences — pass.**  "Pre-refuted by this witness" and the
    bracketing sentence follow from (a)–(c) at their stated rungs.
12. **Sequence quantifiers/inventory bounds — passes.**  "Every zero
    position `n >= K`" is the theorem's inventory; on `w_D` every desert
    zero of the audited blocks is checked with its witness.
13. **Reproducibility notes — refuted.**  The frozen `desert_check.py:31`
    instructs `Usage: python3 resolve_r3_desert.py <output-dir> [IMAX]`; no
    such file exists in the frozen artifact and the documented filename exits
    2 with "can't open file".  The actual leg is `desert_check.py`; the
    page-level `Run:` lines are correct and were re-run green.
    (`h1_density.py` carries no false pointer; its header carries only stage
    vocabulary, reported below.)
14. **Verdict-word ambiguity — passes here.**
15. **Certified-bracket loud failure — not applicable.**
16. **Harness leg without a failing input — passes.**  The independent leg's
    `--gap-plus=7` input (deserts lengthened past the gap-domination margin)
    exits 1 at `('pd-set', [0, 1, 2, 3, 17, 18], [0, 17, 133, 9861])` —
    depth-0 pd times appear exactly as the re-derivation predicts
    (`2g - 3d' = -5d + delta + 2k > 0` at `k = 7`).
17. **Generalize every catch — executed.**  The usage-filename genre was
    queried against the other two drivers of this page (found in
    `density_dim.py`; absent from `h1_density.py`) and against the page level
    (all `Run:` lines correct).

### (c) Weakest steps re-derived

**THEOREM E, the whole chain.**  Take `V = 1`; the strong reading supplies
`K` past which every pd time has depth `>= 2`.  A zero `n >= K` has depth 0,
so it is not pd, so some `t > n` has `a(t) > a(n) = -2n`, i.e.
`3v(t) > 2(t - n)`; `v(t) >= 1` is forced (a zero `t` would have
`a(t) = -2t < -2n`).  Write `s = t - n >= 1`, `L = v(t) > 2s/3`: the window
`[n, t + L)` has length `s + L`, contains the run's `L` ones, and
`L/(s + L) > (2s/3)/(s + 2s/3) = 2/5` since `x/(s + x)` is increasing.  The
run starting at `t` stops at `t + L`, a zero position `> n >= K`, so the
argument iterates: `n_0 < T_1 < T_2 < ...` with every window's ones-density
`> 2/5`, whence `O_{T_k} - O_{n_0} > (2/5)(T_k - n_0)` and
`limsup O_N/N >= 2/5` (`T_k` strictly increasing; if no zero `>= K` exists
the word is eventually all ones and the bound is trivial — a one-line case
the page leaves implicit).  Every step checks against the pinned
definitions; the `V = 1 -> depth >= 2` reading matches the L527 row's strict
`> V` quantifier exactly.

**Both optimality constants, against `w_D`.**  With `delta_i = 2` for every
`i` (parity forces it: every `d_i` is odd, so `3d_{i+1} - 5d_i` is even —
the page's `{1,2}` is never exercised at 1), the exact identities:
`2 n_i = 3 d_i + 2i - 11` (closed form, verified through block 12),
anchor scores `a(n_i) = 3d_i - 2n_i` descend by exactly `delta_i = 2`
(head `9, 7, 5, 3`), and the worst desert zero's margin against the next
anchor is `2g_i - 3d_{i+1} = -5d_i + delta_i < 0`.  Hence the pd set is
exactly the anchor starts (in-anchor offsets lose `5j > delta_i` per step;
desert zeros are beaten by the next anchor; later blocks are dominated by
their own anchor starts, which descend), with depths `d_i` strictly
increasing — strong non-vacuous H1.
**The `2/5` constant:** peaks `p_i = (Sum_{j<=i} d_j)/(n_i + d_i)` are
strictly decreasing with `p_12 - 2/5 < 10^{-6}` (exact `Fraction`; in fact
`~ 1/d_11`), and prefix-density local maxima sit exactly at anchor ends
(1-to-0 boundaries), so `limsup = lim p_i = 2/5` **exactly**: THEOREM E's
floor is attained.  **The `3/2` constant:** for the first zero of desert
`i`, the best witness ratio over every candidate `t` is
`(n_{i+1} - z)/d_{i+1} = g_i/d_{i+1} = 3/2 - (5d_i - 2)/(2 d_i^2)` (an
in-run candidate `t = n_j + k` has ratio `(n_j + k - z)/(d_j - k)`, minimal
at `k = 0`; desert positions witness nothing; the minimum over anchors is at
`j = i + 1`, verified exactly for all `i <= 11`), strictly increasing to
`3/2`.  So for any constant `c < 3/2` the law fails at some desert zero —
exhibited: `c = 149/100` is breached at desert 4.  **Liminf 0:** troughs
`(Sum_{j<=i} d_j)/n_{i+1}` strictly decrease below `10^{-9}` (exact;
`~ 2/(3 d_i)`).

### (d) Strongest attack

**The refuting attack (claim surface).**

```
sed -n '31p' <frozen>/evidence/desert_check.py
  Usage: python3 resolve_r3_desert.py <output-dir> [IMAX]
python3 <frozen>/evidence/resolve_r3_desert.py             # exits 2,
  can't open file '.../evidence/resolve_r3_desert.py'
```

Repair shape (owner's pen): name `desert_check.py` in its own usage line and
strip the stage vocabulary (`RESOLVE 1.18 driver R3`, "CONVERGE's open
remainder #6" — the latter references a session work-list outside the tree).

**Attacks on the mathematics (all failed).**  (i) Make a desert zero pd
(breaking H1): needs `2g_i >= 3d_{i+1}`, i.e. lengthening deserts past the
margin — the firing input `--gap-plus=7` does exactly this and my leg
catches it as predicted; on the pinned rule the margin `-5d_i + 2` is
strictly protective at every block.  (ii) Push `limsup` above `2/5`: peaks
strictly decrease from `p_1 = 1`, so the limsup equals the peak limit, and
the exact fractions kill any excess.  (iii) Rescue a liminf floor: troughs
vanish like `2/(3 d_i)` — no positive floor survives.  (iv) Tighten `3/2`:
the best-ratio computation shows every candidate anchor for an early desert
zero sits at ratio approaching `3/2` from below, so the tightened law dies
at desert 4 already for `c = 1.49`.  (v) Break THEOREM E's iteration at the
window boundary: the boundary `t + L` is a zero by the run law, and `>= K`,
so no gap in the chain exists.

**The fidelity seam (report, never adjudicate).**  Compared verbatim on
pinned bytes, `corridor_family_dimension` + `full_entropy_corridor` versus
`reanchor_realizer_pinch`:

- *Depth/score/pd:* identical in substance — `v(n)` / `d_k` both name "the
  length of the 1-run starting at the position (zero at a zero)";
  `a(n) = 3v(n) - 2n` / `a_k = 3d_k - 2k`; pd is the suffix maximum with
  `>=` on both pages.
- *Strong H1:* identical quantifier — `forall V exists K(V) forall k >= K(V):
  k pd => d_k > V` — matching the L527 row's `> V` on both.
- *Re-anchor selection:* THEOREM E takes **any** witness `t` with
  `a(t) > a(n)`; THEOREM P selects the **tail-maximum pd** time.  P's
  selection is a strengthening consistent with E; both conclude `3L > 2s`.
- *Desert word:* the pinch page writes `d_0 = 3, d_{i+1} = d_i^2,
  g_i = (3d_{i+1} - 5d_i + 2)/2` — index base 0 versus this page's base 1,
  and a hard-coded `+2` versus this page's `delta_i in {1,2}` by parity.
  **Letter-identical words** (parity forces `delta_i = 2` throughout, since
  every `d_i` is odd); the divergence is presentational.  Reported: the
  dimension page's `{1,2}` is dead generality, and the two pages' indexing
  differs — a harmless but real convention split for the owner to align.
- The pinch page's fence "L601's equivalence theorem is never consumed" is
  its own; no shared-definition divergence found.

**Harness leg (independent, structurally disjoint; the mandatory
independent rebuild).**  `harness/lot5/verify_lot5.py` — own runs-encoded
builder from the prose rule (own parity resolution of `delta_i`), exact
identities, exact `Fraction` peak/trough/ratio chains through block 12, own
tightening computation, and a **literal 64,570,081-letter rebuild through
the block-5 anchor** whose pd scan is a streaming reverse pass over every
position with the tail supremum over all later anchors carried exactly (no
early break at any block boundary; the checker-term discipline).  Exact
rerun:

```
python3 \
  .fractal/main.collatz.verify_corridor_packages/harness/lot5/verify_lot5.py
PASS lot5_disjoint blocks=12 runs_length_digits=1955 literal_horizon=64570081
  pd_positions=4 desert_zeros_witnessed=9747
PEAK first=1.0000 TROUGH first=0.3000 RATIO first=0.7778
  last_gap_to_3/2~1e-977 (exact)
TIGHTENING best_ratio first=0.7778 last<3/2 (exact) c=1.49 breached at desert 4
ANCHOR_SCORES head=[9, 7, 5, 3]
CHECKS=5 FAILURES=0                                        # exit 0
```

The literal pd set is exactly the four anchor starts `{0, 10, 119, 9840}`
with depths `{3, 9, 81, 6561}`, and all 9,747 desert zeros of blocks 1–3
carry their next-anchor witness (`2(n_{i+1} - z) < 3 d_{i+1}` exact).
Failing input: `--gap-plus=7` exits 1 at
`('pd-set', [0, 1, 2, 3, 17, 18], [0, 17, 133, 9861])`.

**Frozen legs re-run (checks, not verdict carriers).**  `python3
evidence/desert_check.py <outdir> 12` printed `CHECKS=10 FAILURES=0` with
literal pd audit `{0, 10, 119}` at horizon anchor 4; `python3
evidence/h1_density.py` exited 0 with worst `w_FE` ratio `61/48 = 1.2708`
(within my leg's `< 3/2` bound; the tightened-constant mutation `3/2 -> 5/4`
fails it loudly, exit 1 — `61/48 > 5/4`, so the ratio gate has teeth).
Mutation tooth on `desert_check.py` confirmed: `+2 -> +2 + 14` in the gap
rule fails `desc`, `gap_dom`, and `reanchor` loudly, exit 1.

### (e) Dependency check

Live rows byte-identical to pinned (diff empty).  THEOREM E consumes only
the L527 row's definitions (matched verbatim above); the dichotomy consumes
the page's own pd calculus, re-derived here.  The sibling pinch page is a
consumer of these conventions, not a dependency of this lot; the seam
findings above are reports for the owner, and I adjudicate nothing beyond
the pinned text.

### Independence

The global Independence section and the custody addendum below apply.  The
desert-word rebuild used only the pinned prose rule; no frozen module was
imported.

### Verdict

**refuted-as-stated.**  THEOREM E's proof is sound against the pinned
definitions, both optimality constants are genuinely optimal against the
desert word (the `2/5` floor attained exactly, the `3/2` ratio approached
exactly, no liminf floor), the strong-H1 membership of `w_D` holds, and the
fidelity seam shows no substantive divergence.  The pinned lot nevertheless
falls because its primary driver's usage line documents a nonexistent
executable — the same false-reproducibility genre as every other lot.  The
seam's presentational split (`d_0` vs `d_1`, hard-coded `+2` vs dead `{1,2}`
generality) and the stage-vocabulary strings are reported for the owner's
pen.

## Cross-lot consistency

The two pages' mutual citations, checked on pinned bytes, are consistent:
`corridor_family_dimension` consumes `w_FE`, `w_FS`, and equations (1)–(14)
from `full_entropy_corridor` (all present there as numbered), and
`full_entropy_corridor` cites back the dimension page's ceiling
(`H(log3 2) = 0.94996 < 1`), THEOREM D's scheme ceiling (`H(rho*) = 0.9614`),
and the density-law floor "attained" — each figure matching the dimension
page's own values as verified in Lots 3–4.  The strata row
(`leads/_index.md`) mirrors the dimension page's desc.  The cited anchors
exist as pinned: `h1_appearance_floor` carries LEMMA W53-M (the `W_{5/3}`
membership the frozen `h1_density.py` leans on), and the L66 row carries
(5d) with the Haar-null-never-empty reading the dimension page quotes.  The
literature rows are faithful in citation shape: Terras-style parity-vector
density and Lagarias's surveys are named as antecedents with the positional
transport claimed as the only margin; Besicovitch–Eggleston is consumed as a
named classical carrier exactly where fenced; the owed rows (dimension of
parity classes; THEOREM E's shape) are marked owed.  No novelty is
adjudicated here.

## Independence addendum (custody incident, disclosed)

During this iteration three archive queries were run over the **file-name
listing** of the pin (`git archive <pin> | tar -tf - | grep ...`) instead of
being path-scoped: one hunting the sibling pinch lead's path (printed
nothing), one counting `family_dimension.py` (printed `0`), and one hunting
`RESOLUTION.md`/`resolve_r*` existence, which printed three path strings, two
of them under other nodes' `.fractal` trees:
`.fractal/main.collatz.g1.verify_supply_package/harness/logs/author_resolve_recheck.txt`
and
`.fractal/main.collatz.g2p/plans/2026-07-30T09:11:58.615Z-4.8-post_floor_dock_resolution.md`
(the third was `math/g1_tower/L610_two_run_hop_ceiling/evidence/resolve_recheck.py`).
No file content was read; the two names concern packages unrelated to these
lots (a supply-package verify log name and a g2p plan name) and carry no
finding, verdict, or claim text.  Assessment: the fence's harm trigger —
sibling or author **verifier surfaces** printed into context — did not fire;
the queries were nevertheless not path-scoped as the fence demands, so the
incident is recorded here verbatim, in `memory/isolation.md`, and was radioed
to the commissioning parent at priority 8 in the same iteration for
adjudication.  Every other search this commission ran was path-scoped; the
verdicts above rest exclusively on pinned bytes of the named lots, their
cited dependency pages, `math/lemmas.md`, and this node's own harnesses.

