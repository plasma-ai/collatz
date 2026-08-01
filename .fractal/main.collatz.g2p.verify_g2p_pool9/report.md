# Sealed verification report — frozen five-lot docket

**Outcome:** Partial result  
**Vehicle:** `main.collatz.g2p.verify_g2p_pool9`  
**Branch:** `main.collatz.g2p.verify_g2p_pool9`  
**Pinned commit:** `d89c1ec9aba791c8e7fdc355204e46a030fc7fde`  
**Mission:** refutation-first; tier-0 pen only; no tier movement.

Frozen subject paths read for the completed lots:

- `math/spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/evidence/` (the entire frozen tree)
- `math/g2_divergence/div/L651_ks_ledger_power_saving/_index.md`
- `math/g2_divergence/div/L651_ks_ledger_power_saving/_proof.md`
- `math/g2_divergence/div/L651_ks_ledger_power_saving/evidence/` (the entire frozen tree)
- `math/wall/wallb/d2_d3/L645_drift_threshold/_index.md`
- `math/wall/wallb/d2_d3/L645_drift_threshold/_proof.md`
- `math/wall/wallb/d2_d3/L645_drift_threshold/evidence/` (the entire frozen tree)
- `math/g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/_index.md`
- `math/g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/evidence/` (the entire frozen tree)
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/pd_predecessor_closure/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/leads/pd_predecessor_closure/evidence/` (the entire frozen tree)
- `math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/_index.md`
- `math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/evidence/_index.md`
- `math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/evidence/stage_b/` (the entire frozen tree, including `verify_lots/`)
- `math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/_index.md`
- `math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/return_system.py`
- `math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/out/return_system.json`

The artifact was extracted with `git archive` from the pin. The filing-time
dependency reading is the committed parent-branch `math/lemmas.md`, obtained by
`git show main.collatz.g2p:math/lemmas.md`. No working-tree mathematical page
was read as evidence.

## Lot 1 (a) — restatement

The map is the positive shortcut map

\[
T(x)=\begin{cases}(3x+1)/2,&x\text{ odd},\\x/2,&x\text{ even}.
\end{cases}
\]

In the lead's anchor-block coordinates, (D_j) is cumulative odd-step count,
(N_j) cumulative total-step count, and
(2^{\rho_j}=3^{D_j}/2^{N_j}).

1. **LEDGER-CENSUS.** Every divergent positive orbit is claimed to satisfy
   \(\sum_j2^{-s\rho_j}<\infty\) for every (s>138/139). The page also claims
   the equivalent reach consequences at its stated rung: no band word
   \(\rho_j\sim c\log_2j\) with (c<139/138), an absolute escape-clock count
   (O((1+\log X)X^{138/139})), and the two profile-space reach witnesses
   (a no-envelope divergent ledger and a sparse-dip summable ledger).
2. **Sharp exponent.** For
   \(A=10^{20}/(9^9 11^{11})=r^{20}\), the internal integer certificate is
   claimed to have first passing denominator (q=139):
   (A^{139}\le2^{-20}), while (A^{138}>2^{-20}). The page promotes this
   algebraic fact to the source census exponent (138/139); alternatively it
   records a source-custody-safe exponent (139/140).
3. **KS-LEDGER.** If (R_j) counts maximal runs of odd orbit values in
   (B_j=[2^j,2^{j+1})), the lead claims the absolute orbit-uniform bound
   \(\sum_{j\ge2}jR_j2^{-j}\le3.43\cdot10^8\), together with finiteness of
   every fixed polynomial moment \(\sum_jj^mR_j2^{-j}\).
4. **L651.** The minted claim makes the strict numerical version
   \(\sum_{j\ge2}jR_j2^{-j}<343000000\) and the same all-(m\) moment claim,
   without asserting that a divergent orbit exists or claiming L528.

## Lot 1 (a) — checklist

Canonical modes:

- **“Almost all” upgraded to “all”: not-violated.** The proof does not make
  that conversion; its problem is that the all-window exponent it consumes is
  not source-verified at the sharp value.
- **Induction presupposing termination: not-applicable.** No termination
  induction occurs.
- **Probabilistic/averaging heuristic presented as proof: not-violated.** The
  Chernoff step is an exact inequality conditional on the cited source shape;
  the defect is missing source custody, not a heuristic-to-theorem jump.
- **Circular Collatz-equivalent premise: not-violated.** None is consumed.
- **Exceptional sets dropped from density: not-violated.** The frozen text
  retains the small-(n) and coefficient terms; no specific dropped exception
  was found.
- **2-adic conjugacy misuse: not-applicable.** No 2-adic shift transfer enters.
- **Finite verification overreach: violated in evidence.**
  `reach_separation.py` labels a series “converges” and says finite dyadic block
  samples “tend to zero” using only (m=4,\ldots,21). The analytic profile
  calculation does prove that particular claim, but the advertised evidence
  leg itself does not.
- **Relaxed/averaged convergence substituted for the orbit: not-violated.**
  The formal derivation is on the actual orbit, conditional on its census
  premise.

Named patterns:

- **Model-class transport instead of entailment: not-applicable.**
- **Infinite-family uniformity from finitely many instances: not-violated in
  the prose proof.** The eight-orbit identity probe is not its universal
  argument. Its evidence description must nevertheless be read only at that
  finite scope.
- **Consequence sentences are claim surfaces: violated.** “L565's schema is
  retired as a route to its own conclusion” rides the incomplete sharp census
  transfer and is not established by the pinned proof.
- **Sequence quantifiers carry inventory bounds: not-violated.** Anchor indices,
  block levels, divergent-orbit values, and the exceptional (j<29) prefix are
  named.
- **Reproducibility notes are claims: violated.** All frozen scripts reran, but
  `ledger_census.py` printed `"all_probes_agree": false` and exited 0. Its
  `all_deposit` flag is updated once (`all_deposit &= seed_ok["deposit"]`) but
  never printed, never folded into `all_probes_agree`, and never gates the
  exit code.
  `ks_ledger_discharge.py` uses floating-point 60,000-term sums for its moment
  table despite the page characterizing that leg as exact `Fraction`
  arithmetic.
- **Verdict words spelled in full: not-applicable** to the author artifact.
- **Certified-bracket functions fail loudly: not-applicable.** No capped
  bracket function carries the proof. The finite float probes above are not
  accepted as certificates.
- **A harness leg with no failing input is decoration: violated.**
  `ledger_census.py`, `reach_separation.py`, `exponent_sharpening.py`,
  `ks_ledger_discharge.py`, and `converge_independent.py` are JSON printers with
  no exit-determining claim assertions. Several can print false fields and
  still exit 0. Only `resolve_independent.py` and L651's `main.py` are fail-loud
  among the rerun scripts.

Neighbouring disciplines:

- **Dedupe-before-testing: not-applicable.** No ensemble significance claim is
  made.
- **Evidence-tests-its-own-clauses: violated.** L651's five-check `main.py`
  expressly tests only exponent/head/tail arithmetic and has no red leg for
  the universal per-window input or the all-(m) clause. The prose proof can
  carry a theorem beyond computation, but the evidence package does not watch
  every stated clause as advertised by corpus law.

## Lot 1 (a) — weakest steps

1. **Source-to-census transfer (fails at the filed strength).** The exact
   integer calculation (A^{139}\le2^{-20}<A^{138}) was independently
   reproduced. But the lead itself says the custody-frozen source PDF is not
   reachable and that a source-level reread is owed in case `199/200` has
   another role. Consequently the frozen record does not establish that the
   sharpened integer conversion may replace the source theorem's exponent.
   The only route warranted by the frozen source-scope disclosure is the
   conservative (139/140) route based on the printed certificates. This is
   the earliest load-bearing gap.

2. **Run injection (survives).** For fixed (j), distinct maximal runs are
   disjoint nonempty subsets of the set (P_j) of odd positions whose values
   lie in (B_j). Choosing one position from each run injects the runs into
   (P_j), hence (R_j\le|P_j|). L325(a) makes orbit values pairwise distinct
   on a divergent orbit, so (|P_j|) is at most the number (N_j) of distinct
   orbit values in (B_j). No scale alignment or window allocation is used.

3. **Head, tail, and moments (survive conditionally, but the frozen
   conservative recomputation is missing).** Block capacity gives
   \(R_j\le2^{j-1}\) and
   \(\sum_{j=2}^{28}jR_j2^{-j}\le405/2\). Assuming
   (N_j\le8(j+1)2^{\beta j}), the tail is bounded by
   \(8\sum_{j\ge29}j(j+1)a^j\), where (a=2^{-(1-\beta)}<1).
   The independent forward-recurrence enclosure at the sharp route is below
   343000000. For every fixed (m\ge0), the term ratio is
   \[
   a\left(1+\frac1j\right)^m\left(1+\frac1{j+1}\right),
   \]
   which is (<1) for all sufficiently large (j). Indeed,
   ((1+1/j)^m\le(1-m/j)^{-1}), and the other linear factor is at most
   ((1-1/j)^{-1}); at (j\ge279(m+1)) their product is at most
   (279/278). With (a\le277/278), the ratio is therefore at most
   (277\cdot279/278^2=77283/77284<1). Thus the all-m argument is valid
   once a subunit census exponent is valid. On the conservative (q=140) route,
   (2\cdot277^{140}\ge278^{140}), so a repair can reuse (277/278) and
   retain the numerical bound. That certificate and recomputation are absent
   from the pinned proof, however; they cannot be silently supplied by the
   verifier.

For completeness, the LEDGER-CENSUS algebra after the missing census input is
sound. With (B_j=n+\Gamma_j), MASTER gives
(x_{r_j}=2^{\rho_j}B_j), while the deposit identity gives

\[
0<\Gamma_{j+1}-\Gamma_j
 =2^{-\rho_j}\bigl(1-(2/3)^{d_{j+1}}\bigr)
 \le B_j/x_{r_j}.
\]

Thus (B_{j+1}\le B_j(1+1/x_{r_j})); FLOOR bounds the product. A bounded
sublevel of \(\rho_j\) then injects into finitely many census values, and a
shell sum is geometric for every (s>\beta). This does not repair the missing
sharp census premise.

## Lot 1 (a) — strongest attack

The strongest attack succeeded: the proof's own source-scope gate is open.
The sharp (138/139) route is an internally correct algebraic certificate but
is not transferred to the source theorem by any frozen, auditable source
statement. **Source-scope ruling: select the conservative (139/140) route.**
Under the commission's named rule, L651's displayed constant therefore needs
recomputation and restatement; silent retention is forbidden. The independent
recomputation indicates a short repair is possible, but that is new verifier
work, not a proof contained in the pin.

The evidence attack independently exhibits a second defect: executing the
pinned `ledger_census.py` produces a red boolean and exit 0. This directly
refutes the evidence package's fail-loud/reproducibility claim.

Author-evidence rerun from frozen bytes (hard timeout 180 seconds per script):

| Script | Result read from output | Committed log |
|---|---|---|
| `ledger_census.py` | exit 0; 166 lines; final `all_probes_agree: false` | byte match |
| `reach_separation.py` | exit 0; 89 lines | byte match |
| `exponent_sharpening.py` | exit 0; 82 lines | byte match |
| `ks_ledger_discharge.py` | exit 0; 37 lines | byte match |
| `converge_independent.py` | exit 0; 277 lines | byte match |
| `resolve_independent.py` | exit 0; final `ALL PASS` | byte match |
| L651 `evidence/main.py` | exit 0; `PASS: 5/5 L651 checks green` | no committed log |

The structurally disjoint reproduction is
`harness/lot_a/independent_arithmetic.py`. The author uses direct giant-power
comparisons and two closed forms for the infinite tail. The verifier walks
successive exact `Fraction` powers and sums tail coefficients forward, bounding
the unsummed remainder by a monotone geometric ratio. It therefore cannot
share a closed-form subtraction/transcription bug. It confirms (q=139),
rejects (q=138), encloses the sharp total below 343000000, shows a looser
`278/279` bracket already misses that constant, and performs the required
conservative recomputation. Exact integers/Fractions alone decide verdicts.

## Lot 1 (a) — dependency check

At filing time, the parent's committed ledger has L10, L115, L325, and L329 at
tier 1 and L683 at tier 2, with no stale mark. Their rows are byte-unchanged
between the pin and the live parent ledger. L565 is tier 0 but appears only as
the target whose conclusion is being identified; it is not a premise. L647 is
used only for notation/definitional algebra, not as an unproved assertion.

The per-window sharp census is carried by the same-batch tier-0 lead. A
batch-internal dependency would be admissible only if that preceding result
passed this report. It does not: its source transfer is unproved at (138/139).
Therefore L651's load-bearing citation fails under both the frozen and live
readings. No relevant row moved, so no further dual-reading branch is needed.

## Lot 1 (a) — verdict

**Lot verdict: refuted-as-stated.** This is an audit refutation by an unproved
load-bearing source transfer and invalid evidence gates, not a counterexample
orbit and not a proof that the numerical theorem is false.

Per asserted result:

- **LEDGER-CENSUS at (138/139): refuted-as-stated.** The subsequent Gronwall
  and shell argument survives, but its sharp per-window premise is not warranted
  by the frozen source scope.
- **Two-direction reach witnesses: refutation-failed.** Their elementary series
  calculations survive; the finite float evidence does not prove them, but
  direct comparison does.
- **Sharp exponent as the census/source exponent: refuted-as-stated.** The
  narrower integer statement “(q=139) holds and (q=138) fails” survived the
  independent attack; what fails is the labelled promotion of that certificate
  through an inaccessible source theorem.
- **KS-LEDGER: refuted-as-stated at the displayed absolute constant in the
  pinned proof.** Run injection and every-m convergence survive on the
  conservative route, and the constant appears repairable, but the mandated
  conservative recomputation/restatement is absent.
- **L651 statement plus pinned proof: refuted-as-stated.** Its proof explicitly
  rides the unverified sharp route and its same-batch dependency did not pass.
- **“L565 retired” consequence: refuted-as-stated on the frozen proof chain.**
  It may be refiled after a conservative proof repair and fresh audit.

## Lot 2 (b) — restatement

The map convention is the shortcut map with `q=3`.  Starting from a positive
odd unit head `h`, the base and its `4^ell` companion take the least legal
mod-9 backsteps

\[
3x_{j+1}=2^{a_j+1}x_j-1,
\qquad 3y_{j+1}=2^{b_j+1}y_j-1.
\]

Writing `beta_j=bitlen(x_j)`, `B_j=3*2^(beta_j-2)`,
`m_j=x_j-B_j`, `e_j=bitlen(y_j)-bitlen(x_j)`, and
`eta_j=y_j/2^(e_j)-x_j`, the claim says the following.

1. **T0--T3.** Bit-length drops are binary deep-side indicators; their
   difference `sigma_j` gives the all-epoch transition law (GT) and exponent
   ledger.  At `sigma=0`, GT reduces to the head-free T1 recurrence.  Companion
   margins scale exactly (T2), and T3 gives the exact two-arm mismatch
   interval.
2. **T4--T6 and the sign consequence.** Every event has `|eta|>=1`, strictly
   `eta>1` on the positive arm.  On the claimed prefix, `eta_j<zeta_j`; hence a
   positive-arm event requires `zeta_j>1`.  A zero-gap base prefix is
   event-free, and a first event whose exponents through that epoch are all at
   least one must be positive-arm with `eta>1`.
3. **T7.** At a mismatch, the state dependence factors through
   `CHI=eta-x` for `sigma=-1` and `PSI=2eta+x` for `sigma=+1`; the opposite
   carrier at the next epoch has the displayed head-free value.
4. **T8/T8'.** A positive mismatch is claimed always to make the next drift
   negative and the companion deep.  The next mismatch is decided by one
   explicit deep-margin inequality; if it persists, its sign alternates and
   the two-step drift is head-free with the stated one-subtraction cost and
   self-repair.  The mirror is claimed on the negative arm.  The unified
   clauses assert forced alternation on persistence, exact persistence tests on
   both arms, automatic pairing in Case A (`zeta<2`), and a word-only
   quarter-cut sufficient condition using L644(I).
5. **T9.** Conditional on every mismatch run having even length, the gap words
   and exponent word recover `eta` outside the one-step mismatch spikes; the
   page explicitly does not claim evenness as a theorem.
6. **Evidence claims.** Three exact standard-library gates claim the stated
   finite counts through 13-bit unit heads, including 391727 transitions in the
   repaired-law gate, the registered omit-drop mutation, and 535150
   transitions/963 mismatch rows in the event-pair gate.

## Lot 2 (b) — checklist

Canonical modes:

- **“Almost all” upgraded to “all”: not-applicable.** No density statement is
  used.
- **Induction presupposing termination: not-applicable.** The inductions are
  finite recurrences on an already specified backward itinerary.
- **Probabilistic/averaging heuristic presented as proof: not-applicable.** All
  displayed arguments are algebraic.
- **Circular use of a Collatz-equivalent statement: not-violated.** No global
  orbit conclusion is used to prove the local identities.
- **Exceptional sets dropped from density arguments: not-applicable.** There is
  no density argument.  The omitted `beta=1` boundary is instead a universal
  quantifier/hypothesis failure recorded below.
- **2-adic conjugacy misuse: not-violated.** Exact powers of two enter the
  backstep algebra, but no shift-to-integer transport is asserted.
- **Finite verification overreach: not-violated in the machine-cap wording.**
  The 13-bit runs are explicitly fenced as finite.  They nevertheless fail the
  neighbouring evidence-coverage rule because they start at bit length 3 and
  omit a legal boundary head that refutes the theorem.
- **Relaxed/averaged convergence substituted for an orbit: not-applicable.**

Named patterns:

- **Model-class transport instead of entailment: not-applicable.**
- **Infinite-family uniformity from finitely many instances: not-violated.**
  The prose attempts an all-head algebraic proof rather than inferring it from
  the sweep.  Its algebra has a boundary gap.
- **Consequence sentences are claim surfaces: violated.** The exact legal
  `h=1` trace separately refutes T5's positive-event `zeta>1` consequence, the
  strict sign consequence, and T8'(iii)'s Case-A `|m|=1` consequence.
- **Sequence quantifiers carry inventory bounds: violated.** “Any legal odd
  head” includes `h=1`, but T4/T8 silently need `beta>=3` (there is no legal
  odd 3-unit at `beta=2`).  The required boundary exclusion is absent from the
  claim text.
- **Reproducibility notes are claims: not-violated at their stated finite
  scopes.** All three frozen gates reran; their printed counts agree with the
  page, and the registered omit-drop run printed failure and exited 1.
- **Verdict words spelled in full: not-applicable** to the frozen artifact.
- **Certified-bracket functions fail loudly: not-applicable.** No capped
  numerical bracket is used.
- **A harness leg with no failing input is decoration: not-violated for the
  repaired-law leg.** Its named omit-drop mutation went red.  The other two
  programs use assertion gates but name no mutation; this is weaker evidence,
  not the source of the mathematical refutation.

Neighbouring disciplines:

- **Dedupe-before-testing: not-applicable.** No ensemble significance claim is
  made.
- **Evidence-tests-its-own-clauses: violated.** Every author enumeration begins
  at `bits=3`.  None represents the rational cut at `beta=1`, so every gate
  stays green while T4, T5's consequence, the sign consequence, T8(a), and the
  Case-A consequence are false on a quantified legal input.

## Lot 2 (b) — weakest steps

1. **The parity threshold step fails at `beta=1`.**  The T4 proof says `B_j` is
   divisible by three and `m_j` is a nonzero odd integer.  This is true only
   once `beta_j>=2`.  For the explicitly admitted fixed backstep state `x=1`,
   `beta=1`, `B=3/2`, and `m=-1/2`.  The proof calls this degenerate case
   “benign” in T0 but never repairs the later parity argument.  It is not
   benign.

2. **T8(a) reuses the same missing bound.**  Its derivation writes
   `t=beta-2` and obtains `|m|<=2^t-1` from parity, then uses that to force
   `x-eta>2`.  At `beta=1`, `t=-1` and the parity step is meaningless.  Direct
   exact evaluation gives the opposite sign for the post-event drift.

3. **The word-only reduction consumes an ungraded row.**  T8'(iv) invokes
   L644(I) to turn the two word envelopes into a bound on `|eta|`; this is not
   derived locally.  L644 is tier 0 in both the frozen and filing-time ledgers.
   Moreover, the proof says only “on the agreed prefix” while T8'(iv)
   quantifies every run-opening row.  Thus this labelled reduction has an
   independent load-bearing dependency/scope gap even apart from the boundary
   counterexample.

The carrier algebra itself survived re-derivation: substituting `sigma=-1`
into GT and adding twice that row to the base backstep cancels `x` and gives
the displayed `PSI`; the `sigma=+1` subtraction similarly gives `CHI`.
Likewise the two persistence inequalities are exactly the signs of the next
shallow-side margins.  The counterexample harness checks T0, T2, T3, T7, and
T8'(ii) on the same row, so the failure is not a map-convention or arithmetic
translation error.

## Lot 2 (b) — strongest attack

The strongest attack succeeded with the universal boundary head that all three
author sweeps omit.  Take the legal odd unit head `h=1` and bump level
`ell=1`.  Least-gap steering gives

\[
(x_0,x_1,x_2,x_3)=(1,1,1,1),\quad (a_0,a_1,a_2)=(1,1,1),
\]
\[
(y_0,y_1,y_2,y_3)=(4,5,13,17),\quad (b_0,b_1,b_2)=(1,2,1).
\]

At epochs 0 and 1 both sides are deep.  At epoch 2,

\[
\beta_2=1,quad B_2=\frac32,quad m_2=-\frac12,quad
e_2=3,quad \eta_2=\frac{13}{8}-1=\frac58.
\]

The companion has margin `13-12=1`, so this is the first mismatch and is on
the positive arm.  T3 is exact (`-5/8<-1/2<=0`), but

\[
|\eta_2|=\frac58<1,
\]

refuting both parts of T4.  The base gaps give

\[
\zeta_2=\frac79<1,
\]

so the positive-event consequence in T5 is false.  Also `e_1=2` and `e_2=3`,
so every hypothesis of the sign consequence holds while its strict conclusion
fails.  Finally the event row has `sigma_2=-1`, yet

\[
\eta_3=\frac{17}{16}-1=\frac1{16}>0,
\]

contradicting T8(a)'s unconditional negative spike.  The companion at epoch 3
is deep, so this isolates exactly the false sign half.  Since `zeta_2<2` but
`|m_2|=1/2`, T8'(iii)'s Case-A deduction is false as well.

The preserved structurally disjoint leg is
`harness/lot_b/beta_one_counterexample.py`.  The author gates enumerate forward
from heads of bit length 3 through 13 and implement integer margins.  The
verifier instead evaluates a single omitted closed-form boundary trace and
represents `3*2^(beta-2)` with `Fraction`; these routes cannot share the
author's lower-bound omission or negative-shift bug class.  Its normal run
printed `counterexample-confirmed` and exited 0.  The named false state
`--tamper-y2 11` printed the exact recurrence discrepancy and exited 1.

The frozen author gates were also rerun and their output read, not inferred
from exit codes: `main.py` printed 5459 heads/243 events and exited 0;
`event_law_driver.py` printed `status=pass`, 391727 transitions, 972 post-event
transitions, and the 501/55 forward sweep and exited 0; its omit-drop mutation
printed `status=fail` and exited 1; `event_pair_main.py` printed 535150
transitions, 963 mismatch rows, 501 persistence rows, 462 heals, and 472 skipped
spikes and exited 0.  These results validate the advertised finite caps but do
not touch `h=1`.

## Lot 2 (b) — dependency check

The frozen page/proof mention L34, L247, L260, L261, L321, L328, L644, and
L646.  At filing time the committed parent ledger reads: L34 tier 1;
L260/L261 tier 2; L321/L328 tier 1; L247, L644, and L646 tier 0.  These
status/tier pairs are unchanged from the pinned ledger.

L34, L260, L261, L321, L328, and L646 occur only in wall-pricing, comparison,
or roadmap prose and are not premises of T0--T9.  L247 supplies terminology,
but the steered backstep, unit preservation, and cut algebra actually used are
restated and re-derived locally, so its tier-0 assertion is not consumed.
L644(I), by contrast, is explicitly load-bearing in T8'(iv) and in the stated
negative-arm identity; it is neither proved locally nor a same-batch result.
Its tier-0 row therefore fails dependency check (e) outright.  There was no
ledger movement, so the frozen and live readings agree and no further
dual-reading branch changes the result.

## Lot 2 (b) — verdict

**Lot verdict: refuted-as-stated.**  The universal statement has a concrete
legal counterexample, and its word-only reduction independently consumes a
tier-0 premise.  This is not a claim about Collatz termination and moves no
ledger tier at this pen.

Per asserted result:

- **T0 (GT/drop/exponent ledger): refutation-failed.** Direct algebra and the
  boundary harness agree.
- **T1 equal-drop specialization: refutation-failed.** It holds on the two
  pre-event rows of the counterexample and follows from GT at `sigma=0`.
- **T2 companion margin: refutation-failed.** Exact scaling also holds when
  `beta=1`.
- **T3 exact event criterion: refutation-failed.** It identifies the boundary
  event correctly.
- **T4 two-arm threshold: refuted-as-stated.** The positive-arm event has
  `eta=5/8`.
- **T5 envelope fragment: refutation-failed; T5 positive-event consequence:
  refuted-as-stated.** At the event `eta=5/8<7/9=zeta`, but `zeta>1` is false.
- **T6 gap-zero and crossing clauses: refutation-failed.** The witness has
  gaps 1 and does not attack the gap-zero proof.
- **Sign consequence: refuted-as-stated.** Its exponent hypotheses hold at the
  witness and `eta>1` does not.
- **T7 carrier identities: refutation-failed.** Both cancellations are exact;
  the `PSI` identity was checked at the refuting row.
- **T8(a): refuted-as-stated.** Its unconditional next-drift sign is false;
  the companion-deep half survives.
- **T8(b)--(e), at their stated conditional branches: refutation-failed.** The
  exact persistence test correctly predicts healing at the witness; no defect
  was found in the carrier composite, cost, or self-repair once their premises
  hold.
- **T8 negative-arm mirror: refutation-failed.** Direct symmetric cancellation
  and the finite negative-arm rows survived; no universal negative-arm
  counterexample was found.
- **T8'(i) alternation and T8'(ii) persistence: refutation-failed.** The forced
  deep-side case split and both exact inequalities re-derive.
- **T8'(iii) run rule: refutation-failed; its Case-A consequence:
  refuted-as-stated.** `zeta<2` does not force `|m|=1` at `beta=1`.
- **T8'(iv) word-side sufficient condition: refuted-as-stated as a filed proof.**
  Its load-bearing L644(I) citation is tier 0 and its stated proof does not
  cover every later run opener.
- **T9 corrected recurrence at its explicit even-run strength:
  refutation-failed.** The page does not claim evenness universally; the finite
  pairing checks reproduced.  The phrase “one epoch per mismatch row” is
  imprecise relative to the printed 963 mismatch/472 spike counts but is not
  needed for this verdict.
- **`evidence/main.py`: refutation-failed at its fenced finite scope.** Printed
  counts matched.
- **`evidence/event_law_driver.py` and its registered mutation:
  refutation-failed at their fenced finite scopes.** The normal and red runs
  discriminated exactly as advertised.
- **`evidence/event_pair_main.py`: refutation-failed at its fenced finite
  scope.** Every advertised count reproduced.
- **Evidence coverage of the universal clauses: refuted-as-stated.** All three
  gates omit the quantified legal `beta=1` boundary where five consequence
  surfaces fail.

## Lot 3 (c) — restatement

This lot contains two tier-0 leads, not claims of record.

**c1, anchor transport.**  For consecutive coprime conductors
`D_p,D`, item 1 asserts that every integer `u` coprime to `D` has the unique
coordinate `(y,r,lambda)`, with inverse
`u=D_p y-D r-lambda D D_p`; `v_2(u)` and its sign recover the other two
fields.  It further calls this an iff transport between successive *licensed
record sets*, and gives the lift and transferred-budget bounds.  Item 2 says
the four-field record `(y,t,lambda,sigma)` loses label information at `(8,5)`:
the two labels `(1,0),(1,3)` collide at `D=13` but split at `D'=7153`, on both
sign sheets and across the twin separator.  Item 3 makes collisions finite and
decidable by the congruence in `w=q3^beta` and the bound
`2^t |w_1-w_2|<D_kD_{k-1}`, and records the six-rung census
`(labels, congruent pairs, collisions) = (10,4,2),(48,0,0),(68,0,0),
(174,0,0),(287,0,0),(424,0,0)`.  Item 4 changes the third field to a
canonical coset offset: below the disclosed `2^40` cap it records 19, 16 and
114 obstructing records on the first three rungs, including the stated
`(-3^5*139,-2^11*13)` witness, and expressly decides nothing later.  Item 5
proves a one-sided budget-reach upper bound, records the six exact reach counts
at `(19,12)`, the 957/549 Zone-I/collar counts and four minimal lift bits, then
claims that a budgeted anchored inventory cannot serve generic offsets without
a coset-sized budget.  The Lens denies a kill, and the fence denies orbit-family
exhaustiveness and all rungs beyond `(84,53)`.

