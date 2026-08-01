# Pooled verification report: reach wave

## Header

- **Verify vehicle:** `main.collatz.g1.verify_reach_wave`
- **Commissioning branch:** `main.collatz.g1`
- **Frozen commit:** `954d33f7f03e144c53c212891828b36ecd614985`
- **Read mechanism:** committed bytes extracted with `git archive` into the
  node's scratch tree; no claim or proof page was read from a mathematical
  working tree.
- **Frozen subject:**
  `math/g1_tower/L602_quasi_affine_reach_package/` whole, including
  `_index.md` and `evidence/` (`main.py`, `reach_cell.py`,
  `threshold_chart.py`, `resolve_reach_verify.py`,
  `audit_k4_reach.py`, and the evidence index).
- **Second frozen subject:**
  `math/g1_tower/L603_collapse_no_cancellation/` whole, including
  `_index.md` and `evidence/` (`main.py`,
  `no_cancellation_proof.py`, and the evidence index).
- **Third frozen subject:**
  `math/spine_potential/L527_g1_tower_kill/leads/anchor_free_zone/` whole,
  namely `_index.md`, `evidence/_index.md`, and `evidence/main.py`.
- **Fourth frozen subject:**
  `math/spine_potential/L527_g1_tower_kill/leads/clearance_carry_transport_obstruction/`
  whole, namely `_index.md`, `evidence/_index.md`,
  `evidence/compatibility_transport_check.py`,
  `evidence/independent_transport_audit.py`, and `evidence/main.py`.
- **Fifth frozen subject (WELDLOT, two-page child lot):**
  `math/spine_potential/L527_g1_tower_kill/leads/weld_deficit_certificate/`
  whole (`_index.md`, `evidence/`, and `evidence/fpt/`) and
  `math/spine_potential/L527_g1_tower_kill/leads/rooted_growth_certificate/`
  whole (`_index.md`, `evidence/`, `evidence/util/`, and
  `evidence/certificates.json`).
- **Frozen mint-fidelity baseline:**
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/_index.md`,
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/derivation.md`,
  and
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/`.
- **Frozen R2 citation read for L603:**
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index.md`
  and its `derivation.md`, extracted separately from the same pin.
- **Frozen and verdict-time citation cards read for FREEZONE:**
  `math/g1_tower/L308_tower_ledger/_index.md`,
  `math/g1_tower/L521_lock_pinch_package/_index.md`,
  `math/g1_tower/L577_anchor_clearance_reduction/_index.md`,
  `math/g1_tower/L578_clearance_financing_cap/_index.md`,
  `math/g1_tower/L328_rhin87_effective_measure/_index.md`, and
  `math/g1_tower/L600_post_tape_universality/_index.md`.
- **Additional frozen and verdict-time citation cards read for CARRYSTRIP:**
  `math/g1_tower/L379_break_rewrite_dissolved/_index.md` and
  `math/g1_tower/L601_tape_infinitude_form/_index.md`; the L308, L328, L521,
  L577, L578, and L600 statement pages listed above were re-read for this row.
  The batch-internal `anchor_free_zone/_index.md` was read separately at the
  pin.
- **WELDLOT citation surfaces:** the L577 and L600 cards listed above were
  re-read path-specifically at the pin; the Krasikov--Lagarias PDF's named
  library path was checked for existence only. The cited uncarded leads and
  routes were classified from the two subject pages and were not opened, per
  the sealed-verifier fence.
- **Frozen ledger context:** `math/lemmas.md` at the pin.
- **Governing audit pages read:** `wiki/nodes/verify.md` (report contract and
  canonical checklist), `wiki/approach_vetting.md` (dedupe-before-testing),
  and `wiki/nodes/node_authoring.md` (evidence-tests-its-own-clauses).
- **Verdict-time ledger read:** `git show main.collatz.g1:math/lemmas.md`,
  saved read-only in node scratch for the row-specific dependency check.
- **Independent harness:**
  `.fractal/main.collatz.g1.verify_reach_wave/harness/L602CARD/`; exact rerun
  commands, arithmetic discipline, disjointness, failing inputs, and captured
  outputs are in its `README.md` and `out/` directory.
- **Second independent harness:**
  `.fractal/main.collatz.g1.verify_reach_wave/harness/L603CARD/`, with the
  exact Step-2 counterexample, author-driver blindness probe, full-box
  structurally disjoint oracle, mutation tests, rerun commands, and captured
  outputs.
- **Third independent harness:**
  `.fractal/main.collatz.g1.verify_reach_wave/harness/FREEZONE/`, containing
  the exact cap counterexample, per-family mutation gates, a downward-search
  reproduction, the independent census, the saturation family, scope audit,
  boundary control, exact rerun commands, and captured outputs.
- **Fourth independent harness:**
  `.fractal/main.collatz.g1.verify_reach_wave/harness/CARRYSTRIP/`, containing
  the maximal-run block-jump reproduction, exact proof-surface audit, full
  checker/aggregator mutation battery, static arithmetic/scope inventory,
  saturation family, exact rerun commands, named failing inputs, and captured
  outputs.
- **Fifth independent harness:**
  `.fractal/main.collatz.g1.verify_reach_wave/harness/WELDLOT/`, containing
  the forward-absolute orbit/census oracle, explicit-forward reverse-tree
  oracle, checker mutation battery, scope audit, saturation family, exact
  rerun commands, named failing inputs, and captured outputs.

## Independence

The four isolation facts were read from command output, not inferred.

