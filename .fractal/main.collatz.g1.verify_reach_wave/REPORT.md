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
- **Frozen mint-fidelity baseline:**
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/_index.md`,
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/derivation.md`,
  and
  `math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/`.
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
   extraction.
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
as `8FFAB130`.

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

## Batch ordering

Binding order is L602CARD, L603CARD, FREEZONE, CARRYSTRIP, WELDLOT. L602CARD is
now adjudicated first. The remaining four rows are deliberately untouched in
this pass. Any batch-internal use of L603 will be reconciled only after
L603CARD is adjudicated; there is no citation cycle in L602's proof.