**c2, pd predecessor closure.**  With the shortcut map `T`,
`d_t=v_2(x_t+1)`, `D3(x_t)=max_{k>=0}(3d_{t+k}-2k)`, and `t` pd when the
maximum occurs at `k=0`, S bounds consecutive pd spacing by
`2(t'-t)<=3d_{t'}+2`; R propagates pd backward through an odd run; the case
split says `t'=t+1` or `t'>=t+d_t`; and P says
`d_t<=d_{t'}+1`.  C attaches to each depth-`<=V` pd time its immediate pd
predecessor, which lies in `A_{V+1}`, is consecutive there, and is at distance
at most `floor((3V+2)/2)`; on a divergent orbit with infinite `A_V`, infinitely
many attached intervals contain an odd step.  Candidate C0 uses the resulting
one-step pairs at `V=0`, the equation `2X-3Y=1`, and the S-unit theorem to get
infinite prime support.  Candidate C states the analogous `B_V` conclusion
conditional on the separately labelled fixed-`k` selected-checkpoint lemma.
F and N give fresh primes and the displayed ESS census.  H says an odd-free
consecutive `A_V` return is one pd hop, a pure halving relation, of length
exactly `max(1,ceil(3d_{t'}/2))`.  The conditional excursion paragraph makes
odd-carrying bounded-pd-distance returns asymptotically impossible under finite
support; the final forward reading says pd depths can fall only one level per
pd step.  The scope fence declares the elementary laws unconditional and names
the two uses of divergence.