1. **Committed-clean/no-merge guard.** At PREPARE, `git status` showed no
   committed-project change (only this node's expected untracked seed/home),
   `.git/MERGE_HEAD` was absent, and
   `git log --merges main.collatz.g1..HEAD` printed nothing. No upstream merge
   has been run.
2. **Merge base.** `git merge-base HEAD main.collatz.g1` printed
   `21a3ffc55c635152807a250fe426dfdf131ce3bf`, the first-iteration invariant.
3. **Pin and archive.** `git cat-file -e
   954d33f7f03e144c53c212891828b36ecd614985` succeeded. `git archive` from
   that pin extracted 52 files covering the docket, fidelity source, and pin
   ledger into the node scratch tree. All audited artifact bytes came from that
   extraction. For L603's cited R2 paragraph, a second path-scoped `git
   archive` from the same pin extracted the ramp lead's seven committed files;
   no working-tree mathematical page was read.
   For FREEZONE a further fresh path-scoped `git archive` extracted exactly its
   three committed files into `tmp/execute/pin_freezone_124_2`; the citation
   cards were read only with path-specific `git show` at the pin and parent tip.
   For CARRYSTRIP another fresh path-scoped archive extracted exactly five files
   into `tmp/execute/pin_carrystrip_124_3`: its 227-line page, 40-line evidence
   index, and the 417-, 244-, and 64-line Python files. Citation pages were read
   only by path-specific `git show` at the pin and parent tip.
   For WELDLOT a fresh path-scoped `git archive` extracted only the two named
   child directories into `tmp/execute/pin_124_4`; all statement, evidence,
   and certificate bytes used for that row came from this extraction.
4. **Radio isolation.** Before any feed read, auto-wired subscription rows 365
   and 366 were removed. At first PLAN and again at EXECUTE,
   `fractal radio subs --json` printed `[]`. The inbox metadata printed
   `0 unread (0 total)` and `[]`; there are no arrival UUIDs. No inbox body or
   feed was opened, and no subscription was added. The seal therefore remained
   intact.

Outbound-only records do not compromise the seal: seed-defect notice
`0BF3C041`; the initial mathematical and evidence-gating findings
`6776BBD1` and `FFB8CEC6`; their fresh-session reproductions `483E741A` and
`EC37666F`; and dependency finding `A991C291` were sent to the commissioning
parent. The printed-scope finding was sent as `8C5F8E09`. No inbound message
was opened in making those sends. The false exact-arithmetic finding was sent
as `8FFAB130`. L603 findings were sent outbound as `F7A37B6D` (load-bearing
dependency), `D829163B` (whole-card clause coverage), `1CDCD68B` (the exact
Step-2 valuation counterexample), and `39B6F321` (the frozen driver's blindness
to that counterexample). The alternate 2-adic repair of the bare theorem was
sent as `4FB115E8`.
FREEZONE findings were sent outbound as `4EDD0B84` (the capped exact-window
counterexample), `727936C6` (ungated computed results), `86B52039` (missing
census coverage), `5E3DFFFA` (the zero odd-clock consequence boundary), and
`62607109` (the advertised anchor-count scope error).
The driver-local usage-path finding was sent as `16736927`.
The CARRYSTRIP findings were sent outbound as `145CE2D9` (undefined scalar in
the universal proof), `720CA380` (absent proof artifact named by the checker),
`500F259A` (the survivor-face wording and exact seed-49 witness), `F2DF44CD`
(ungated computed results), `71E65A37` (nested-PASS aggregator bypass),
`2F875496` (failed batch-internal edge), and `344B7AFE` (L600 dependency dual
reading). The unwatched L328 lower-bracket clause was sent as `45D217EC`.
WELDLOT findings were sent outbound as `4EB56D3D` (false exact-arithmetic
scope and certificate inventory), `7A93961F` (232-billion frontier coverage
gap), `E585BB71` (tautological prefix-length checker), `2B9D50CE` (filed
depth-1900 timeout failure), `94BBDED1` (the exact seed-737 designed-chain
counterexample), `FEC2AD3C` (53-versus-55 check inventory), and `A345E599`
(the initial independent census report).  The exact record-post-tape
counterexample was sent as `1BE62014`; `BDEC67E3` explicitly superseded
`A345E599`'s mislabeled dictionary with the corrected census diagnosis and
three counterexamples. The first-beam
timeout, with the second beam's successful contrast, was sent as `AE38A507`.
The inbox remained `0 unread (0 total)` with no arrival UUIDs, and the
subscription table remained `[]` throughout the row.

After all five verdicts had been filed and committed at `e9a99ed1`, one
commissioning-parent reply arrived: UUID `556F0849`, priority 6, from
`main.collatz.g1`, at 2026-08-01T00:40:12Z, subject “Re: weldlot
delivered+committed; audit entry pending; finish gated to next iteration”. It
was read only in the re-armed closeout iteration, after the verdict-time inbox
seal had ended. The closeout PREPARE re-check again read all four isolation
facts green from command output: `git status --porcelain` was empty; `git
rev-parse -q --verify MERGE_HEAD` exited 1 and the parent-to-HEAD merge log was
empty; the merge base remained
`21a3ffc55c635152807a250fe426dfdf131ce3bf`; pin
`954d33f7f03e144c53c212891828b36ecd614985` resolved; and the subscription
table stayed empty — `fractal radio subs` printed its header only at that
re-check, and the `--json` form printed `[]` at the later closeout seats.

## L602CARD (a) Restatement

The subject is the whole L602 card plus two audit surfaces: fidelity to its
source lead and whether its evidence actually gates every cited result.

An eventually quasi-affine positive block schedule is a parity word

\[
w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}\cdots,
\qquad
d_{Kn+s}=a_sn+b_s,\quad g_{Kn+s}=c_sn+e_s,
\]

after a finite prefix, where every run and gap is positive, the slopes are
nonnegative, and $A=\sum_s a_s>0$. Put $C=\sum_s c_s$ and $M=A+C$, use the
card's cumulative quantities \(\alpha_s,\beta_s\), and set

\[
\psi_s=3a_s-2\alpha_s,\quad p_s=\alpha_s+a_s,
\quad L_s=M+\psi_s-2(B+E),
\quad \kappa_s=3b_s-2\beta_s.
\]

The card asserts the following package.

1. **Theorem C.** Under exactly the named grammar—block telescope, optional
   termwise Mersenne split, finite residue partition, recognition as
   $Cz^nq^{-\binom n2}$ at one modulus, and q-difference aggregation—a
   positive schedule has a finite rational Tschakaloff collapse if and only if
   it is eventually affine on finitely many residue classes. The modulus is
   $q=3^A/2^{A+C}$, and the displayed collapse is

   \[
   \nu(w)=-1-\sum_sX_s\{2^{e_s}T_q(2^{c_s}z_s)-T_q(z_s)\}.
   \]

   Its negative direction is only a syntactic statement about those moves, not
   a claim excluding other theta/Mahler representations. Positivity is said to
   force the common quadratic coefficient; arbitrary finite termwise monomial
   decompositions are said not to enlarge the class; threshold failure must use
   an orbit-minimal presentation; and the unsplit Bang/Zsigmondy track is
   explicitly fenced as the highest-risk joint.
2. **Lemma A.** At residue $s$, the exact anchor score is
   $B_{Kn+s}=-Mn^2+L_sn+\kappa_s$.
3. **Lemma B.** The eventually-pd residues are exactly those satisfying the two
   displayed lexicographic families: same-period later residues, and every
   residue one period later. At least one residue qualifies; away from the tie
   loci the set depends only on slopes.
4. **Lemma C.** At a pd anchor the clearance is asserted eventually to equal
   $Q=\sigma^*(s)n+\tau^*(s)$, where

   \[
   \sigma^*(s)=2p_s+
   \max\left(\max_{s'>s}\psi_{s'},\ \max_{s'}\psi_{s'}-2M\right).
   \]

5. **Theorem R.** DIV* holds exactly when
   $3^A>2^{A+C}$, equivalently $C/A<\log_2(3)-1$; the reverse direction
   uses the exact block carry recursion. H1, in L577(E)'s tending sense, holds
   exactly when every eventually-pd residue has \(\sigma^*(s)>0\). The card
   further says both decisions are finite integer computations in slopes alone.
6. **Corollary.** For $\rho=A/M$, $\lambda=\log_2 3$, and
   `rate` $=\lambda\rho-1$, the named VW hypothesis is arithmetically
   equivalent to

   \[
   \text{rate}<\frac{\Gamma(\ell,0)}{1-\Gamma(\ell,0)},
   \qquad
   \log_3 2<\rho<\frac1{\lambda(1-\Gamma(\ell,0))},
   \]

   a window of width $O(1/\ell)$ above the sharp DIV* floor, with $\ell$
   read from an orbit-minimal presentation.

The no-irrationality fence is part of the subject: no irrationality conclusion
or VW-conditional family is minted on this card. The four copied evidence
drivers are represented as checking 407 schedules, the exact threshold chart,
the census `(3246,219,3027,1464)` with tie/doubling probes, and fresh K=4
ground; `main.py` is represented as gating every such result. Mint fidelity
requires all of the above to have exactly the source lead's strength and fences.

## L602CARD (b) Checklist

Each checklist label below is quoted from the canonical checklist.

1. **“almost all” quietly upgraded to “all” — no instance found.** The
   eventually-pd quantifier is handled residue-by-residue after a
   schedule-dependent cutoff, and the finite sweeps are expressly fenced as
   finite evidence. The landed Lemma-C error is instead an omitted floor.
2. **induction that presupposes termination — not applicable.** No Collatz
   termination induction occurs; the finite telescopes and period comparisons
   use explicit bounds.
3. **probabilistic or averaging heuristics presented as proofs — no instance
   found.** Random schedules are labeled evidence, not proof.
4. **circular use of a statement equivalent to Collatz — no instance found.**
   The card classifies a named representation mechanism and derives positional
   criteria; it does not use TIF* to conclude TIF* or Collatz.
5. **exceptional sets dropped from density arguments — not applicable.** The
   density corollary is exact algebra for a fixed quasi-affine schedule, not a
   density-one orbit argument.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
   — no instance found.** The card remains on parity words/2-adic seeds and
   explicitly makes no positive-integer or irrationality conclusion.
7. **finite verification (~2^71) cited as more than base-case coverage — no
   canonical overreach found.** The prose says the sweeps prove nothing
   eventual. Their separate clause/gating mismatch is recorded under items 13
   and 16.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not applicable.** The R.1 argument uses the exact carry recursion;
   no averaged orbit substitutes for the word.
9. **Model-class transport instead of entailment — no instance found.** The
   negative face is expressly syntactic and limited to a stated move grammar;
   it does not infer transcendence or non-representability outside that
   grammar.
10. **Uniformity over an infinite family asserted from finitely many instances
    — no instance found.** The $O(1/\ell)$ bound follows from the displayed
    closed function of $\ell$, not the twelve-row chart, and the card does not
    claim the finite schedule sample proves uniformity.
11. **Consequence sentences are claim surfaces — finding.** The
    divergence-rate reformulation itself survives direct algebraic attack, but
    the evidence consequence “independent census implementation producing
    `(3246,219,3027,1464)`” does not survive a gating attack: the program
    accepts and aggregates `(3249,219,3027,1464)` as green.
12. **Sequence quantifiers carry inventory bounds in the claim text — passes
    this check.** The inventory is a fixed finite period (K), its residues,
    positive intercepts, nonnegative slopes, and an eventual tail; the
    orbit-minimality caveat accompanies threshold-failure readings.
13. **Reproducibility notes are claims — finding.** The unmodified rerun
    reproduced every printed count, but a computed-count mutation made
    `census_match=False` while the driver and `main.py` both exited green. The
    note that `main.py` gates the cited census is false. The literal coverage
    note is also false: among 162800 raw anchors in the 407 schedules, the
    driver makes 162393/83215/71648 Lemma-A/B/C queries and raw H1/DIV probes
    only six schedules, not A-C/R “at every anchor.” In the K4 driver, 145600
    is the raw/Lemma-A inventory; B and C receive only 6240 and 3252 anchor
    queries, and R.1 receives 20 schedule probes. Finally, the independent
    driver's “all exact integer/rational arithmetic” note is false: theta
    containment converts to floats and adds a `2e-6` cushion, accepting a
    displayed value outside its own certified bracket.
14. **Verdict words spelled in full — not applicable to the frozen card.** It
    contains no verifier verdict; this report uses the full mandated word in
    its verdict section.
15. **Certified-bracket functions fail loudly — finding.** The rational
    log/square-root enclosure constructors have fixed formulas and the
    `threshold_chart.py` certificate reversal runs red. But the copied
    `resolve_reach_verify.py` does not enforce its bracket: changing
    `theta_1` to `-0.020440500000`, below the displayed lower endpoint
    `-0.020439613`, still prints `contained=True` and exits green because the
    caller converts to floats and adds a `2e-6` tolerance.
16. **A harness leg with no failing input is decoration — finding.** The cited
    census is such a leg: `census_match` is computed and printed but never
    contributes to `failures`. The same driver also contains the literal
    tautology `assert ... or True` in its horizon “sanity” check. In contrast,
    mutations of each genuinely gated entry point did produce red runs.

Pointed-elsewhere checks (recorded here but not substituted for checklist
items): the dedupe-before-testing rule is not triggered because no statistical
significance claim over a forward-orbit ensemble is made; the q-orbit count is
explicitly deduplicated. The evidence-tests-its-own-clauses rule **fails** in
two places: the drivers test the corrected `max(0, ...)` clearance rather than
the card's unfloored Lemma C, and the exact census comparison cannot turn the
aggregate red. The gating genre was generalized across all five L602 entry
points by `mutation_gate_test.py`.

## L602CARD (c) Weakest steps

1. **Clearance floor.** L577(B) gives

   \[
   Q_{n,s}=\max\left(0,\max_{(j,s')\text{ later}}
   \{\sigma(s,s',j)n+\tau(s,s',j)\}\right).
   \]

   Once the maximizing affine branch is stable, this becomes
   `max(0, sigma*(s)n+tau*(s))`, not the card's unfloored affine equality
   when \(\sigma^*(s)<0\). The source derivation starts from the correct outer
   maximum and drops it in the next “hence.”
2. **Negative face of Theorem C.** On split streams, exact 2- and 3-adic
   valuations make cumulative runs/gaps quadratic quasi-polynomials, and
   positivity equalizes their quadratic coefficients. On an unsplit stream the
   argument invokes Bang/Zsigmondy to bound gap lengths, then asserts a
   deterministic finite-state transition across residue classes. This is the
   least explicit classification step and is correctly fenced as high risk;
   no counterexample to it was found in this pass.
3. **R.1 reverse direction.** When $3^A<2^{A+C}$, the exact block
   multiplier products decay super-exponentially. Unrolling
   $u\leftarrow\theta u+(1-2^{-g})$ keeps $P_NS_N=u-1$ bounded while
   $P_N\to0$, so DIV* fails. The inequality and endpoint quantifiers survived
   re-derivation; the remaining external dependence is the card's declared
   L601 input.

## L602CARD (d) Strongest attack

The strongest mathematical attack is an exact pair of counterexamples to
Lemma C. First take the valid period-one positive schedule

\[
d_i=i+1,\qquad g_i=2i+1
\quad ((a,c,b,e)=(1,2,1,1)).
\]

Direct cumulative sums, without the author's symbolic implementation, give

\[
R_i=\frac{3i^2+i}{2},\qquad
B_i=3d_i-2R_i=-3i^2+2i+3,qquad
B_{i+1}-B_i=-6i-1<0.
\]

Thus every anchor is pd and the largest future score occurs at the next
anchor. L577(B) then gives exactly

\[
Q_i=\max(0,2(R_i+d_i)+B_{i+1})=\max(0,4-i),
\]

so $Q_i=0$ for every $i\ge4$. But the card's displayed coefficient is

\[
\sigma^*(0)=2a+(3a-2(a+c))=3a-2c=-1.
\]

No fixed $\tau^*(0)$ can make $0=-i+\tau^*(0)$ for all large $i$.
`disjoint_clearance_counterexample.py` reproduces this with exact integers and
prints `REFUTATION_REPRODUCED=True`; the control `(a,c,b,e)=(1,0,1,1)` exits 1
because there the direct difference is the claimed positive slope.

To remove even a possible convention question about `max` over an empty set,
the harness also checks the period-two schedule with all intercepts one,
`a=(0,1)` and `c=(2,0)`. For residue `s=0` the later-residue set contains
`s'=1`. Direct cumulative sums give

\[
R_{2n}=\frac{3n^2+5n}{2},\quad
B_{2n}=-3n^2-5n+3,\quad
B_{2n+1}=-3n^2-6n-1.
\]

The whole score sequence is strictly decreasing because the alternating
differences are `-n-4` and `-5n-4`; hence every anchor is pd. Direct L577(B)
gives `Q_(2n)=max(0,1-n)`, eventually zero, whereas the card formula gives
`sigma*(0)=max(-1,-6)=-1`. The output records
`K2_REFUTATION_REPRODUCED=True` before its overall true closing line.

An independent audit-surface attack also lands. Mutating the computed census
accumulator to add one per period changes the output to 3249 and prints
`match_converge=False`, but `resolve_reach_verify.py` still exits 0 with
`CHECKS=all stated checks passed`; frozen `main.py` accepts it and reports all
four drivers green. This is preserved in
`out/mutation_main_accepts_decorated_census.txt`. Mutations to actual gated
clearances, certificates, scores, and `main.py`'s computed closing line all
turned red, isolating the defect to the advertised census gate rather than the
mutation procedure.

The printed scope was attacked separately by reconstructing the exact driver
loops. `scope_inventory.py` reports 162800 raw anchors against
162393/83215/71648 A/B/C queries and six raw H1/DIV schedule probes in
`reach_cell.py`; for `audit_k4_reach.py` it reports 145600 raw anchors but only
6240 B queries, 3252 C queries, and 20 R.1 schedule probes. Thus the card's
literal “Lemmas A-C and Theorem R at every anchor of 407 schedules” note is
not a truthful description of the computation, independently of whether the
finite samples support the candidate formulas.

The claimed arithmetic model also failed a direct mutation. The copied
independent driver describes all checks as exact integer/rational arithmetic,
but its theta-containment branch uses `float(tlo)`, `float(thi)`, and a
`2e-6` cushion. The mutation transcript displays a proposed theta value below
the driver's own certified lower endpoint while still reporting
`contained=True` and closing green. This is preserved in
`out/mutation_resolve_float_bracket_decoration.txt`.

Mint fidelity itself survives attack: the card reproduces the source lead's
scope, including the same erroneous Lemma-C equality, the syntactic-negative
fence, the orbit-minimality caveat, and the unsplit-risk hedge. The four copied
drivers are byte-identical. A path-scoped text sweep found no affirmative
irrationality conclusion or VW-conditional family on the card; its mentions of
irrationality are fences saying those conclusions remain on the lead.

The required saturation boundary probe independently checked exact finite
cylinder and local-telescope identities on `2^64-1`, `2^64-3`, and `2^64-5`.
Those algebraic legs pass and do not repair the false eventual clearance clause.

## L602CARD (e) Dependencies

The verdict-time command was `git show main.collatz.g1:math/lemmas.md`; the
parent branch tip read `846b9ea17d3855d1a3d58f7dd23e4a0ad8da74ee` at this
filing. Neither relevant live row carries a stale mark.

- **L577 is load-bearing for R.2.** Its live ledger row reads `proved|1`.
  The citation is faithful to L577(E)'s **tending** equivalence: H1 holds iff
  clearance tends to infinity along pd anchors. No merely-unbounded reading is
  substituted. This dependency meets the report contract.
- **L601 is load-bearing for Theorem C and R.1.** The card itself declares
  L601's seed series/telescope and DIV* statement of record consumed. Its live
  row reads `proved|0`, so the contract's required numeric ledger column is not
  met. The finite cylinder/telescope reproduction in this harness does not
  verify L601 whole and cannot cure that dependency failure.
- **Bang/Zsigmondy is an external classical import**, not a ledger row. The
  stated form—`2^n-1` has a primitive prime divisor for every `n>6`—has the
  right hypothesis for the unsplit bounded-prime-support argument. Its proof
  was not part of the frozen artifact and was not re-audited here.
- **Vaananen–Wallisser 1989 is not consumed.** The card only rewrites the
  arithmetic shape of its hypothesis; every irrationality conclusion and
  conditional family remains outside this claim.
- **L600 and L603 are context, not premises of L602's proof.** L603's
  “companion shuts cancellation” sentence is a batch-internal contextual claim
  and remains pending row 2; it is not used to derive Theorem C, Lemmas A–C,
  Theorem R, or the corollary.

## L602CARD Verdict

**refuted-as-stated.** Lemma C is false on the explicit period-one schedule
above; independently, the advertised census, every-anchor scope, and exact
bracket semantics are not evidence-gated, and the declared L601 premise does
not meet the live dependency rule.

## L603CARD (a) Restatement

The subject is the whole L603 card, including its proof, recorded fact,
consequence, mint fidelity, and evidence claims. Fix a positive eventually
quasi-affine block schedule of finite period $K$,

\[
d_{Kn+s}=a_sn+b_s\ge1,\qquad g_{Kn+s}=c_sn+e_s\ge1,
\]

with $a_s,c_s\ge0$, $A=\sum a_s>0$, $C=\sum c_s$,
$M=A+C$, $B=\sum b_s$, and $E=\sum e_s$. The card starts from
L601's seed series and telescope and writes the residue collapse at
$q=3^A/2^{A+C}$. Residue $s$ contributes a lower point

\[
z_s=2^{B_s+F_s}3^{-B_s}
\]

with coefficient $+X_s$, and an upper point $2^{c_s}z_s$ with
coefficient $-2^{e_s}X_s$, where
$B_s=B+\sum_{r\le s}a_r$, $F_s=E+\sum_{r<s}c_r$, and
$v_3(X_s)=-W_s$, $W_s=\sum_{r\le s}b_r$. Iterating
$T_q(z)=1+zT_q(z/q)$ turns the finitely many points in one
$q^{\mathbb Z}$-orbit into one coefficient

\[
\sum_i c_i(z^*)^{k_i}q^{k_i(k_i+1)/2}.
\]

This sum is well-defined in $\mathbb Q$: a presentation has only $2K$
points, $q\ne1$, each orbit has a minimum among its finitely many occurring
levels, and every coefficient is a nonzero $(2,3)$-unit before coincident
points are combined. The card defines $\ell$ as the number of orbits whose
aggregate is nonzero.

The theorem says every such aggregate is nonzero for every schedule in the
stated class, hence $\ell$ is the naive orbit count and cancellation never
widens this mechanism's reach. Its filed proof has three asserted steps:

1. a $q^{\mathbb Z}$-orbit spans at most two consecutive levels because
   every point has 3-adic coordinate $-B_s$ with
   $B_s\in[B,B+A]$;
2. within one level, the values $-W_s$ are distinct across residues; if
   $c_s=0$, the coincident pair is combined as
   $X_s(1-2^{e_s})\ne0$, after which the level sum is asserted to have
   $v_3=-\max W_s$;
3. for two levels $L,H$, cancellation would then imply
   $\max_H W-\max_L W=-B$, contradicted by
   $\max_H W\ge b_0\ge1$ and $\max_LW\le B$.

The card separately records that

\[
2A(W_{s'}-W_s)=D(B_s+B_{s'}-A),\qquad D=B_{s'}-B_s,
\]

is satisfiable on its own, and says the obstruction comes from positivity of
the depth intercepts rather than this equation alone. Its consequence combines
no cancellation with the cited R2 regrouping direction: an $m$-section
replaces $q$ by $q^{m^2}$, leaves $\gamma$ invariant, and refines rather
than coarsens point orbits, so regrouping cannot lower $\ell$; only choosing a
coarser minimal-period presentation can do so.

The card carries candidate-proof status and expressly carries no irrationality
conclusion or VW-conditional family. Mint fidelity asks that every one of these
scopes and fences match the source lead. Its evidence represents `main.py` as
gating a byte-identical driver which exhaustively checks 2,958,876 schedules at
$K\le3$, slopes `0..3`, and intercepts `1..3`, with zero span, in-level, and
aggregate violations; the finite sweep is expressly not represented as proving
the theorem.

## L603CARD (b) Checklist

Each checklist label below is quoted from the canonical checklist.

1. **“almost all” quietly upgraded to “all” — no finite-to-universal upgrade
   found in the prose.** The theorem's universal quantifier is intended to
   follow from the three algebraic steps, while the sweep is explicitly finite.
   The landed defect is a false universal valuation identity inside Step 2,
   not an extrapolation from the sweep.
2. **induction that presupposes termination — not applicable.** No Collatz
   termination induction occurs; the merge identity is iterated only over one
   of finitely many occurring $q$-levels.
3. **probabilistic or averaging heuristics presented as proofs — not
   applicable.** The proof is valuation algebra and the computation is
   exhaustive on its stated finite box.
4. **circular use of a statement equivalent to Collatz — no instance found.**
   The no-cancellation argument is arithmetic on the collapse and asserts no
   positive-integer realization or Collatz conclusion.
5. **exceptional sets dropped from density arguments — not applicable.** No
   density or exceptional-set limit proves the theorem.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
   — no instance found.** The card remains on rational monomial points and the
   2-adic seed; it makes no transfer to a positive integer orbit. The actual
   defect is a wrong 3-adic valuation after coefficient combination.
7. **finite verification (~2^71) cited as more than base-case coverage — no
   prose overreach, but a content-coverage finding.** The card says the
   2,958,876 cases are finite evidence. However, its driver labels its raw
   repeated-valuation flag as a check of “STEP 2” even though that flag stays
   green on an exact counterexample to Step 2's resulting valuation identity.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not applicable.** The aggregation is an exact finite rational
   identity, not a relaxed dynamical system.
9. **Model-class transport instead of entailment — no mathematical transport
   error found.** The subgroup $q^{m^2\mathbb Z}\subset q^{\mathbb Z}$
   really makes the refined orbit relation finer. The consequence nevertheless
   has a separate dependency-standing failure because its R2 source is a lead,
   not a qualifying live-ledger row.
10. **Uniformity over an infinite family asserted from finitely many instances
    — no instance found.** Constants are schedule data and the sweep's finite
    bounds remain visible. The universal proof fails at a symbolic identity,
    not at parameter-uniform control.
11. **Consequence sentences are claim surfaces — finding.** The sentence
    “so each level's partial sum ... has $v_3=-\max W_s$” is false. The
    both-levers-shut consequence also consumes R2 without a qualifying ledger
    row, even though its elementary subgroup direction survives direct
    re-derivation.
12. **Sequence quantifiers carry inventory bounds in the claim text — passes.**
    The statement names fixed finite $K$, every residue $0\le s<K$, the
    eventual affine formulas, nonnegative slopes, positive intercepts, and
    $A>0$.
13. **Reproducibility notes are claims — finding.** The unmodified run really
    prints 2,958,876 schedules and three zero counts, and every computed-result
    mutation ran red. But `analyse((1,),(1,),(0,),(2,))` returns
    `(True, True, 0)` while the filed Step-2 valuation is false, so the printed
    “two structural steps” coverage sentence overstates what the code checks.
14. **Verdict words spelled in full — not applicable to the frozen card.** It
    carries no verifier verdict; this report's verdict section uses the
    mandated full word.
15. **Certified-bracket functions fail loudly — not applicable.** The driver
    uses exact integers and no bracket routine, float, or capped enclosure.
16. **A harness leg with no failing input is decoration — finding on the
    Step-2 content mapping, not on the process gates.** Counter, child-return,
    and computed-closing mutations all make the frozen evidence red. Yet its
    purported Step-2 flag passes the valid $e=2$ input that falsifies the
    identity it is represented as covering. The independent counterexample leg
    has a genuine non-refuting control $e=1$, and the disjoint orbit leg has
    the cancelling zero-gap control $e=0$.

Pointed-elsewhere checks (not substituted for checklist items): the
dedupe-before-testing rule passes—the driver and independent oracle partition
points into $q^{\mathbb Z}$-orbits before testing aggregates, and no
statistical significance claim occurs. The evidence-tests-its-own-clauses rule
fails. Most sharply, the driver never evaluates
$v_3(X_s(1-2^{e_s}))$; it compares the two raw values $-W_s$ first. It also
has no leg for the separately recorded 3-adic equation or the R2 regrouping
consequence. Generalizing the catch across the row found no float, `or True`,
omitted counter, or closing-line bypass; the defect is semantic clause
coverage.

Mint fidelity itself survives. The card and source lead carry the same
candidate-proof fence, schedule class, three steps, recorded equation, and
both-levers consequence—including the same erroneous Step-2 identity. The
copied driver is byte-identical (SHA-256
`f22aaa20789395664c9a897beddcbdf83719e7e9a3b95afe83175dbc8e7d338f`). A
path-scoped sweep found only negative fences and source descriptions for
“irrationality”/VW: no irrationality conclusion or conditional family leaked
onto the card.

## L603CARD (c) Weakest steps

1. **Coincident-pair valuation (false as filed).** Combining a residue's two
   coincident faces gives

   \[
   v_3\bigl(X_s(1-2^{e_s})\bigr)
   =-W_s+v_3(1-2^{e_s}),
   \]

   not always $-W_s$. Positivity $e_s\ge1$ proves only that the factor is
   nonzero; it does not make it a 3-adic unit. Already $e_s=2$ adds one to
   the valuation.
2. **Two-level valuation contradiction (unsupported in the filed chain).**
   Step 3 substitutes $v_3(\Sigma_L)=-\max_LW$ and the analogous formula for
   $H$. Since Step 2's formula is false, its displayed equation need not
   follow. No replacement argument appears on the card.
3. **The consequence and evidence map.** “Both levers shut” needs the separate
   R2 regrouping assertion, and the evidence's “two structural steps” wording
   needs the combined valuation rather than merely distinct raw $-W_s$
   entries. Neither load is discharged by the frozen card's driver.

There is a short alternate 2-adic candidate repair for the *bare theorem*, which explains
why the full-box counterexample hunt found no vanishing aggregate. Put
$h_s=v_2(X_s)=W_s+G_s$. Along the face order,

\[
h_s<h_s+e_s<h_{s+1}
\]

because $b_{s+1},e_s\ge1$. If the two faces coincide, their combined factor
$1-2^{e_s}$ is odd, so its valuation remains $h_s$. Thus every one-level
partial sum has a unique least 2-adic valuation and is nonzero. In a two-level
orbit, the 3-coordinate forces the base level to have cumulative run slope
$A$ and the upper level slope $0$; the 2-coordinate then forces their
cumulative gap slopes to be $C$ and $0$. Hence
$v_2(z^*q)=B+E$. Every base-level coefficient has valuation at most $B+E$,
whereas every upper-level partial sum has valuation at least $b_0\ge1$, so

\[
v_2((z^*q)\Sigma_H)\ge B+E+b_0>B+E\ge v_2(\Sigma_L).
\]

The two terms cannot cancel if these boundary identifications are read as
above. This candidate repair targets the theorem's conclusion but cannot repair
the pinned card's explicit false proof statement or evidence claim in place.

## L603CARD (d) Strongest attack

The decisive input is the valid period-one schedule

\[
d_n=n+1,\qquad g_n=2,
\]

so $(a,b,c,e)=(1,1,0,2)$, $A=1$, and $q=3/2$. At $n=0$,
$W=1$, $X=2/3$, and the lower and upper points coincide at $16/9$
because $c=0$. Their exact aggregate is

\[
X(1-2^e)=\frac23(1-4)=-2.
\]

Consequently its actual 3-adic valuation is $0$, while the filed Step 2 says
it is $-W=-1$. The omitted value is $v_3(1-2^2)=1$. This falsifies a
load-bearing equality used verbatim in Step 3. The aggregate is still nonzero,
so this example does not falsify the theorem's bare nonvanishing sentence; it
falsifies the card's charged three-step proof as stated.

The exact reproduction is
`harness/L603CARD/step2_valuation_counterexample.py`; its $e=1$ control has
actual valuation $-1$, prints the refutation boolean false, and exits 1.
`author_step2_blindness.py` then calls the frozen driver's own `analyse` on the
same $e=2$ schedule: it returns `span_ok=True`, `distinct_ok=True`, and
`vanished=0`. Thus the advertised Step-2 evidence stays green on the proof
counterexample. Full transcripts are under `harness/L603CARD/out/`.

The attacks that did *not* land delimit the result. Frozen `main.py` reran
green, and direct reading of its output reproduced exactly 2,958,876 schedules
with zero recorded violations. All three computed-result mutations ran red.
The structurally disjoint oracle—reverse mixed-radix generation, canonical
lattice key `(v_3 mod A, A v_2+M v_3)`, and direct `Fraction` evaluation rather
than representative search and exponent normalization—independently swept the
same full 2,958,876-schedule box and found zero actual vanishing aggregates. It
also verifies the recorded equation on the explicit data
$K=2,a=(2,2),b=(1,2),s=0,s'=1$, for which both sides equal $16$. Dropping
positive gaps at $K=1,(a,b,c,e)=(1,1,0,0)$ makes the coincident coefficients
cancel and gives the disjoint leg its required red boundary input.

The standing saturation inputs $2^N-1,2^N-3,2^N-5$ are not applicable to
this row's orbit leg: its orbits are $q^{\mathbb Z}$-orbits of rational
monomial points, not integer or forward Collatz orbits. Inserting those integers
would test a different claim; the in-language $e=0$ coefficient boundary is
the relevant mutation.

## L603CARD (e) Dependencies

The verdict-time command was `git show main.collatz.g1:math/lemmas.md`; the
final filing read used parent tip
`c2693449b58b9efa2416ae4c698240e7d786e93f`. The earlier finding read used
`350dbc0c54976992c46bf34ace9b716f68955ccd`; L601, L602, and L603 have the
same ledger columns under both readings, and none carries a stale mark.

- **L601 is explicitly load-bearing.** The card consumes its seed series and
  telescope to define the collapse's point and coefficient data. The live
  ledger row reads `proved|0`, not the numeric column required by part (e), so
  this citation independently fails the dependency contract. The frozen kernel
  pin named on L601 does not replace whole-statement standing under this report
  contract.
- **L602 is contextual, not a premise of the no-cancellation arithmetic.** The
  card identifies the collapse as Theorem C's but re-derives the point/weight
  data from L601 and deliberately declares no L602 edge. L602CARD, adjudicated
  first in this batch, was itself refuted-as-stated; treating it as
  load-bearing would therefore produce a second failure. Under the card's
  narrower reading it is only the object being identified, so no citation cycle
  is created.
- **R2 is load-bearing for the both-levers-shut consequence.** The link resolves
  at the pin to the ramp lead's “R2 — regrouping invariance” paragraph, but that
  lead section has no claim row in the live ledger. It therefore cannot meet
  part (e)'s required live-ledger standing. Its elementary content survives a
  direct check: an $m$-section uses $q^{m^2}$, whose orbit relation is finer,
  and scales both quantities entering $\gamma$ equally. That re-derivation
  does not change the citation standing of the pinned card.
- **Vaananen–Wallisser is not consumed.** The functional equation is quoted as
  classical provenance, but the merge law follows immediately by shifting the
  defining series. No irrationality theorem, conditional family, or published
  proof is used.

## L603CARD Verdict

**refuted-as-stated.** Step 2's claimed 3-adic valuation is false on the valid
$(a,b,c,e)=(1,1,0,2)$ schedule, the evidence advertised for Step 2 is blind to
that input, and the explicit L601 premise separately fails dependency part
(e); an alternate 2-adic argument appears to repair only the bare
noncancellation conclusion, not the pinned card whole.

## FREEZONE (a) Restatement

The subject is the whole `anchor_free_zone` lead and its sole evidence leg.
Let (x_k=T^k(M)) be a positive shortcut orbit, where
(T(x)=(3x+1)/2) at odd (x) and (T(x)=x/2) at even (x), and let
(O_k) count odd steps in ([0,k)). An anchor (r) is the start of a
maximal odd run and has depth (d_r=v_2(x_r+1)). Write
(L3=log_2 3).

The elementary ceiling lemma says, for every (k),

\[
2^{O_k}(x_k+1)\le 3^{O_k}(M+1).
\]

The page also cites L308(TL3)(a)'s sharper elapsed-clock form

\[
(x_k+1)2^{2k-O_k}\le (M+1)3^k.
\]

Combining the first display with the depth-value LOCK gives the free-zone
theorem at every anchor:

\[
2^{d_r+O_r}\le 3^{O_r}(M+1),\qquad
d_r\le (L3-1)O_r+\log_2(M+1),
\]

and the elapsed form is

\[
d_r\le O_r-(2-L3)r+\log_2(M+1).
\]

Thus every point above either applicable line is unreachable. The additive
constant is claimed sharp: at the first anchor of (M=1),
((d_0,O_0)=(1,0)) and equality holds. The near-critical staircase is recorded
as approaching the odd-clock slope.

For a predicate (P(O,d)) upward-closed in (d), the page defines

\[
\operatorname{window}(P,M)=
\max\{O:\exists d\ge1, P(O,d), 2^{d+O}\le3^O(M+1)\},
\]

with value zero for an empty set and an extended value infinity when the set is
unbounded. It says the exact decision procedure need test only

\[
d_{\max}(M,O)=\operatorname{bitlength}(3^O(M+1))-1-O,
\]

and that a finite window confines (P) to (O_r) at most that value on every
orbit whose odd count grows, including every divergent orbit and the residual
H1 class.

At (M=2^b-1) for (b=10,20,40,100), the five recorded window rows are,
respectively,

\[
\begin{array}{c|rrrr}
 &10&20&40&100\\ \hline
3^{41O}<2^{55d}&16&33&66&166\\
2^d>3^O&9&19&39&99\\
d/O>L3-1/10&10&21&43&110\\
d/O>L3-1/2&19&38&79&199\\
d/O>L3-9/10&96&197&397&997.
\end{array}
\]

For the strip, the page derives the closed implication

\[
2^{55O}<3^{14O}(M+1)^{55},\qquad
O<\frac{55\log_2(M+1)}{55-14L3},
\]

and records

\[
\frac{275000}{164057}<\frac{55}{55-14L3}
 <\frac{2750000}{1640521}\subset(1.6762,1.6763)
\]

from (2^{15849}<3^{10000}) and
(2^{158497}>3^{100000}).

The page then records three dead-route consequences: the L328
rational-approximation face is empty at late anchors; the 14/41 strip is empty
late without an exception clause; and the conductor region (2^d>3^O) never
fires late on a realized orbit. Its census sentences say that, over seeds
1 through 6000, every late strip anchor has (O_r\le8) and (r\le14), and
that seeds 200001 through 240000 carry exactly 123 such anchors, all with
(O_r\le11), with no seed carrying two. The conductor census is recorded as
zero hits.

At a pd anchor the cited L578(a) inequality (Q_r\le5d_r) yields the
clearance cap

\[
Q_r\le5(L3-1)O_r+5\log_2(M+1),
\]

whose slope is stated to be below (2.925). Consequently a superlinear demand
for clearance in the odd clock is ruled out on a fixed orbit.

The four fences are part of the subject: this is a fixed-orbit, seed-dependent
tail instrument in L600's route-(ii) class, never a uniform word-side one; it
does not close L527 because it is a depth ceiling, not an H1-killing floor; it
claims no new mathematics beyond the cited inputs; and its (x+1) coordinate
is the same carry sign-site used elsewhere on the ladder.

Finally, the evidence pages represent one exact-arithmetic checker as
re-verifying 600,000 ceiling instances and 149,941 LOCK instances, all twenty
table entries, the exact power/rational certificates, equality at the first
anchor of (M=1), and zero late conductor hits. The lead separately carries
the two finite-seed census sentences above. The advertised rerun is
`python3 evidence/main.py OUTPUT_DIR`; both pages say exit 0 occurs only when
every assertion/printed result is green and the JSON status is `PASS`.
The frozen driver's own docstring separately advertises
`python3 free_zone_test.py [OUTPUT_DIR]`.

## FREEZONE (b) Checklist

Each checklist label below is quoted from the canonical checklist.

1. **“almost all” quietly upgraded to “all” — no density upgrade found.** The
   free-zone inequalities are pointwise. The false “at every anchor” ratio
   sentence is instead an omitted (O_r>0) boundary, addressed under the
   consequence-sentence item.
2. **induction that presupposes termination — not applicable.** The shifted
   one-step inequalities compose over a fixed finite prefix, and neither proof
   inducts on termination of an orbit.
3. **probabilistic or averaging heuristics presented as proofs — not
   applicable.** The proof is exact algebra and the censuses are labelled
   finite observations.
4. **circular use of a statement equivalent to Collatz — no instance found.**
   The theorem gives a necessary half-plane condition on realized orbits and
   explicitly says it cannot close L527.
5. **exceptional sets dropped from density arguments — not applicable.** No
   density-one or measure-zero argument carries a conclusion.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
   — no instance found.** Every theorem claim is derived on an actual positive
   integer orbit; the word-side comparison is expressly fenced away.
7. **finite verification (~2^71) cited as more than base-case coverage — no
   overreach in the core theorem, but the reproducibility surface fails.** The
   pointwise theorem has an algebraic proof. The finite checks are not called a
   proof, but two filed census clauses have no leg in the sole checker and the
   advertised anchor count is actually an odd-point count.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not applicable.** No relaxed dynamics or averaged recurrence is
   substituted for (T).
9. **Model-class transport instead of entailment — not applicable.** No
   axiom-system extension is classified, and the fixed-orbit/word-side fence
   prevents the nearby transport error.
10. **Uniformity over an infinite family asserted from finitely many instances
    — finding.** The page advertises an exact procedure for *any*
    upward-closed (P) over the unbounded odd-count inventory, but the frozen
    function silently searches only (1\le O\le3000). For the natural family
    (P(O,d)\equiv d\ge O), the error appears at the explicit finite parameter
    (M=2^{2000}-1).
11. **Consequence sentences are claim surfaces — two findings.** First, “At
    every anchor” the displayed (d_r/O_r) inequality is undefined at the
    page's own (M=1) equality anchor, where (O_0=0). Second, “main.py exits
    0 only” on green output is false: a mutant writing `status: FAIL` exits 0.
    The clearance cap and the three repaired late-(O>0) consequences survive
    direct algebra.
12. **Sequence quantifiers carry inventory bounds in the claim text —
    finding.** The mathematical window ranges over all (O), whereas the
    executable implementation introduces an undocumented finite inventory cap
    of 3000 and neither proves the true maximum lies below it nor signals that
    the inventory remains open.
13. **Reproducibility notes are claims — finding.** The unmodified rerun does
    print 600,000, 149,941, the twenty table values, the brackets, equality, and
    a `PASS` status. But 149,941 counts every odd point, whereas only 134,021
    points in that box are anchors; mutations of each advertised result family
    remain green; and the checker never enumerates seeds 1..6000 or
    200001..240000. Its local Usage line also names `free_zone_test.py`, which
    does not exist in the frozen archive (the page-level `main.py` command does).
14. **Verdict words spelled in full — not applicable to the frozen lead.** It
    carries no verifier verdict; this report uses the full mandated word.
15. **Certified-bracket functions fail loudly — finding.** The rational power
    certificates themselves are exact and correct, but the named
    `free_zone_window` returns its iteration-cap artifact as though it were the
    exact finite window. It has no infinity result and raises no cap-exhaustion
    error.
16. **A harness leg with no failing input is decoration — finding on the author
    gate, passes on the independent harness.** Adding one to a computed count,
    window, bracket, or attainability result leaves the author run green, and
    even a printed `FAIL` status returns zero. By contrast, the independent
    window oracle has the below-cap (b=1000) non-refuting input, the
    saturation leg fails when (M+1) is replaced by (M), the census fails
    when every odd point is misclassified as an anchor, the scope-count leg's
    same all-odd control makes its refutation disappear, and the planted false
    integer certificate makes the author code red.

Pointed-elsewhere checks (not substituted for checklist items): the
dedupe-before-testing rule is not triggered—no significance claim is made from
an orbit ensemble. The evidence-tests-its-own-clauses rule fails: neither filed
finite-seed census is present, the printed aggregate values are not gated, and
the stated anchor scope does not match the counted inventory.
Generalizing the cap catch across every row-owned routine found one capped
certification function, `free_zone_window`, and found no other iteration cap;
generalizing the mutation catch across every output family produced the five
green mutations listed above. The exact-arithmetic scope itself survives: AST
inspection found no float literal/call or unsafe division.

## FREEZONE (c) Weakest steps

1. **The two clock inequalities (survive re-derivation).** With (y=x+1), an
   odd shortcut step gives (y'=3y/2) exactly, while an even step gives
   (y'=(y+1)/2\le y) for (y\ge1). Composition yields
   (y_k\le(3/2)^{O_k}y_0). At an anchor,
   (2^{d_r}\mid x_r+1), hence (2^{d_r}\le x_r+1), and multiplication by
   (2^{O_r}) proves the odd-clock line. Substitution into
   L308(TL3)(a) gives
   (d_r+2r-O_r\le rL3+\log_2(M+1)), exactly the elapsed-clock line. The
   (k=0), all-even-prefix, and (O_r=0) integer forms are valid.
2. **The subsumption computation (false as an executable claim).** For fixed
   (O), upward closure makes testing (d_{\max}) sound. It does *not* bound
   the search in (O). The mathematical implication “if the true window is
   finite, no later (O_r) inhabits (P)” is valid, but a scan ending at 3000
   cannot decide that true window. For (P:d\ge O) and
   (M=2^{2000}-1), feasibility is exactly
   (2^{2O}\le3^O2^{2000}); its last solution is (O=4818), not 3000.
3. **The consequence and evidence boundaries.** For the strip, raising the
   ceiling to the 55th power and using
   (3^{41O}<2^{55d}) gives
   (2^{55O}<3^{14O}(M+1)^{55}), so the recorded coefficient and rational
   brackets are correct. Similarly, (2^d>3^O) forces
   (2^O<M+1), and L578(a) gives the clearance cap. These conclusions require
   (O>0) before division by (O). Separately, printing a computed value is
   not a check of that value; the hardcoded status and unconditional return
leave every aggregate clause ungated.

## FREEZONE (d) Strongest attack

The decisive mathematical/API counterexample uses an ordinary depth-demand
region, not a pathological callback:

\[
M=2^{2000}-1,qquad P(O,d)\iff d\ge O.
\]

This (P) is upward-closed in (d). A demanded depth exists under the
free-zone ceiling exactly when its least candidate (d=O) does, namely when

\[
2^{2O}\le3^O2^{2000}.
\]

The independent oracle binary-searches this monotone inequality on
([0,6000]), whose upper endpoint is certified infeasible by
(64^{2000}>54^{2000}). It finds (O=4818) feasible and (O=4819)
infeasible. The frozen `free_zone_window` returns 3000 because that is its
default loop cap. Thus the page's exact-decision-procedure claim and its
fail-loud requirement are false. With (M=2^{1000}-1), the true window is
2409 and the two routes agree; that control makes the refutation leg exit 1.

An independent audit-surface attack also lands. Five full frozen-source mutants
change, respectively, the 600,000 counter, a ladder-window entry, a reported
rational bracket, the late conductor count, and the closing status. Every
mutant exits 0. The first four still report `PASS`; the fifth writes `FAIL` and
still exits 0. Mutating an asserted integer certificate makes the child exit 1,
so the attack is not merely observing an inert test wrapper.

The advertised inventory is also wrong. Frozen `verify_rows` increments
`lock_checks` whenever (x) is odd. An independent transition test on the same
1500 seeds and 200 steps counts 149,941 odd points but only 134,021 starts of
maximal odd runs. Thus the printed integer is reproducible while both pages'
description of it as “149,941 anchors” is false. The all-odd control deliberately
uses the author's classification, recovers 149,941, and makes the refutation
leg exit 1.

One narrower reproducibility attack also lands: the code-local Usage line names
`free_zone_test.py`, absent from the three-file archive. Invoking the page's
separate `evidence/main.py` path works, so this finding is confined to the
driver's own docstring rather than overstated as failure of the page rerun.

The second statement-level counterexample is the page's own tightness input:
at (M=1,r=0), (d_0=1) and (O_0=0). The integer ceiling is valid, but the
later claim that (L3-d_r/O_r\ge1-\log_2(M+1)/O_r) holds “at every anchor”
has two divisions by zero. Restricting that consequence to (O_r>0) repairs
this local boundary but not the other findings.

The attacks that did not land delimit the verdict. The frozen author run exited
0 and printed 600,000 and 149,941 under its actual counter labels, all twenty table
integers, the two rational endpoints, equality at `(1,0,0,1)`, zero late
conductor hits, and `PASS`. A structurally disjoint route—downward odd-count
search from exact no-hit bounds plus binary search for the least demanded
depth—reproduced every table entry and both huge power comparisons. A separate
transition-based orbit walker reproduced the finite-seed census: 73 small-range
hits with max (O=8), max time 14; 123 large-range hits on 123 seeds with max
(O=10\le11), at most one each; and zero conductor hits. Those census facts
are true but absent from the author checker.

The standing saturation family was included. Over 512 steps for each of
(2^N-1,2^N-3,2^N-5), (N=96,128), the independent leg made 6,144 two-clock
checks and 667 anchor checks, all passing; (2^N-1) attained first-anchor
equality. Replacing (M+1) by (M) fails at that boundary and exits 1.

The preserved harness is
`.fractal/main.collatz.g1.verify_reach_wave/harness/FREEZONE/`. Its README
freshly extracts the pin, states the integer/Fraction-only discipline, gives
exact commands for the author rerun and every independent leg, and names every
failing input. Captured outputs are under `harness/FREEZONE/out/`.

## FREEZONE (e) Dependencies

The verdict-time command was `git show main.collatz.g1:math/lemmas.md`; the
filing read used parent tip
`c2693449b58b9efa2416ae4c698240e7d786e93f`. The pinned and live bytes of all
six named citation STATEMENT PAGES (`_index.md`) are identical, and none has
a stale mark; over the six card directories whole, the sole pin-to-tip delta
is six lines of live-added assert-hardening in
`math/g1_tower/L600_post_tape_universality/evidence/extended_post_tape2.py`,
which touches no cited text and no tier column.

- **L308(TL3)(a) is load-bearing for the elapsed-clock face.** Its live row
  reads `proved|1`, and its shortcut-(T) conventions and exact display
  ((x_k+1)2^{2k-O_k}\le(x_0+1)3^k) match the lead exactly.
- **L521's LOCK is load-bearing for the free-zone theorem as cited.** Its live
  row reads `proved|1` and states (2^{v(x)}\mid x+1), hence
  (2^{v(x)}\le x+1), under the same (v_2(x+1)) convention. This is also
  independently definitional once (d_r=v_2(x_r+1)) is fixed.
- **L578(a) is load-bearing for the clearance consequence.** Its live row
  reads `proved|1` and says exactly (Q_r\le5d_r) at a pd anchor, with no
  divergence hypothesis. L577's live row also reads `proved|1`; its H1
  definition is the tending form used by the lead, not a merely-unbounded
  substitute.
- **L328 supports only the named effective-measure example.** Its live row
  reads `proved|1` and carries the stated strict two-sided bound. The core
  free-zone theorem does not consume it, but the sentence naming that example
  has qualifying support.
- **L600 is scope taxonomy, not a premise.** Its live row reads `proved|0`, but
  the lead invokes route-(ii) only to label its seed-bitlength dependence; no
  theorem step consumes post-tape universality. The reference therefore does
  not fail part (e).
- **`lift_bit_law_of_record` and `surplus_demand_law` are scope-only lead
  references.** The first identifies the complementary word-side firing
  region; the second is cited for an already-recorded self-audit analogy.
  Neither is used to derive a displayed inequality. Reading either as a premise
  would create an unnecessary dependency, but the proof as filed does not.

Part (e) therefore passes under the lead's actual proof graph. The row fails on
its own executable, consequence, and evidence claims, not on a load-bearing
ledger edge.

## FREEZONE Verdict

**refuted-as-stated.** The advertised exact subsumption procedure silently
returns a 3000-cap artifact when the true finite window is 4818; every
advertised aggregate result can be mutated without a red exit; the two filed
census clauses are absent from the sole checker; 149,941 is an odd-point count,
not the advertised anchor count; the driver-local Usage filename is absent;
and the “at every anchor” ratio is undefined
at the page's own equality anchor. The elementary free-zone
inequalities, table values, rational certificates, clearance cap, and finite
census facts survived independent exact reproduction, but they do not repair
the whole pinned lead.

## CARRYSTRIP (a) Restatement

The subject is the whole `clearance_carry_transport_obstruction` lead and its
two-checker evidence package.  For the shortcut map (T), let a parity prefix
of length (N) have letters (omega_k), odd count (O_N), conductor
(G_N=3^{O_N}), inverse-cylinder carry

\[
C_0=0,\qquad C_{N+1}=3^{\omega_N}C_N+\omega_N2^N,
\]

canonical residue (R_N\in[0,2^N)), and endpoint
(z_N=[C_N2^{-N}]_{G_N}).  For a local word (u) of length (h), with
(o) ones and local carry (B_u), put
(q=(R_{N+h}-R_N)/2^N\in[0,2^h)).  The first claimed exact transport is

\[
\tag{T}2^h z_{N+h}=3^o z_N+B_u+3^oG_Nq.
\]

At consecutive anchors, write (x_r+1=2^dm) and
(x_{r'}+1=2^{d'}m'), with intervening even gap (g\ge1).  The first
(d) demanded lift bits force (q=2^d\ell), (0\le\ell<2^g), and (T)
is claimed to become

\[
\tag{A}2^{d'+g}m'=3^dm+(2^g-1)+3^dG_r\ell.
\]

Once the seed's finite inverse-cylinder tape is exhausted, (R_N) is the
seed itself, hence (q=\ell=0).  The page identifies the resulting (A) with
THEOREM U and expressly says that re-substitution is circular, not a new
exclusion.

For successive post-tape anchors define
(K_i=3^{O_i}/(2^{d_i}m_i)).  The one-hop headroom law and its (p)-hop,
elapsed-time-(h) consequence are

\[
\tag{H}
\frac{K_{i+1}}{K_i}=
\frac{2^{d_i+g_i}}
 {1+(2^{g_i}-1)/(3^{d_i}m_i)},
\qquad
\tag{H*}2^{h-p}<K_j/K_i<2^h.
\]

The universal strip claim is: after tape exhaustion at most one anchor obeys

\[
3^{41O_i}<2^{55d_i}.
\]

Consequently, on every terminating-tape H1 word all but at most one late pd
anchor obey the reverse weak inequality.  The page then says “On that
survivor”

\[
\log_2 3-d_i/O_i\ge(14/55)\log_2 3
>553/1375>1/360,
\]

and concludes that L328's (1/(360O_i^{143/10})) measure adds no
constraint.  Its circularity paragraph locates the hidden lift in
(3^dG_r\ell) and the (+1) sign-site in the (2^g-1) correction.

The written four-step proof derives the carry recursion and composition,
establishes the endpoint representative by induction, obtains (T), specializes
to (A), obtains (H)/(H*), and then purports to close the strip theorem from
(3^{41}<2^{65}) and

\[
41(h-p)<14d_j,
\qquad
14d_j<(1680/41)S\le41(h-p),
\]

with coefficient gap (41/14-120/41=1/574).  The scalar (S) in this
closing chain is not defined on the page; the only earlier standalone (S)
names the unrelated odd-step series occurring as (S_N).

The Standing section additionally consumes the batch's free-zone lead to say
that every strip anchor lies in
(O_r<1.6763\log_2(M+1)), without an exception clause.  Its composed-frontier
section names L601's TIF* target, invokes L600 for finite-window freedom before
the seed-bit crossover, invokes the free zone afterward, records
(P_N^{\mathrm{even}}-S_N=2^N3^{-O_N}-1), and concludes that a successful
instrument must consume non-positional integrality of the 2-adic seed.  The
Tschakaloff/theta page is named only as the candidate instrument family.

The four fences are part of the subject: no stratum-killed headline; no novelty
claim on (T), (A), (U), (H), or (H*); H1 only in L577(E)'s eventually-always
TENDING form; and the strip proof explicitly recorded as a candidate proof,
not a non-author-audited result.

The evidence contract says the primary checker covers (T), (A), (H), (H*),
the exact constants, and three named mutation controls; the independent
checker uses direct (T)-iteration and a closed-sum carry with two controls.
Every decision is represented as exact integer/Fraction arithmetic.  The
aggregator is said to preserve both stdout logs and exit 0 only when both legs
exit 0 and print top-level `status: PASS`.  The primary checker's printed scope
separately says the universal theorem is carried by
`COMPATIBILITY_TRANSPORT.md`.

## CARRYSTRIP (b) Checklist

Each checklist label below is quoted from the canonical checklist.

1. **“almost all” quietly upgraded to “all” — no such upgrade found.** The
   pairwise theorem says “at most one,” while the separate free-zone citation
   supplies the later no-exception statement.  The formal batch edge fails,
   but the exact free-zone fragment itself has the required all-anchor scope.
2. **induction that presupposes termination — not applicable.** Endpoint
   induction is over a fixed finite prefix and has base (N=0); tape
   termination is used only later to set a known finite-seed lift to zero.
3. **probabilistic or averaging heuristics presented as proofs — not
   applicable.** Every mathematical comparison is exact; finite censuses are
   labelled finite.
4. **circular use of a statement equivalent to Collatz — the named circularity
   is correctly fenced.** Setting (ell=0) reproduces THEOREM U but is never
   sold as an exclusion.  The strip argument can be re-derived from elementary
   orbit inequalities without assuming L527.
5. **exceptional sets dropped from density arguments — not applicable.** No
   measure/density exceptional set carries the strip proof.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
   — no instance found in the transport theorem.** (T) is proved for canonical
   integer residues, and the zero-tape specialization explicitly requires a
   finite positive seed.  The word/integer boundary is named rather than
   crossed silently.
7. **finite verification (~2^71) cited as more than base-case coverage —
   finding on the filed universal-proof surface.** Both checkers correctly
   disclaim that their finite sweeps prove the universal strip theorem, but the
   primary output points to an absent `COMPATIBILITY_TRANSPORT.md`, and the only
   in-page closing uses an undefined scalar.  The theorem is repairable by an
   exact derivation; the filed evidence nevertheless does not carry it as
   claimed.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not applicable.** Neither checker nor proof substitutes relaxed
   dynamics.
9. **Model-class transport instead of entailment — not applicable.** No
   axiom-system extension is classified.  The page's circularity split checks
   literal entailment back to THEOREM U.
10. **Uniformity over an infinite family asserted from finitely many instances
    — no independent finite-to-uniform leap after reconstruction.** The finite
    sweeps alone are insufficient, but the exact (K)-ratio argument proves
    the uniform strip statement once the missing definition and inequalities
    are supplied.  Constants do not depend on the seed.
11. **Consequence sentences are claim surfaces — findings.** The phrase “On
    that survivor” immediately follows the singular exceptional-anchor clause,
    but its display is equivalent to the *nonexceptional* reverse inequality.
    The realized anchor ((n,r,O,d)=(49,6,2,3)) has
    (3^{82}<2^{165}), so the display's equivalent
    (3^{82}\ge2^{165}) fails on the exceptional face; the intended
    nonexceptional reading is correct but must be said.  The broader composed
    consequence also consumes L600 below the dependency threshold.  Finally,
    the claimed top-level-status gate accepts a nested PASS decoy.
12. **Sequence quantifiers carry inventory bounds in the claim text — no
    inventory drift found in the mathematical theorem.** “After tape
    exhaustion,” anchors, hop count (p), elapsed clock (h), and the
    fixed-seed opening window are all named.  The proof's undefined (S) is a
    notation/proof gap, not a silent change of inventory.
13. **Reproducibility notes are claims — findings.** The unmodified command
    exited 0 and reproduced every printed count.  However the scope-named
    `COMPATIBILITY_TRANSPORT.md` is absent; four false computed results remain
    green; and `main.py` accepts top-level FAIL when a nested object prints
    `status: PASS` because it searches stdout text instead of parsing JSON.
    Neither checker certifies the needed lower bracket
    (2^{79}<3^{50}): the primary prints the logarithmic conclusion as a
    string, while the independent checker simply substitutes (79/50).
14. **Verdict words spelled in full — not applicable to the frozen lead.** It
    contains no verifier verdict; this report uses the mandated full word.
15. **Certified-bracket functions fail loudly — not applicable.** The exact
    power comparisons have no iteration cap, and the bit-length fast path is
    followed by exact powering in its boundary case.
16. **A harness leg with no failing input is decoration — finding on aggregate
    author results; passes on the independent harness.** The author's internal
    dropped-term controls are real and go red when silenced, but its returned
    counts/certificate/control result are not tied to status.  The independent
    block oracle rejects a dropped (2^g-1) on 555,988 hops; its
    `--accept-dropped-term` control exits 1.  The proof/scope and advertised-gate
    controls also exit 1 on precisely their false requirements.

Pointed-elsewhere checks (not substituted for checklist items): the
dedupe-before-testing rule is not triggered because no significance claim is
made from the deterministic orbit counts.  The evidence-tests-its-own-clauses
rule fails: the universal proof artifact named by the checker does not exist,
computed output clauses do not turn the run red, and the aggregator does not
test the top-level status it advertises; the L328 lower bracket is also an
unwatched clause.  Generalizing the output-gating catch
across both checkers found the same hardcoded PASS/return-0 design in each;
generalizing the status attack found the shared substring bypass.  The numeric
scope sentence itself survives: AST inspection found no float literal/call,
and every numeric true division is a Fraction ratio (the other `/` sites are
Path joins).

## CARRYSTRIP (c) Weakest steps

1. **Transport and lift divisibility (survive re-derivation).** Carry
   composition gives
   (C_{N+h}=3^oC_N+2^NB_u).  Since
   (G_NR_N+C_N=2^Nz_N), substituting
   (R_{N+h}=R_N+2^Nq) gives (T).  At (N=0), (R=C=z=0).
   In the induction step the even representative remains below (G_N), and
   the odd representative is at most (3G_N-1<G_{N+1}), so the displayed
   quotient is indeed the least residue.  At an anchor,
   (z_r\equiv-1\pmod{2^d}).  Iterating the lifted residue to time (r)
   gives (z_r+G_rq\equiv-1\pmod{2^d}); as (G_r) is odd,
   (2^d\mid q).  Writing (q=2^d\ell), substituting
   (B_{1^d0^g}=3^d-2^d), and dividing the exact equality by (2^d)
   yields (A).  Post-tape (R_{r'}=R_r=n), so (q=\ell=0), exactly as
   claimed.
2. **Headroom and the strip theorem (mathematics survives; filed proof does
   not).** From (A) at (ell=0), direct division gives (H).  Because
   (g\ge1) and (2^g\mid3^dm-1),
   (0<(2^g-1)/(3^dm)<1); multiplication over (p) hops gives (H*).
   For two hypothetical strip anchors (i<j), define—this definition is
   missing from the page—
   (S:=O_j-O_i).  Post-tape (x_i+1<G_i), hence (K_i>1).
   Combining (H*) with the strip inequality at (j) yields
   (41(h-p)<14d_j).  On the other hand every step obeys
   (T(x)+1\le3^{\omega}(x+1)), so
   (x_j+1\le3^S(x_i+1)).  The strip inequality at (i),
   (3^{41}<2^{65}), and (d_i\le S) give
   (d_j<120S/41).  Since each of the (p) gaps is at least one,
   (S\le h-p), whence
   (14d_j<(1680/41)S<41(h-p)), contradiction.  This repairs the
   theorem but not the pinned proof text or its absent referenced artifact.
3. **Face comparison and composed claims.** On a *nonexceptional* anchor,
   (3^{41O}\ge2^{55d}) is exactly equivalent to
   (log_2 3-d/O\ge(14/55)log_2 3).  The exact bracket
   (2^{79}<3^{50}) supplies the recorded (553/1375) lower bound, and
   (553/1375>1/360\ge1/(360O^{143/10})) for (O\ge1), so the intended
   L328 sentence is sound.  It reverses on the exceptional face.  Separately,
   the free-zone coefficient and no-exception fragment reproduce exactly, but
   the batch claim that carries them did not pass, and the page's stronger
   composed-frontier conclusion depends on L600.

## CARRYSTRIP (d) Strongest attack

The decisive executable attack mutates complete frozen-source copies.  It
changes, separately, the primary transport count, the independent prefix count,
the printed value of (3^{41}), and the returned omit-(q) mutation count.
All four false outputs make `main.py` exit 0 and print `RESULT PASS`: both
checkers assign `status: PASS` literally and return 0 after their internal
assertions.  The mutation mechanism is discriminating.  Breaking an actual
transport equality or silencing the internal omit-(q) control makes the run
red; top-level FAIL alone is red; and nonzero exit with PASS is red.

The aggregator has a second independent defect.  It checks whether the literal
substring `"status": "PASS"` occurs anywhere in stdout.  A checker mutated to
emit top-level `status: FAIL` and a nested object with `status: PASS` is accepted,
and the whole aggregate exits 0.  It therefore does not enforce the top-level
status condition stated by both evidence pages.

The written universal-proof surface also fails independently.  The strip
closing uses a scalar (S) without definition or derivation; the earlier
standalone (S) is an odd-step series, not (O_j-O_i).  The primary checker
then prints that the universal result is carried by
`COMPATIBILITY_TRANSPORT.md`, but no file of that name exists anywhere in the
five-file frozen row.  Its finite scope line and the independent checker's
“not a substitute” line leave no other filed proof artifact.  The reconstruction
in part (c) shows this is a repairable proof gap, not evidence that the bare
at-most-one theorem is false.

The advertised exact L328 certificate is incomplete as code.  The primary
checker asserts only (553/1375>1/360) and returns the stronger logarithmic
comparison as a string.  The independent checker forms
((14/55)(79/50)=553/1375) but never proves
(79/50<\log_2 3).  The missing exact decision is
(2^{79}<3^{50}), which the verifier's block oracle checks directly.  Thus the
numeric statement is true, but neither author leg tests the clause that makes
it true.

The consequence-face attack fixes the direction error exactly.  The block-jump
oracle finds the actual post-tape anchor
((n,r,O,d)=(49,6,2,3)).  It is on the exceptional face because
(3^{82}<2^{165}); the displayed lower bound on the phrase's natural singular
referent is equivalent to the false reverse.  This witness diagnoses the
anaphor/direction defect.  It is not claimed as a counterexample to the later
H1-conditional sentence (the orbit of 49 is not an H1 counterexample); the
intended statement on every nonexceptional anchor is correct.

The attacks that did not land delimit the verdict.  The fresh author replay
exited 0.  The primary output reported 283,200 transports, 70,441 anchor-demand
pairs (135 positive wraps), 561,988 post-tape anchors, 555,988 consecutive
hops, 4,279,904 composed headroom pairs, 73 strip anchors, and 9,018 synthetic
hops, with every internal control firing.  The independent output reported
266,240 prefix transports, 1,325,462 post-tape anchors, 1,315,462 hop/headroom
checks, 113 strip anchors, and every control firing.

The structurally disjoint reproduction does not import either checker, build
inverse-cylinder/carry arrays, or iterate the one-step (T) primitive.  It
jumps from maximal odd-run start to maximal odd-run start using exact integer
block evaluation.  On seeds 1 through 6000 through clock 220 it reproduces the
primary counts exactly: 561,988 post-tape anchors, 73 strip anchors, 555,988
(H) checks, and 4,279,904 (H*) checks.  It also checks
(2^N-1,2^N-3,2^N-5) for (N=96,128) through 512 clocks and finds no finite
two-strip witness.  Exact certificates (3^{41}<2^{65}),
(2^{79}<3^{50}), (41/14-120/41=1/574), and
(553/1375>1/360) all pass.

The preserved harness is
`.fractal/main.collatz.g1.verify_reach_wave/harness/CARRYSTRIP/`.  Its README
states the integer/Fraction discipline and disjointness, freshly extracts the
pin, gives exact author and independent rerun commands, and names every failing
input.  Captures are under `harness/CARRYSTRIP/out/`.  In particular:

- `nice -n 15 "$PY" "$H/disjoint_block_oracle.py"` exits 0, while
  `--accept-dropped-term` exits 1;
- `"$PY" "$H/proof_surface_audit.py" "$S"` exits 0, while
  `--require-complete-proof-surface` exits 1;
- the full `mutation_gate_test.py` battery exits 0 with
  `BANNED_MOVE_REPRODUCED=true`, while `--require-advertised-gating` exits 1;
- `scope_audit.py` exits 0, while `--require-json-status-gate` exits 1.
  Its separate `--require-l328-lower-bracket` control also exits 1.

## CARRYSTRIP (e) Dependencies

The verdict-time command was `git show main.collatz.g1:math/lemmas.md`; the
filing parent tip was `c2693449b58b9efa2416ae4c698240e7d786e93f`.
The final rows read L308/L328/L379/L521/L577/L578 as `proved|1` and
L600/L601 as `proved|0`.
The pin and live statement pages for L308, L328, L379, L521, L577, L578, L600,
and L601 are byte-identical, and no named statement page carries stale text.

- **L379 and L577(D) support the THEOREM U identification; L577(E) supports
  the H1 wording.** Their live rows read `proved|1`, and their anchor/hop
  conventions, positive (2^g-1) term, and eventually-always TENDING form
  match the lead.  The cylinder transport itself was re-derived, as the page
  says.
- **L308(TL3)(a), L521's LOCK, and L578(a) are load-bearing for the
  free-zone/clearance consequences.** Their live rows read `proved|1`; the
  cited integer ceiling, (2^d\mid x+1), and (Q_r\le5d_r) have the stated
  scopes.
- **L328 supports the nonexceptional-face consequence.** Its live row reads
  `proved|1` and gives the strict two-sided bound for every (q\ge1), so the
  comparison at (q=O_i\ge1) is legitimate once the face is named correctly.
- **The batch-internal `anchor_free_zone` edge fails formally.** CARRYSTRIP's
  Standing paragraph explicitly consumes its (1.6763\log_2(M+1)) window
  and no-exception conclusion, but FREEZONE was adjudicated
  refuted-as-stated earlier in this report.  Under the batch rule a cited row
  must itself pass.  The exact closed-form strip coefficient and brackets did
  survive row 3's independent reproduction, so the subsumption sentence is a
  mathematically surviving fragment; fragment survival does not turn the
  failed same-batch edge into a passing one.
- **L600 requires a dual reading.** Its live row reads `proved|0`.  On a
  core-strip-only reading it is contextual taxonomy.  On the mandated
  whole-page reading, the composed-frontier paragraph consumes THEOREM 1 and
  its corollary to assert pre-crossover finite-window freedom and then infer
  that every local positional currency misses TIF*.  Because consequence
  sentences are claim surfaces, that is load-bearing and fails part (e).
- **L601 is the identification target, not a premise.** Its live row reads
  `proved|0`, but the page uses it only to name the residual TIF* object; no
  transport or strip inference assumes the equivalence.  The Tschakaloff lead
  is likewise a scoped candidate pointer, not an imported proof.

Part (e) therefore fails on both the same-batch FREEZONE edge and the
whole-page reading of L600.  The core transport/strip theorem alone has no
below-threshold external premise.

## CARRYSTRIP Verdict

**refuted-as-stated.** False computed counts, certificate values, and a named
control result can all remain green; the aggregator accepts top-level FAIL via
a nested PASS substring; the checker names a nonexistent universal-proof
artifact; the in-page universal closing has an undefined scalar; the survivor
sentence points at the wrong inequality face as written; neither author leg
checks the lower logarithm bracket it reports; and part (e) fails on
the batch FREEZONE edge and the whole-page L600 consequence.  The exact
transport (T), anchor form (A), zero-tape/THEOREM-U split, headroom laws, bare
at-most-one strip theorem after the explicit (S=O_j-O_i) repair, free-zone
coefficient fragment, and intended nonexceptional L328 comparison survived
independent exact re-derivation.  Those surviving fragments do not repair the
whole pinned page and evidence package.

## WELDLOT (a) Restatement

The row is the whole of two pinned lead packages, not merely their named
theorem displays.

The **weld-deficit page** works with the positive shortcut orbit, absolute
anchor score \(B_r=3d_r-2r\), potential
\(\Phi_k=(x_k+1)^3/4^k\), and L577's pd/clearance vocabulary.  It asserts the
strict \(27/32\) odd-step and \(2/27\) even-step contractions and
\(2^{B_k}\leq\Phi_k\).  THEOREM FC says that a finite word ending even is a
complete weld certificate when its finite suffix records clear (V), two of
them are after the tape horizon, and its affine upper endpoint crosses below
their least score.  Its completeness paragraph says every actual witness has
such a finite certificate, and its inhabitation test is
\(0<R_N<2^\beta\), equivalently
\(\Delta=N-\operatorname{bitlength}(R_N)\geq N-\beta\).

The page records that the older all-anchors-pd block grammar is sufficient but
not complete, with non-pd clocks for seeds 655961 and 7429887.  On that
special grammar it claims

\[
D(V)=\left\lfloor\frac{V+5}{3}\right\rfloor,
\qquad \Delta\geq3D(V)+3\geq V+6,
\]

and gives exact uninhabited syntactic shapes through \(V=200\).  FACT A says
the first pd anchor of an odd seed is the earliest global maximum of \(B_k\).
The record-post-tape dichotomy says the weld test then starts with the first
two pd anchors, and the prose further says this branch has compliant-prefix
length exactly two.  FACT B gives

\[
d^*\geq\left\lceil\frac{2\beta+4}{3}\right\rceil,
\qquad
\Delta\geq r^*+d^*-\beta>\frac{2\beta+3}{3}.
\]

THEOREM DL-U removes the special grammar: for the first two post-tape pd
anchors \(p<p'\), they are consecutive in the pd list,
\(a_p\geq\lceil(V+1)/5\rceil\), \(a_{p'}\geq D(V)\), and
\(\Delta\geq\lceil(V+1)/5\rceil+1+D(V)\).  The remaining page surfaces are
the 21-threshold least-witness table, the claimed exhaustive and dry
envelopes, the exact least-squares seed-cost line, the measured density law
and its heuristic crossing discussion, the L600 Mersenne-tail lower bound,
the executed frontier and odd-seed reduction, the complete correlation
question, evidence promises, fences, and owner-grade prose.
The page labels THEOREM FC, FACT A, FACT B, and THEOREM DL-U as candidate
proofs and its finite sweeps as computational evidence; this audit preserves
those scopes rather than silently promoting them.

The **rooted-growth page** first asserts the exact run-sequence recursions

\[
Q_i=\max(0,N_{i+1}-2g_i),\qquad
N_i=\max(3\Delta_i,Q_i-2\Delta_i),
\]

with pd iff \(Q_i\leq5\Delta_i\) and harmlessness iff
\(Q_i>\min(5\Delta_i,V)\).  It then claims, for the finite designed word
\((1^D0)^m\), that every designed anchor has \(Q=3D-2\) and \(N=3D\)
“for every \(m\), unconditionally.”  It records the exact \(n_{24},n_{25}\),
and \(n_{26}\) witnesses, the blockers \((33,25,26)\) and \((0,12,27)\), and
settlement through \(V=26\).  There is no \(V=27\) witness certificate at the
pin: the page explicitly calls \(V=27\) the first unresolved threshold, which
is a scope note rather than a finding.

THEOREM K-path says a qualified reverse path of length \(h\), ending below
\(2^h\), transfers two compliant root-future anchors past the seed tape.
The two-register guard lemma gives a sound, possibly incomplete, reverse
pruning rule.  THEOREM K-count says that more than
\(\sum_{j=0}^{L}\binom hj\) qualified paths, where
\(L=\lfloor\log_3a\rfloor\), force a K-path leaf.  The page also states the
ternary-digit-loss and one-sided-saturation obstructions, one exhaustive
rooted probe and two non-exhaustive beams, the width identity

\[
E_{h+1}=E_h+A_h,
\qquad
O_{h+1}=\#\{x\in\text{layer}_h:x\equiv2\pmod3\},
\]

and the conditional freeze theorem.  At the named root and \(V=26\), it
records absorption at depth 68, \(A_h=0\) from 58, frozen even count 22079,
width in \([33079,33220]\) through 120, and an all-depth K-count corollary.
Its evidence inventory, six fences, sign-site, and relation block are also
part of the subject.  The page labels K-path, K-count, the guarded-undercount
lemma, the width identity, and the freeze theorem as candidate proofs, and its
enumerated rooted frontier as computational evidence.

## WELDLOT (b) Checklist

Each label below is quoted from the canonical checklist.

1. **“almost all” quietly upgraded to “all” — no literal upgrade of that
   form.**  The density section overreaches for a different reason below.
2. **induction that presupposes termination — not applicable.**  FC's
   contraction is valid for an infinite positive orbit; the finite evidence
   commands explicitly stop at 1 only on their named finite seeds.
3. **probabilistic or averaging heuristics presented as proofs — finding.**
   The bold record-post-tape route wall treats an author-recorded marginal law and an
   assumed constant bit cost per link as establishing that the branch “does
   not beat” the ordinary one.  The density paragraph likewise turns five
   finite regression windows into “the linear model is excluded,” although a
   statistical first-witness prediction is not a deterministic exclusion.
   The final parenthesis calls the density criterion heuristic, but it does
   not retroactively prove those consequence sentences.
4. **circular use of a statement equivalent to Collatz — no instance found.**
   Both pages repeatedly fence L527 as open; K-path and FC are finite
   implications, not assumed global existence.
5. **exceptional sets dropped from density arguments — finding on the density
   prose.**  The fitted law has neither a proved population model nor an
   exceptional-set analysis, so “precisely when (c(V)<1)” cannot be read as
   an existence theorem.  On the page's expressly heuristic reading it is not
   a theorem, but then it cannot support the route-wall consequences.
6. **2-adic conjugacy misuse — true-for-the-shift is not true-for-the-integers
   — no silent crossing found.**  FC keeps the residue inhabitation inequality,
   and FACT B's extra (d^*) bits follow from an odd-coefficient congruence.
7. **finite verification (~2^71) cited as more than base-case coverage —
   findings.**  A finite designed prefix is promoted to an unconditional
   future-clearance formula and is false at seed 737.  The claimed
   (2.32\cdot10^{11}) dry boundary exceeds the committed driver's
   (2\cdot10^{11}) endpoint; the density tables have no committed producer.
8. **convergence of a relaxed or averaged system standing in for the actual
   orbit — not applicable to FC, FACT A/B, DL-U, K-path, K-count, or freeze.**
   The density fit is explicitly observational, not a valid substitute for
   those exact orbit statements.
9. **Model-class transport instead of entailment — not applicable.**  No
   axiom-system extension is classified.
10. **Uniformity over an infinite family asserted from finitely many instances
    — finding.**  The designed-chain sentence says “for every (m),
    unconditionally” while ignoring the continuation; seed 737 refutes it.
    The density extrapolation to arbitrary (V) is also not supplied by its
    five bitlength windows.
11. **Consequence sentences are claim surfaces — findings.**  The designed
    compliance consequence is false; seed 775835 refutes the
    exact-prefix-length-two sentence and its checker is tautological; the
    record-post-tape pricing wall and density
    exclusions exceed their inputs; and the all-depth pigeonhole checker uses
    a hardcoded finite measured width as though it were a global cap.  The last
    corollary is repairable from the freeze theorem by comparing the binomial
    increments with the linear upper bound, but that comparison is absent.
12. **Sequence quantifiers carry inventory bounds in the claim text —
    finding.**  The page's prefix-length census names odd seeds below three
    million but not a threshold or whether one seed is counted once or once
    per threshold.  Its table is the index of the second post-tape anchor at
    threshold zero, with the seven index-2 seeds silently omitted—not the
    actual compliant-prefix length it names.
    FC's (N,\beta,t) inventory and the fixed-root probe scopes are otherwise
    explicit.
13. **Reproducibility notes are claims — multiple findings.**  The fpt index
    says 53 checks while its fresh stdout has 55; the rooted index says six
    certificates while the JSON and checker have seven; fpt's claimed exact
    integer arithmetic uses true division in four verdict-bearing sites; the
    three-million prefix census, density tables, and 200-to-232-billion dry
    segment lack committed reproducers.  The filed 600-second depth-1900
    command and first beam command timed out at this row's first rerun,
    while this node's four-shard frontier replay saturated the box; the
    audit rerun of the exact filed commands on an idle box completed both
    within their bounds, reproducing the page's own depth-1900 inventory
    (33,148 retained, no qualified witness), so the filed bounds are
    confirmed and the timeouts were load-borne, carrying no refutation
    weight.  The second beam completed at both passes.  Fast commands and
    the other bounded utilities are itemized in
    part (d).  The weld page's cross-reference says the rooted construction
    reaches only threshold 25 whereas the rooted page reaches 26; this is a
    stale but logically true underclaim, not a refutation.
14. **Verdict words spelled in full — not applicable to the frozen leads.**
    They contain no verifier verdict; this report uses the full word.
15. **Certified-bracket functions fail loudly — no defect found.**  The exact
    floor-logarithm and power comparisons are uncapped integer loops; no
    returned cap artifact is treated as a certificate.
16. **A harness leg with no failing input is decoration — finding.**  In
    `fpt/main.py`, `max_threshold` returns at `seen == 2`; for a
    record-post-tape seed this makes the returned index identically two and
    never asks whether a third pd anchor clears the same (V).  Thus the
    subsequent `all(p == 2 ...)` check cannot test its advertised clause;
    seed 775835 is an input on which the clause is false but the leg stays
    green.
    All ordinary false-declaration mutations in the four fast checkers did
    exit nonzero.  Every independent harness leg has the named failing input
    documented in its README.

Pointed-elsewhere checks (not substituted for checklist items): the density
significance prose has no committed ensemble producer or merged-orbit
deduplication record, so the dedupe-before-testing discipline supplies it no
warrant.  The evidence-tests-its-own-clauses discipline fails on the
tautological prefix leg, prefix census, density tables, 232-billion endpoint,
and the two inventory statements.  Generalizing the catch across both pages
found no hardcoded top-level PASS: witness, arithmetic, certificate, freeze,
and control mutations all made their owning script exit nonzero.

## WELDLOT (c) Weakest steps

1. **The record-post-tape dichotomy fails.**  Seed 775835 has bitlength 20
   and its first pd anchor is at clock 20, so it is record-post-tape.  At each
   of \(V=1,2,3\), however, its compliant pd prefix has three anchors
   \((r,d,Q)=(20,17,5),(42,5,4),(48,2,10)\), all post-tape.  The page says
   every such witness has prefix length exactly two.  Returning when the
   second post-tape anchor is first seen proves only that its placement index
   is two; it says nothing about later compliant pd anchors.
2. **The rooted designed-chain consequence fails.**  A finite prefix fixes
   depths and gaps but not \(N_{i+1}\), hence not \(Q_i\).  For seed 737,
   the first ten parities are
   \(10\,10\,11111\,0\).  Thus the first two anchors form
   \((1^1 0)^2\), but the next anchor has depth 5.  Direct absolute suffix
   maxima give

   \[
   (r,d,Q,\mathrm{pd})=(0,1,9,\mathrm{false}),
   (2,1,13,\mathrm{false}),
   (4,5,4,\mathrm{true}),
   \]

   and \(N_0=7,N_1=11\), not \(Q=1,N=3\).  The recursion itself is exact;
   the false step is substituting \(N_{i+1}=3D\) without a continuation or
   no-hijack hypothesis.
3. **The core weld lemmas otherwise survive re-derivation.**  The potential
   ratios are exactly (27/32) and at most (2/27), so FC's affine upper
   endpoint controls every later score.  Its completeness extension is valid
   because the virtual upper endpoint follows the same branch contractions.
   FACT A follows from (B_{r+i}=B_r-5i) in an odd run and
   (B_j=-2j<B_r) at later even clocks.  In FACT B, the length-(r^*)
   cylinder plus (x_{r^*}\equiv-1\pmod{2^{d^*}}) fixes one seed class
   modulo (2^{r^*+d^*}) because the affine coefficient is odd.  For DL-U,
   the future suffix maximum is attained first at the next pd anchor, giving
   (Q_p=3a_{p'}-2\tau); its displayed bounds then follow.  The independent
   three-million sweep found no failure of these clauses.
4. **K-path/K-count/freeze survive, with a filed-proof repair.**  Future-only
   (D_3) makes K-path invariant under prepending; the positive carry and
   word count prove K-count.  In the freeze induction, an odd inverse of an
   even (x) exits at (x), while an odd inverse of odd (x) has the same
   exit as (x); the latter exit has (D_3=0) by the current odd node's
   clearance hypothesis, not merely because it occurs at a smaller reverse
   depth.  Once depth 68 is absorbed, (E_h=22079) and width is linear.  To
   repair the all-depth corollary, compare
   (B_h=\sum_{j\le43}\binom hj) with the exact finite layers through 68;
   thereafter (B_{h+1}-B_h=\sum_{j\le42}\binom hj>22079), so the already
   enormous gap only grows.  The pinned checker instead hardcodes 33220 as a
   global-looking cap and does not make this comparison.

## WELDLOT (d) Strongest attack

The strongest mathematical attack is seed 775835: it directly refutes the
named record-post-tape dichotomy, while the author's supposedly corresponding
check is incapable of seeing the third anchor.  The calculation uses a full
integer orbit and explicit suffix maxima, not an approximation.  Seed 737 is
a second independent counterexample: its ten exact shortcut steps and the
resulting complete anchor list directly falsify the rooted page's
unconditional designed-chain sentence.

The independent forward-absolute oracle then exhaustively scanned every odd
seed in ([1,3000000)).  It reproduced the 16 record-post-tape seeds and 7
record-post-tape witnesses, the least seeds through (V=10), the named
non-pd clocks, all tested DL-U clauses, the three rooted witness rows and both
blockers.  It also identified the census error exactly.  At threshold zero,
the page's displayed table is the index at which the **second post-tape** pd
anchor is first reached:

\[
\{2{:}7,3{:}2452,4{:}11662,5{:}25016,6{:}30899,7{:}25602,
8{:}14726,9{:}5995,10{:}1657,11{:}249,12{:}25\}.
\]

The page silently drops the \(2{:}7\) bin and calls what remains a
“prefix-length census.”  Actual compliant-prefix length at each seed's
maximum positive threshold instead gives

\[
\{2{:}4,3{:}1042,4{:}2979,5{:}4659,6{:}5251,7{:}3305,
8{:}1648,9{:}722,10{:}319,11{:}145,12{:}70,13{:}40,
14{:}28,15{:}15,16{:}1\}.
\]

The actual record-post-tape violations are seeds 775835, 1551659, and
2068893, each with prefix length three for \(V=1,2,3\).  This both falsifies
the universal dichotomy sentence and explains the page table's provenance.
The same oracle recomputed the
K-path tuples ((h,o,L)=(56,41,40),(60,44,43)), their exact positive carries,
the binomial digit counts, and the seed-cost fit
(1227/770\,V+353/70), using only integers/Fractions.  It ran
(2^N-1,2^N-3,2^N-5) at (N=96,128); its Fact-A assertion would fail on a
wrong first record.  The explicit-forward reverse oracle, disjoint from
register/D3 propagation, reproduced absorption at 68, the zero-pass tail from
58, frozen even count 22079, and width ([33090,33166]) through depth 80.

Fresh author replay results were read from printed artifacts:

- weld `main.py`: exit 0, six FC certificates, four named frontier witnesses,
  all (V\le200) shapes and controls;
- weld `fpt/main.py`: exit 0, 55 PASS lines, 5/4 FPT census below 300000,
  21 threshold rows, 5837 DL-U pairs, and four printed controls;
- rooted `main.py`: exit 0, `certificates=7`, `digit_loss_cases=72`;
- rooted `freeze.py`: exit 0, absorption 68, even count 22079, width
  ([33079,33220]) through 120, four controls;
- `run_calculus.py` and `rs_verify.py --cases small`: exit 0 and printed zero
  mismatches/ALL OK;
- the exact depth-1900 probe and 30/30 depth-116 beam: exit 124 at their
  respective 600-second bounds, with no flushed output, at this row's first
  rerun (the four-shard frontier replay ran concurrently); at the audit
  rerun on an idle box both completed within the filed bounds — the probe
  exit 0 printing `NO_ROOTED_WITNESS through h=1900` with
  `last_frontier=33148`, matching the page's filed inventory, and the beam
  exit 0 writing its dry JSON — so the author's filed 600-second bounds are
  confirmed and the first-rerun timeouts were load-borne; the 50/10
  depth-110 beam exited 0 and wrote its dry result.

The full frontier replay was launched early from frozen sources with only
`--shards 16` changed to `--shards 4`.  Before the explicit stop it completed
four contiguous segments: 10,000,000 odd seeds in \([1,20000001)\) at
\(V=13\), 2,490,000,000 in \([20000001,5\cdot10^9)\) at \(V=13\),
7,500,000,000 in \([5\cdot10^9,2\cdot10^{10})\) at \(V=16\), and
20,000,000,000 in \([2\cdot10^{10},6\cdot10^{10})\) at \(V=19\).  It
reproduced the page's least witnesses 173715739, 11333377767, and
41308974939 on those ranges.  The next \(V=22\) segment had only opened its
log when the run was stopped; no result from it is claimed.  The optional
`rs_verify.py --cases m7` leg was not started because the two mandatory
600-second timeouts and this bounded replay consumed the wall clock.  Neither
trim is used to claim a finite boundary.  Independently of the trim, the
committed script stops at 200 billion and cannot carry the page's 232-billion
sentence.

The mutation battery changed a witness digit, a declared depth, a crossing
zero, census threshold, least witness, FACT A/B decisions, rooted anchor clock,
clearance and tape fields, width identity, freeze hypothesis, and a named
control.  Every ordinary false declaration exited nonzero; unmodified scripts
exited 0.  In contrast, widening the author's own FPT domain to 800000 admits
false seed 775835 and the advertised prefix-length-two line still prints PASS.
This reproduces the tautological-prefix banned move rather than merely
inferring it from source.  `scope_audit.py` also locates the fpt true divisions,
six/seven inventory mismatch, missing density producer, frontier endpoint,
and finite-cap proof surface.

The trimmed frontier path was also audited statically.  Under the filed
non-optimized Python command, `full_frontier.sh` has `set -euo pipefail` and
`frontier_audit.py` compares a freshly computed source SHA-256, exact odd
counts, contiguous shard endpoints, all three skip totals, per-shard hit-cap
strictness, and independent replay of every reported hit; a false comparison
raises before its PASS line.  Thus its ordinary result gates are computed,
although this pass did not reach the final two segments needed to invoke that
aggregate audit and the committed six-segment inventory still ends at 200
billion.

The preserved harness is
`.fractal/main.collatz.g1.verify_reach_wave/harness/WELDLOT/`.  Its README
states disjointness and exact arithmetic and gives every rerun.  Named failing
inputs are `--require-page-census`, `--accept-wrong-depth`,
`--accept-green-mutation`, and `--require-clean-scope`; each exits nonzero on
the precise false requirement it names.  Captures are under `harness/WELDLOT/out/`.

## WELDLOT (e) Dependencies

At filing, `git show main.collatz.g1:math/lemmas.md` was read from parent tip
`c2693449b58b9efa2416ae4c698240e7d786e93f`.  Its rows read L308, L328, L577,
and L578 as `proved|1`, and L600 and L601 as `proved|0`; none of those rows has
a stale mark.  L308, L328, and L601 are not actually cited by either WELDLOT
page, while L578 is expressly disclaimed as a premise.

- **L577 is load-bearing and passes the ledger check.**  Its live (A)/(B)
  anchor-record and clearance forms match both pages exactly.  The H1 clause
  is only contextual.  The next-pd identity used in DL-U was independently
  derived from the attained suffix maximum, so the uncited use does not add a
  hidden premise.
- **L600 has two readings.**  The cylinder identity is scope-only because the
  weld page gives its one-step affine induction, and rooted equation (4) is
  also proved inline.  The weld Mersenne-tail block, however, explicitly uses
  L600's realization, THEOREM 1 bound, and corollary to state a method
  obstruction.  On the mandated whole-page reading that is load-bearing, and
  its live row is `proved|0`; part (e) therefore fails.  On the isolated
  elementary-tail-inequality reading, the formulas may instead be taken as
  hypotheses and this edge is contextual.
- **`whole_history_weld_escape` is an author-recorded lead with no ledger
  claim row.**  Its
  Proposition Delta is load-bearing for the record-post-tape pricing wall and
  is cited again for the correlation question.  The core FACT B inequality
  does not need it, but the whole-page route conclusion does; part (e) fails on
  that surface.
- **`post_tape_entry_theorem` is mixed.**  The next-pd formula and pd
  inequality are re-derived.  The rooted Mersenne-carrier paragraph, however,
  imports THEOREM W's placement at (2q+3) to obtain its exact seed price.
  As a whole-page consequence this is a load-bearing uncarded lead citation and
  independently fails part (e).  Its other mentions are identification prose.
- **Krasikov--Lagarias (2003) and the relation links are scope-only.**  The
  PDF path resolves at the pin, but the page expressly files the guarded
  three-lift adaptation as a proof obligation; no claim here assumes the
  published proof supplies that adaptation.  `tape_path_map`,
  `deficit_correlation_closure`, and the two pages' cross-links are relation
  prose, not imported proofs.

There is no dependency on L602CARD, L603CARD, FREEZONE, or CARRYSTRIP.  Shared
L577 vocabulary and an FC-seal column do not create a batch edge.  The two
WELDLOT pages cross-reference one another only for frontier/relation context,
so no same-row citation cycle carries a proof.

## WELDLOT Verdict

**refuted-as-stated.**  Seeds 775835, 1551659, and 2068893 directly refute
the universal record-post-tape prefix-length-two sentence, and seed 737
independently refutes the unconditional designed-chain clearance consequence.
The complete exact three-million sweep shows that the filed “prefix-length”
table is instead a second-post placement census with its \(2{:}7\) bin
omitted; the FPT prefix-length checker is tautological; the evidence inventories say
53/55 checks and 6/7 certificates; the fpt “exact integer” claim is false;
the 232-billion and density surfaces have no matching committed computation;
the probabilistic route walls exceed
their stated inputs; and whole-page dependency checks fail on L600 and two
uncarded leads.  THEOREM FC, the exact special-grammar demand, FACT A, FACT B,
DL-U, the named finite witnesses through (V=26), K-path, K-count, the guard
lemma, width identity, and the freeze theorem survived independent exact
attack (with the proof repairs named above).  Those surviving components do
not repair the whole two-page package.

## Batch ordering

Binding order is L602CARD, L603CARD, FREEZONE, CARRYSTRIP, WELDLOT. L602CARD was
adjudicated first, L603CARD second, FREEZONE third, and CARRYSTRIP fourth; all
four are refuted-as-stated. L603 treats L602 only as contextual identification,
while any broader load-bearing reading would fail on the earlier verdict.
FREEZONE has no batch-internal premise. CARRYSTRIP explicitly consumes
FREEZONE's strip-window/no-exception fragment; that fragment independently
survived, but the cited row did not pass, so the batch edge fails and no cycle
is created. WELDLOT was adjudicated fifth and is refuted-as-stated. Its two
pages use L577 vocabulary and cross-reference each other for frontier/relation
context, but consume none of L602CARD, L603CARD, FREEZONE, or CARRYSTRIP; no
new batch edge or cycle is created.
