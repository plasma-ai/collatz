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
- **Frozen mint-fidelity baseline:**
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/_index.md`,
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/derivation.md`,
  and
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/`.
- **Frozen R2 citation read for L603:**
  `math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/_index.md`
  and its `derivation.md`, extracted separately from the same pin.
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

## Batch ordering

Binding order is L602CARD, L603CARD, FREEZONE, CARRYSTRIP, WELDLOT. L602CARD was
adjudicated first and L603CARD second; both are refuted-as-stated. L603 treats
L602 only as contextual identification, while any broader load-bearing reading
would fail on the earlier verdict; there is no citation cycle. The remaining
three rows are deliberately untouched in this pass.