## Lot 3 (c) — checklist

Each canonical mode, named pattern, and pointed-elsewhere discipline is filed
for both leads.

1. **“Almost all” upgraded to “all”.** c1: **refuted-as-stated** for item
   5's unqualified sentence “a budgeted inventory does not even cover Zone I”:
   the same preceding table says `B=2^128-1` reaches all 1705 offsets.  c2:
   **refuted-as-stated** at “every bounded return”; the argument only removes
   all sufficiently late bounded odd-carrying returns and retains finite
   exceptions.
2. **Induction presupposes termination.** c1: not applicable.  c2:
   **refutation-failed**; C's backward predecessor walk strictly decreases
   time and therefore crosses every fixed `T_0` after finitely many steps.
3. **Probabilistic/averaging heuristic as proof.** c1:
   **refutation-failed**; `>~` is presented only as scale language after an
   exact bound.  c2: **refutation-failed**; “about half” reports equality
   frequency and carries no inference.
4. **Circular Collatz-equivalent premise.** c1: not applicable.  c2: not
   applicable; neither lead derives a kill, and C is explicitly conditional.
5. **Exceptional sets dropped from density.** c1:
   **refutation-failed** for the canonical census because its `2^40` cap and
   vacuous later rungs are loud.  c2: **refutation-failed**; the finite battery
   says all test orbits converge and does not test the divergent clauses.
6. **2-adic shift-to-integers misuse.** c1: not applicable (finite modular
   cosets).  c2: not applicable (positive integral orbits).
7. **Finite verification overreach.** c1: **refutation-failed** on the six
   explicitly recorded rungs, but its two consequence failures are independent
   of the census.  c2: **refutation-failed** for S/R/P/C/H because proofs, not
   the convergent battery, supply universality.
8. **Relaxed/averaged convergence for the orbit.** c1: not applicable.  c2:
   not applicable.
9. **Model-class transport instead of entailment.** c1: not applicable.  c2:
   not applicable.
10. **Finite instances asserted uniform in an infinite family.** c1:
    **refutation-failed** under its explicit rung fence.  c2:
    **refutation-failed** for the algebraic lemmas; Theorem C keeps the
    fixed-`k` hypothesis conditional.
11. **Consequence sentences are claim surfaces.** c1:
    **refuted-as-stated** twice: the ambient integer bijection does not imply
    the licensed-record iff, and full reach at the largest displayed budget
    contradicts the unqualified Zone-I consequence.  c2:
    **refuted-as-stated** for “every bounded return”: the proof establishes
    only that, for each bound `J`, all *sufficiently late* bounded returns are
    H-hops; finitely many early odd-carrying bounded returns are not removed.
12. **Sequence quantifiers carry inventory bounds.** c1:
    **refuted-as-stated** at the iff sentence, which silently identifies two
    different licensed label inventories.  c2: **refuted-as-stated**; S/R/P/C/H
    are properly quantified, but the excursion consequence omits its necessary
    tail qualifier.
13. **Reproducibility notes are claims.** c1/c2:
    **refutation-failed** at the printed finite scopes: both frozen author
    gates reran and printed their advertised counts and terminal green lines.
14. **Verdict words spelled in full.** c1: satisfied.  c2: satisfied.
15. **Certified-bracket functions fail loudly.** c1: not applicable.  c2:
    **refutation-failed**;
    the orbit cap raises; the cycle relaxation uses a structurally sufficient
    finite number of sweeps, while the independent forward leg closes the
    infinite `1,2` tail analytically.  No returned cap artifact was observed.
16. **Harness leg with no failing input.** c1: **refutation-failed**.  c2:
    **refutation-failed**.  Both preserved legs discriminate: their documented
    `--tamper` runs print `RESULT RED` and exit 1.
17. **Dedupe before ensemble significance.** c1: not applicable.  c2: not
    applicable.  No ensemble significance is inferred; counts are
    occurrence-level exhaustive checks at stated bounds.
18. **Evidence tests its own clauses.** c1: **refuted-as-stated** because its
    author evidence does not test the
    licensed-record iff or the overbroad Zone-I consequence; both went red in
    the independent leg/text check.  c2: **refuted-as-stated** because its
    author evidence deliberately omits divergence clauses; the proof was
    audited by hand and its asymptotic quantifier defect filed rather than
    hidden behind finite evidence.

## Lot 3 (c) — weakest steps

1. **c1's ambient-to-licensed transport.**  The inverse formula proves a
   bijection between *all* integers coprime to one conductor and coordinate
   triples.  It says nothing about equality of the rung-dependent label sets
   `q in Q_k, 0<=beta<K_k`.  That is exactly where the iff fails.
2. **c2's closure/S-unit chain.**  P re-derives as
   `3d_{t'} >= 3(d_t-1)+2(d_t-1)=5d_t-5`, hence
   `d_t<=d_{t'}+1`.  C's odd-step clause is valid: an eventually odd-free
   predecessor chain lies in `A_V`, strictly decreases the values forward by
   halving, and bounds infinitely late values by a fixed finite head, contrary
   to L29(i).  At `V=0`, an odd attached step gives `d_u=1` and
   `2x_{t'}=3x_u+1`; nondegeneracy is automatic for two nonzero terms, and
   L611 at `n=2`, rank `2|S|`, gives exactly
   `exp(12^6(2|S|+1))`.
3. **c2's excursion quantifier.**  H is pinned by the two thresholds
   `2L>=3d_{t'}` (the left endpoint is pd) and
   `2(L-1)<3d_{t'}` (no intervening depth-0 pd time), yielding
   `L=max(1,ceil(3d_{t'}/2))`.  The fixed-`k` premise removes only infinitely
   late odd-carrying returns at any fixed pd-distance; it cannot turn the
   resulting eventual statement into “every bounded return.”

## Lot 3 (c) — strongest attack

The c1 disjoint leg gives a concrete counterexample to item 1's strongest
sentence.  At the source rung `(8,5)`, `K=5`, while at `(19,12)`, `K=12`.
For

    u = 3^5 = 243

the source has no licensed representation, whereas the target has label
`(q,beta)=(1,5)`.  Yet `gcd(243,13)=gcd(243,7153)=1`, its source coordinate is
`(7,4,-4)`, its target coordinate is `(5521,10,0)`, and source budget `B=4`
transfers to target bound `ceil(5*5/7153)=1`, which the target satisfies.
Thus every explicit unit and budget filter in the iff sentence holds, while
licensed membership holds only at the target.  The correct statement is an
ambient coordinate bijection plus a one-way/label-inventory qualification, not
the filed iff.  Independently, forward generation reproduced the reach table;
in particular the recorded `1705/1705` at `B=2^128-1` directly falsifies the
unqualified “does not even cover Zone I” consequence.

For c2 the structurally disjoint leg used 1,665 odd nonmultiples of 3 excluded
from the author's bulk family, evaluated each D3 by its forward defining
maximum through the first `1`, and closed the infinite `1,2` tail analytically.
Across 94,971 states and 56,620 consecutive pd pairs it found no failure of
S/R/the case split/P/C's first three clauses/H, checked 7,808 C0 equations,
and reproduced the excursion depth/length bound.  The attack instead located
the exact proof strength mismatch above and the live tier-0 L241 consumption
below.  These are proof-surface failures; the finite arithmetic lemmas survived.

## Lot 3 (c) — dependency check

At filing, `git show main.collatz.g2p:math/lemmas.md` gives L29 tier 1, L34
tier 1, L241 tier 0, L296 tier 0, L393 tier 0, L427 open, L527/L528 open, L568
tier 0, L582 tier 2, L592 tier 0, and L611 tier 1.  These standings agree with
the pinned ledger; no dual-reading delta exists.

For c1, the linked neighboring leads and L568 Lens are positioning/context;
the item 1--5 arithmetic is self-contained and does not consume L568's
conditional reduction.  Hence no external tier-0 premise is needed for the
surviving arithmetic.  This does not repair the two direct statement errors.

For c2, L29(i) is consumed in C's divergence clause and the injection, and
L611 is consumed for C0/N; both stand at tier 1.  L527 supplies quoted,
well-defined vocabulary; L528 is the identification target.  L34, L296,
L582, L427 and L592 are scope/comparison rows, not proof premises.  The
fixed-`k` lead is not silently consumed: C and the excursion are expressly
conditional on it.  **Strict artifact reading:** the page itself says L241
(W2i) is “consumed”; its live tier is 0, so contract part (e) fails.  **Redundant
definition reading:** W2i follows in one line by splitting the defining maximum
at `k=0`, as the forward harness confirms, so a repaired self-contained proof
could delete the consumption.  The frozen page did not do so; under its own
declared dependency, c2 fails the live-ledger gate.

## Lot 3 (c) — verdict

**Lot-level verdict: refuted-as-stated.**

Per-lead verdicts:

- **c1 anchor_transport_inventory: refuted-as-stated.**
  - Item 1 ambient coordinate bijection, inverse, recovered sign/valuation and
    lift inequalities: **refutation-failed**; licensed-record iff component:
    **refuted-as-stated** by `u=243`.
  - Item 2 base four-field collision/twin split: **refutation-failed**.
  - Item 3 decidability, six label/congruence/collision rows, sufficient
    beta-shift criterion and non-head-to-head result: **refutation-failed**.
  - Item 4 capped canonical-offset counts, witness and disclosed later-rung
    vacuity: **refutation-failed** at the stated cap.
  - Item 5 budget lemma, measured counts and lift bits:
    **refutation-failed**; its unqualified Zone-I consequence:
    **refuted-as-stated** because the displayed largest budget reaches all
    offsets.
  - Lens/what-is-not-claimed fence: **refuted-as-stated** insofar as it does
    not fence the rung-dependent license sets used by item 1; its orbit and
    beyond-rung disclaimers otherwise hold.
- **c2 pd_predecessor_closure: refuted-as-stated.**
  - S: **refutation-failed**. R: **refutation-failed**. Case split:
    **refutation-failed**. P and sharpness: **refutation-failed**.
  - C membership/consecutiveness/distance and odd-step clause:
    **refutation-failed** mathematically; the frozen proof's declared L241
    consumption fails dependency part (e).
  - C0: **refutation-failed** mathematically. Conditional C:
    **refutation-failed** at its expressly conditional strength.
  - F: **refutation-failed**. N and its constant: **refutation-failed**.
  - H: **refutation-failed**.
  - Excursion flight core (“odd-carrying distances tend to infinity”):
    **refutation-failed** conditionally; “every bounded return” without an
    eventual qualifier: **refuted-as-stated**.
  - Forward depth-descent reading: **refutation-failed**.
  - Scope fence: **refutation-failed**; its twin/ghost/divergence locations
    survived.  The earlier declared L241 consumption fails the separate
    dependency gate.

## Lot 4 (d) — restatement

This is an artifact-fidelity lot, not a proof of a Collatz dynamical
conclusion.  The underlying route uses the shortcut map (T) and its
(3n-1) twin, but no orbit-map theorem is consumed here.  At the frozen pin,
the route says that an earlier blind cycle found exactly three artifact
defects in its encoding-lemma lot while the boundary arithmetic survived.  It
then makes these four reproducibility assertions:

1. **Wrapper-path repair.** `run_fresh_stage_a.py` was repointed from the
   doubled repository path to the actual parent evidence directory and now
   “runs whole”: the producer regenerates all 2,360 registered rows, the
   independent audit validates them, and the mutation teeth are rejected.
2. **Provenance repair.** The former digest line named an untracked prior-node
   scratch path.  `source_sha256.txt` was “converted to an annotated
   provenance record”; the commissioned reading also asks whether that
   provenance now resolves from the frozen artifact.
3. **Rule-citation repair.** The two citations to absent generated JSON files
   were replaced by citations to the committed compact rule family and to
   regeneration commands/scripts.  The cited artifacts are claimed to match
   the rule JSON actually filed.
4. **Adopted keeper.** `verify_lots/independent_lot1.py` is said to rerun clean
   from its filed location.  Its README explicitly says that the false
   reproducibility leaves describe the old pin-state defects and are retained
   as the refutation record; its mathematical 223-rule/counter legs are the
   parts expected to pass.

The literal frozen provenance annotation is narrower than assertion 2: it
calls itself “not a verifiable leg” and says the PDF is not reachable, so its
digest “cannot be recomputed from frozen bytes here.”  That limiting sentence
is itself part of the adjudicated surface, not a caveat to suppress.

## Lot 4 (d) — checklist

Canonical modes:

- **“Almost all” upgraded to “all”: not-applicable.** The lot asserts file and
  rerun fidelity, not an orbit quantifier.
- **Induction presupposing termination: not-applicable.** No induction occurs
  in the repair claims.
- **Probabilistic/averaging heuristic presented as proof: not-applicable.** All
  adjudicated checks are byte, integer, or exact-token checks.
- **Circular Collatz-equivalent premise: not-applicable.** No Collatz
  equivalent is used to establish the repairs.
- **Exceptional sets dropped from density: not-applicable.** There is no
  density argument in this lot.
- **2-adic conjugacy misuse: not-applicable.** The wrapper only regenerates the
  already finite stage-(a) transition table.
- **Finite verification overreach: not-violated at the filed scope.** The
  route says 2,360 registered transitions and the fresh output says exactly
  2,360; it does not turn that rerun into the open quantified macro-step
  lemma.  The keeper's finite ranges are printed explicitly.
- **Relaxed/averaged convergence substituted for an orbit: not-applicable.**

Named patterns:

- **Model-class transport instead of entailment: not-applicable.**
- **Infinite-family uniformity from finitely many instances: not-violated.**
  The route retains the candidate-proof fence around the general encoding
  lemma and malformed-string issue.
- **Consequence sentences are claim surfaces: violated.** “All three
  REPAIRED” at the commissioned strength is too strong: the source was made an
  honest annotation but not resolvable, and “regeneration commands” were not
  actually supplied.  Bare invocation of each named generator exits 2 asking
  for required arguments.
- **Sequence quantifiers carry inventory bounds: not-applicable** to the file
  repairs.  The keeper separately prints every finite bound it uses.
- **Reproducibility notes are claims: violated.** The wrapper note reproduced,
  but neither the source digest nor a source file is reproducible from the
  pin.  The adopted keeper hard-codes the pre-repair pin `a03277...`; its
  repair leaves do not enter its exit predicate.  The current-pin rule files
  did reproduce only after I inferred and supplied undocumented arguments.
- **Verdict words spelled in full: not-violated.** The route uses the two full
  verdict words (capitalization does not collapse their spelling).
- **Certified-bracket functions fail loudly: not-applicable.** No certified
  numerical bracket is used.
- **A harness leg with no failing input is decoration: violated for repair
  fidelity.** The keeper has real mutation teeth for the mathematical rules,
  but its three reproducibility findings are informational only.  Regressing
  any current repair cannot make this old-pin keeper fail, so it is decoration
  with respect to the assertions commissioned here.

Neighbouring disciplines:

- **Dedupe before orbit-ensemble statistics: not-applicable.**
- **Evidence tests its own clauses: violated.** No filed leg consumes the
  current `source_sha256.txt` as a resolvable digest, checks the current repair
  pin, or verifies that the claimed regeneration commands are present and
  runnable.  The wrapper does test its own whole-rerun clause and survives.

## Lot 4 (d) — weakest steps

1. **Annotation versus resolved provenance.**  The new first line records
   SHA-256
   `93448d7a6f3818383d4c6c6000f683cbd43773a0164812701a48cc68b9a5e39f`
   against the basename `rewriting-collatz.pdf`.  At the frozen pin the PDF is
   absent both at repository root and beside the record.  It is also absent at
   the old scratch path in the separate main working tree.  Therefore there
   are no frozen bytes to hash.  The annotation truthfully reports this, but
   truthfully reporting an unresolved provenance gap does not resolve it.
2. **Script name versus regeneration command.**  The repair diff replaces
   `generated_rules.json` and `typed_rules.json` by prose naming
   `literal_srs_smoke.py`, `full_typed_srs_smoke.py`, and
   `compact_typed_rules.json`.  It supplies no CLI.  Each named generator
   requires several arguments, so `python3 <name>` fails at argument parsing.
   A charitable reconstruction with explicit rows, output, rules, and
   240-second bounds did pass: the 2,113-rule literal and 2,133-rule typed
   families regenerated; the 91-rule counter and 223-rule compact JSONs were
   byte-identical to the committed artifacts.  Thus the artifact substance is
   sound, but the claimed supplied commands are not on the page.
3. **Old-pin keeper versus current-pin repairs.**  AST inspection and the
   keeper's own printed payload agree that `PIN` is
   `a03277ade1b38b89edc7461f06bce916bc1067aa`, not the commissioned
   `d89c1ec9...`.  Its exit code gates rule counts, hashes, finite macro/counter
   semantics, and three mutations, but not `reproducibility_findings`.
   Consequently its clean exit is valid evidence for the old mathematical
   leg, never evidence that the three repairs at the later pin landed.

## Lot 4 (d) — strongest attack

The preserved current-pin leg
`harness/lot_d/repair_fidelity.py` fetches every input by `git show` at
`d89c1ec9...` and imports no author code.  It parses the wrapper with Python's
AST, walks Markdown code spans in the reverse JSON-to-document direction,
recomputes both canonical rule hashes and inventories, probes both possible
frozen source paths, and extracts the keeper's embedded pin.  Its normal run
printed:

- repaired wrapper parent path resolves;
- legacy absent-JSON names are gone and all replacement files resolve;
- compact count/hash (223), counter count/hash (91), and exact once-only
  counter inclusion all pass;
- `provenance_resolves_from_frozen_bytes: false`; and
- `keeper_checks_current_repair_pin: false`.

It exited 0 because that output successfully exhibits the attack.  Its
`--tamper` input changes an actually checked token in compact rule 0 while
leaving the embedded hash fixed; the same predicate names the SHA-256
discrepancy and exits 1.  This is structurally disjoint from both author legs:
the wrapper dynamically regenerates stage-(a) rows, while the keeper simulates
old-pin rules; neither constructs a current-pin reverse fidelity map.

The author reruns were also judged from printed output.  The wrapper exited 0
with 2,360 rows, digest reproduction, 2,360 deposit-zero mismatches, 684 stale
phase mismatches, and all three teeth.  The adopted keeper exited 0 after
13,088 exhaustive macro states, 5,176 adversarial states, 2,320 wrong carries,
8,192 counter values, and 2,952 wide edges, while printing its old-pin false
leaves.  Those passes narrow the refutation to fidelity/provenance scope rather
than the mathematical rule core.

## Lot 4 (d) — dependency check

At filing time, a path-scoped scan of the frozen route/evidence tree found
exactly `L34`, `L260`, `L261`, `L528`, and `L568`.  The committed live parent
ledger gives tiers/statuses 1, 2, 2, open, and 0, respectively, with no stale
mark; the cited rows are byte-identical between the pin and live ledger, so no
dual reading is needed.

`L34` and `L260`/`L261` occur in barrier/comparison prose. `L528` and `L568`
are identification targets or explicit statements of what the route does not
yet prove.  None is a premise on which path resolution, SHA-256 provenance,
Markdown citation fidelity, or rerun behavior depends.  Thus the open `L528`
row and tier-0 `L568` row fall within the contract's target/terminology
exception, not clause (e).  The route's separate mathematical bridge names
tier-0 M2/E-prime interfaces, but that bridge is not a premise of this
artifact-repair lot.  The dependency check therefore passes and does not cure
the direct fidelity failures.

## Lot 4 (d) — verdict

- **Wrapper-path repair:** **refutation-failed.** The path resolves from an
  archive and the whole printed rerun matches its finite claim.
- **Annotated-record conversion (literal narrow claim):**
  **refutation-failed.** The file is now an honest annotation rather than an
  assertion that an untracked scratch path is verifiable.
- **Provenance resolves (commissioned strength):** **refuted-as-stated.** No
  cited PDF exists in the frozen artifact, and the record itself admits the
  digest cannot be recomputed.
- **Rule-JSON replacement and artifact match:** **refutation-failed.** The
  replacements resolve, canonical hashes/counts pass, and reconstructed
  generators reproduce the committed compact files byte-for-byte.
- **Regeneration commands supplied:** **refuted-as-stated.** Only script names
  are present; verbatim invocations fail for missing required arguments.
- **Keeper reruns clean in its README's old-pin mathematical sense:**
  **refutation-failed.** The exact filed command exits 0 with every hard check
  true and the intentionally preserved false leaves visible.
- **Keeper verifies the current repairs:** **refuted-as-stated.** It reads
  `a03277...`, not `d89c1ec9...`, and none of its repair findings gates exit.

**Lot 4 (d) verdict: refuted-as-stated.** The wrapper and rule artifacts are
sound at their stated finite scope, but the pinned package does not resolve its
source provenance or supply the claimed regeneration commands, and its keeper
cannot verify the later repairs.

## Lot 5 (e) — restatement

The pinned page asserts the following exact return-system package for every
infinite positive corner-confined orbit other than the fixed orbit at 1.

- **C0:** depth-2 anchors recur infinitely often; an eventual depth-1 tail
  would make the positive shift divisible by every power of four.
- **C1:** at successive depth-2 anchors, writing
  `3X_k-1=2^(2r_k+4)u_k` with odd `u_k`, the integer `r_k` is exactly the
  intervening depth-1 run and
  `X_(k+1)=1+2*3^(r_k+1)u_k`.
- **C2:** continuation is losslessly equivalent to
  `1+3^(r_k+2)u_k=2^(2r_(k+1)+3)u_(k+1)`, or
  `z_(k+1)=3^(r_k+2)z_k/2^(2r_k+3)+1`; the left-hand valuation must be odd
  and at least three, and the converse constructs exactly a confined orbit.
- **C3:** every odd valuation-one candidate is classified by
  `q=v2(3y-1)`: `q=2` is the depth exit, `q=3` the gap exit, `q>=4` the
  admitted class; odd `q>=5` has the stated exact delayed exit, while even
  `q>=4` merely preserves odd shift valuation and does not admit the following
  candidate automatically.
- **C4:** the code is `2,1^r0,2,1^r1,...`; eventual zero resets and periodic
  return states are disposed of by the cited periodic mechanism, a finite
  reset word pins one cylinder modulo `2^(3K+2R+4)`, and the recurrence is an
  exact reformulation rather than a reduction.
- **F1:** every return unit is `2 mod 3`, hence `5 mod 6`, giving `z>=40` and
  `z>=160` when `r>=1`.
- **F1′:** a return-image unit is the single class
  `2^(-(2r+3)) mod 9`; this is described as a spent, cost-free 3-adic side,
  followed by the unqualified consequence that no larger 3-power modulus
  levies anything further.
- **F2:** `(r mod 2,u mod 8)` gives the displayed eight-cell complete exit
  table.
- **F3:** continuation at the next candidate is exactly `u=7 mod 8` for even
  `r` and `u=5 mod 8` for odd `r`, refined with F1 to `23` and `5 mod 24`;
  exactly one odd mod-8 class survives.
- **F4:** after F3, the remaining demand is odd `v2(L)`, asserted not to be
  determined by any fixed `2^m`, with `2^m,2^(m+1)` offered as the proof
  witnesses; immediate and delayed failure times are stated exactly.
- **G1:** zero resets occur infinitely often, because every eventual
  `r>=1` tail strictly decreases the positive integer `z`.
- **G2:** without divergence, the displayed mean-reset cap
  `(alpha+eta0)/beta` and zero-reset lower-density floor follow from the exact
  window identity and the `z>=40/160` floors.
- **G3:** the exact rate dictionary is
  `gamma_k+beta*rho_k=alpha+k^(-1)sum eps_i`; on divergence the correction is
  `o(1)`, so an existing reset mean and exponential rate determine one another.
- **D telescope and sharpness:** the logarithmic step and window identities
  include the positive deposit correction exactly; divergence forces mean
  reset at most `c=alpha/beta`, hence the stated zero-reset and depth-2 density
  floors.  The coefficient is asserted sharp for the abstract affine
  recurrence, not for an infinite integer enemy, using periodic reset words
  with rational mean below `c` (for example `[0,1,0,1,0]`).

## Lot 5 (e) — checklist

1. **Almost all upgraded to all — pass for C0–C3/F1–F3/G1–G3/D; finding in
   F1′.**  The exact statements were re-derived pointwise, but F1′ upgrades a
   mod-9 calculation to “no larger modulus ... anything further”; the exact
   mod-27 restriction below disproves that consequence.
2. **Termination-presupposing induction — not applicable.**  C0 uses infinite
   divisibility, G1 integer descent under a contrary tail hypothesis, and D a
   finite telescope; none assumes Collatz termination.
3. **Probability/averaging as proof — pass.**  “Two bits” in F3 names one of
   four residue classes; no independence or distribution premise is consumed.
4. **Circular Collatz equivalent — pass for the algebraic laws.**  C4's final
   GAP-A sentence is explicitly an equivalence, not advertised as a kill.
5. **Exceptional sets dropped — pass.**  C3 includes both odd-valuation exit
   classes and preserves the `27 -> 31` qualification.
6. **2-adic conjugacy misuse — pass.**  All checks use realized positive
   integers or finite residue rings; no shift-model transfer is used.
7. **Finite verification overreach — pass in the prose, fail in evidence
   coverage.**  The author driver labels its sweep finite, but it exercises no
   F or G clause and cannot warrant them; those clauses rest on prose proofs.
8. **Relaxed/averaged system substituted — pass with scope qualification.**
   D sharpness says explicitly that its affine witnesses need not be one
   infinite integer trajectory.
9. **Model-class transport instead of entailment — not applicable.**
10. **Finite instances made uniform — pass.**  No finite census is used to
    infer the infinite statements; the independent leg's bounds are reported
    as bounds.
11. **Consequence sentences — fail.**  F1′'s no-larger-modulus sentence is
    false as an unqualified 3-adic restriction claim; C4's “already killed by
    R3” cites a label with no definition anywhere in the frozen route tree
    (dual reading: the disposal content itself is proved on-page at the
    fixed-point corollary block, frozen lines 494–499); F4's filed proof
    witnesses violate its own return-system domain.  [Corrected at 148.5
    AUDIT: the earlier additional clause that C4's augmented-cylinder
    exponent is one bit short was unsound — under the page's own
    “(two further parity entries)” prefix semantics (L647's cylinder law),
    the exponent `3K+2R+5` and both sharpness counts verify exactly.]
12. **Sequence inventory bounds — pass.**  C/G/D quantify over the explicitly
    defined infinite return subsequence of a confined orbit.
13. **Reproducibility notes — fail.**  A fresh pinned-script run prints PASS,
    but its JSON SHA-256 differs from the committed JSON: the latter retains six
    absolute `main.collatz.g2p.gap_a` worktree paths whereas the pinned generator
    emits relative `mutations/...` paths.  [Corrected at 148.5 AUDIT: an
    earlier further sentence claimed seed 123 fails its appended `(1,1)`
    block; under the page's prefix-entry semantics seed 123 follows the
    8-entry augmented word exactly, so that sentence is withdrawn.  The
    stale-path finding stands on the committed bytes alone.]
14. **Verdict words — pass in this report.**  Every result below carries one
    full contract word.
15. **Certified brackets fail loudly — not applicable.**  There is no capped
    bracket routine.
16. **Harness has a failing input — pass for the verifier leg.**
    `--tamper-f2` changes the checked even-`r`, `u=7 mod 8` cell, prints the
    mismatch, and exits 1.
17. **Dedupe-before-testing discipline — not applicable.**  No ensemble
    significance claim occurs.
18. **Evidence-tests-its-own-clauses discipline — fail for the frozen author
    gate.**  `return_system.py`'s result contains C3, C1/C2, D, E and a bounded
    reset sweep, but no F1–F4 or G1–G3 result.  It would still print the same
    PASS line if those page clauses were false.

## Lot 5 (e) — weakest steps

1. **F1′ beyond mod 9.**  The recurrence gives more, not less.  Modulo 27,
   `2^(2r_(k+1)+3)u_(k+1)` is `19` when `r_k=0` (because
   `u_k=2 mod 3`) and `1` when `r_k>=1`.  Thus the next unit occupies a proper
   subset of the three lifts of its forced mod-9 class.  Exact transitions
   `(0,47)->(0,53)` and `(1,5)->(0,17)` give the same next class `8 mod 9` but
   the forced lifts `26` and `17 mod 27`.  The mod-9 proof cannot support the
   following no-larger-modulus sentence.
2. **F4's domain.**  Here `L=1+3^(r+2)u`, hence every allowed `L` is `1 mod 9`.
   The filed pair `2^m,2^(m+1)` cannot both be `1 mod 9`, so it proves
   non-congruence only on unrestricted integers, not on the theorem's return
   states.  The independent leg found valid allowed units with every exact
   valuation 3 through 14, showing the underlying assertion is plausibly
   repairable, but that is a new proof and does not erase the frozen gap.
3. **C4's dangling `R3` citation, with its dual reading.**  C4's disposal of
   eventually-zero reset streams reads "already killed by R3", and `R3`
   occurs exactly once in the entire frozen route tree — at that consumption
   site, with no definition, no link, and no other `R3` anywhere on the
   1800-line page.  As filed, the disposal arm rests on an unresolvable
   citation at the pin.  Dual reading, owed and filed: the disposal content
   is proved on-page two sections earlier (frozen lines 494–499 — the
   letter-2 branch map's fixed point is `−5 < 0`, so "no confined positive
   orbit has an eventually constant code", stated there as "the
   constant-pattern case of Theorem B in one line"), and B″'s exhibit
   independently recovers the `−5` fixed point; under that reading the
   defect is citation hygiene, not a missing proof.  [Corrected at 148.5
   AUDIT: this step previously claimed C4's augmented-cylinder exponent is
   one bit short (full code 379 modulo `2^9` against the filed `2^8`).
   That attack computed the exact-terminal-gap object — a 9-parity-entry
   condition the page never claims.  The page's own words "(two further
   parity entries)" and its sole dependency L647's prefix-cylinder law fix
   the 8-entry prefix word, which IS one class modulo `2^8` (residue 123
   follows it; verified with zero violations across 123 mod `2^8` up to
   `2^14`), sharp at that modulus.  The coarse counts (one class at `2^7`,
   exactly two lifts at `2^8`) in fact CONFIRM the frozen sharpness
   sentence.]

## Lot 5 (e) — strongest attack

The preserved independent leg uses algebraic `(r,u)` generation, exhaustive
valuation-one residues modulo `2^12`, and rational-function reset-word
composition rather than the author's forward seed/orbit sweep.  Its normal run
printed:

```text
LOT E INDEPENDENT PASS WITH FINDINGS: 2331 algebraic states, 388 sustaining edges, 1024 backward residue classes, 1364 symbolic reset words; C4 coarse/lift/full counts=(1, 2, 1); mod-27 lifts (0, 26)/(1, 17); 12 valid F4 salvage witnesses; undefined R3 occurrences=1; stale absolute JSON paths=6.
```

The strongest hit is F1′'s consequence sentence: the two exact transitions
`(0,47)→(0,53)` and `(1,5)→(0,17)` land in the same forced class `8 mod 9`
but occupy only the lifts `26` and `17 mod 27`, selected by whether the
previous reset is zero — an exact larger-modulus spent-side restriction that
the frozen "no larger modulus in the 3-direction" sentence denies (as an
unqualified restriction claim).  Second, F4's two proposed witnesses
`2^m, 2^(m+1)` cannot inhabit the stated domain: every allowed
`L = 1 + 3^(r+2)u` is `1 mod 9`, and consecutive powers of two cannot both
be `1 mod 9` — the frozen one-line proof does not prove its theorem on the
theorem's own states.  Third, path-scoped search finds `R3` exactly once, at
C4's consumption site and nowhere as a definition (the dual reading — the
disposal content proved on-page at frozen lines 494–499 — is filed in the
weakest-steps section).  Finally, fresh generation and committed JSON hash
to different bytes because the committed file contains six machine-local
paths.  [Corrected at 148.5 AUDIT: this section previously led with a C4
"one-bit-short cylinder" counterexample; that attack computed the
exact-terminal-gap object rather than the page's 8-parity-entry prefix
word, whose `2^8` pin and sharpness counts verify exactly — the leg's
printed `C4 coarse/lift/full counts=(1, 2, 1)` are true of the two distinct
objects and the coarse/lift counts confirm the frozen sentence.]  The
author gate itself did rerun clean at 18 census bits (131,071 odd seeds,
2,897 sustaining edges and windows, maximum four-edge window, 3/3 mutations
red), so no stronger claim is made about its covered C1/C2/C3/D finite
checks.

## Lot 5 (e) — dependency check

The path-scoped ID inventory over frozen C/F/G/D and all of
`return_system.py` finds only `L647`, in the script's out-of-lot Theorem-E scope
string.  At filing time `git show main.collatz.g2p:math/lemmas.md` lists L647
`proved`, tier 1, with no stale mark.  The pinned and live ledgers have the same
SHA-256, `8cec480694ebdd3e2ec635ed103b0c992a65fa88701bb08f513917ab02d13393`,
so no dual reading is needed.  The internal name `R3` is not an L-id dependency
and is undefined; that is a C4 proof failure, not a ledger edge to paper over.

## Lot 5 (e) — verdict

**Lot 5 verdict: refuted-as-stated.**  The package falls on F1′'s false
unqualified larger-modulus consequence, F4's out-of-domain proof witnesses,
C4's unresolvable `R3` citation (dual reading filed), clause-blind evidence,
and stale committed JSON.  [Corrected at 148.5 AUDIT: the previously leading
ground — a C4 one-bit cylinder counterexample — was unsound and is
withdrawn; see the weakest-steps and strongest-attack corrections.  The
priority-6 addendum radio `61591BC7` that carried it is withdrawn by
correction radio `B7622D70`, same iteration.]
The following per-result rulings preserve the parts that survived:

- C0 — **refutation-failed**.
- C1 — **refutation-failed**.
- C2 — **refutation-failed**.
- C3 — **refutation-failed**.
- C4 — **refuted-as-stated** strictly on the unresolvable `R3` citation in
  its disposal arm, with the dual reading filed: the disposal content is
  proved on-page (frozen lines 494–499), so under the redundancy reading
  the defect is citation hygiene and C4 otherwise stands — its cylinder
  law, driver-exponent sentence, and sharpness counts verified exactly at
  audit.  [Corrected at 148.5 AUDIT: the earlier `2^9`-vs-`2^8` ground is
  withdrawn as a misreading of the page's parity-entry semantics.]
- F1 — **refutation-failed**.
- F1′ — **refuted-as-stated** (the exact mod-27 restriction contradicts the
  no-larger-modulus consequence).
- F2 — **refutation-failed**.
- F3 — **refutation-failed**.
- F4 — **refuted-as-stated** as proved (the only filed witnesses lie outside
  the defined `L`-domain; the harness separately corroborates a repair route).
- G1 — **refutation-failed**.
- G2 — **refutation-failed**.
- G3 — **refutation-failed**, reading “density” as lower density as in D; a
  literal natural-density reading is not established.
- D telescope with abstract-affine sharpness — **refutation-failed**.

## Independence

- **Committed-clean/no merge:** the 148.5 PREPARE run printed nothing for
  `git status --porcelain`, found no `MERGE_HEAD`, and printed nothing for
  `git log --merges main.collatz.g2p..HEAD`.  All execution writes after that
  check are confined to this node's seed.
- **Merge-base:** the 148.5 `git merge-base HEAD main.collatz.g2p` printed
  `d89c1ec9aba791c8e7fdc355204e46a030fc7fde`, unchanged from the recorded first
  isolation check.
- **Pin resolution and frozen read:** `git cat-file -e` resolved the literal
  pin; `git archive <pin> | tar -t` printed entries.  Lot (e)'s entire named
  route tree was then extracted anew with `git archive` and its file inventory
  printed before subject reading.  No mathematical working-tree byte was used.
- **Subscriptions:** the 148.5 `fractal radio subs` output was exactly the CSV
  header `sub_id,node,target,channel,created_at` and no data row.  No
  subscription was created before or after verdict filing.
- **Inbox UUID log:** zero arrivals at PREPARE, each PLAN/EXECUTE start, and
  all five verdict boundaries.  The 148.5 EXECUTE metadata listing printed
  `0 unread (0 total; --all shows everything)` and `[]`.  No body was opened;
  there are no UUIDs to list.

## Harness index

- Preserved disjoint exact-arithmetic leg:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/independent_arithmetic.py`

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/independent_arithmetic.py
  ```

- Preserved frozen-byte fail-open attack:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/evidence_gate_attack.py`

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_a/evidence_gate_attack.py
  ```

- Author-rerun orchestration and printed outputs:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/prev/archived_before_148_2/run_author_evidence.py`
  and `.fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/prev/archived_before_148_2/author_runs/`.

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/prev/archived_before_148_2/run_author_evidence.py
  ```

- Preserved Lot (b) structurally disjoint exact boundary leg:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_b/beta_one_counterexample.py`
  with its discipline and disjointness record at
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_b/README.md`.

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_b/beta_one_counterexample.py
  ```

  Discrimination input (must exit 1):

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_b/beta_one_counterexample.py --tamper-y2 11
  ```

- Frozen L645 author gates and their exact reruns (printed artifacts are under
  `.fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/author_runs/`):

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/frozen/math/wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/frozen/math/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py --head-bits 13 --forward-t-max 14 --post-event-rows 4 --output .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/author_runs/event_law.json
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/frozen/math/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_law_driver.py --head-bits 13 --forward-t-max 14 --post-event-rows 4 --mutate-omit-drop --output .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/author_runs/event_law_mutation.json
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/frozen/math/wall/wallb/d2_d3/L645_drift_threshold/evidence/event_pair_main.py
  ```

- Preserved Lot (c), c1 structurally disjoint exact leg and discipline record:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c1_independent.py`
  and `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/README.md`.

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c1_independent.py
  ```

  Failing input:

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c1_independent.py --tamper
  ```

- Preserved Lot (c), c2 forward-definition disjoint exact leg:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c2_forward_definition.py`.

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c2_forward_definition.py --seed-max 5001 --orbit-cap 10000
  ```

  Failing input:

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_c/c2_forward_definition.py --seed-max 5001 --orbit-cap 10000 --tamper
  ```

- Frozen Lot (c) author gates (printed outputs under
  `.fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/author_runs/`; these
  reruns are targets, not disjoint legs):

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/pinned/math/g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/evidence/main.py
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/pinned/math/spine_potential/L528_g2_prime_top_density_kill/leads/pd_predecessor_closure/evidence/main.py
  ```

- Preserved Lot (d) structurally disjoint current-pin fidelity leg and
  discipline record:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_d/repair_fidelity.py`
  and `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_d/README.md`.

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_d/repair_fidelity.py
  ```

  Failing input (must name the compact-rule SHA-256 discrepancy and exit 1):

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_d/repair_fidelity.py --tamper
  ```

- Frozen Lot (d) author wrapper and adopted keeper reruns (targets, not the
  disjoint leg), after extracting the route tree at `d89c1ec9...` under
  `tmp/execute/pinned/`:

  ```sh
  cd .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/pinned/math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/evidence/stage_b
  python3 run_fresh_stage_a.py --timeout-seconds 240
  cd verify_lots
  python3 independent_lot1.py --output lot1_fresh.json --max-exhaustive-d 7 --max-orbit-d 192 --counter-max 8191
  ```

- Charitably reconstructed, bounded Lot (d) regeneration commands (the frozen
  prose does not itself supply these arguments):

  ```sh
  cd .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/pinned/math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/evidence/stage_b
  python3 literal_srs_smoke.py --rows fresh_stage_a_rows.jsonl --timeout-seconds 240 --output literal_verdict_fresh.json --rules literal_rules_fresh.json
  python3 full_typed_srs_smoke.py --rows fresh_stage_a_rows.jsonl --timeout-seconds 240 --output typed_verdict_fresh.json --rules typed_rules_fresh.json
  python3 binary_counter_smoke.py --timeout-seconds 240 --output binary_counter_verdict_fresh.json --rules binary_counter_rules_fresh.json
  python3 compact_typed_srs_smoke.py --rows fresh_stage_a_rows.jsonl --typed-arithmetic-rules typed_rules_fresh.json --counter-rules binary_counter_rules_fresh.json --timeout-seconds 240 --output compact_typed_verdict_fresh.json --rules compact_typed_rules_fresh.json
  ```

The preserved harness READMEs state exact-arithmetic discipline, algorithmic
disjointness, finite bounds, and the input that makes each verifier leg go red.

- Preserved Lot (e) structurally disjoint coordinate/residue leg and discipline
  record:
  `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_e/independent_return_system.py`
  and `.fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_e/README.md`.

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_e/independent_return_system.py
  ```

  Real failing input (must name the even-`r`, `u=7` F2 cell and exit 1):

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/harness/lot_e/independent_return_system.py --tamper-f2
  ```

- Frozen Lot (e) author gate rerun (target, not the disjoint leg), after the
  pinned route extraction:

  ```sh
  python3 .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/frozen/math/spine_potential/L528_g2_prime_top_density_kill/routes/gap_a_mod8_branch_criterion/evidence/return_system.py --census-bits 18 --output .fractal/main.collatz.g2p.verify_g2p_pool9/tmp/execute/author_run/return_system.json
  ```
